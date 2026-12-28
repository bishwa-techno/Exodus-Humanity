"""Windows Docker Desktop adapter for the shared PREP command family.

Only immutable, labelled containers created by this workspace may be stopped.
No daemon configuration, broad cleanup, source mounts or tool installation.
"""
import argparse,json,os,shutil,socket,subprocess,sys,time,uuid,urllib.request
from pathlib import Path
from runtime import ProbeError,Unavailable,read_json,write_json,source_identity,fingerprint,safe_name,instance_lock
ROOT=Path(__file__).resolve().parents[3]
LOCAL=ROOT/'.local/science/docker'
CONTEXT='desktop-linux'

def docker(*args,timeout=30):
    executable=shutil.which('docker')
    if not executable:raise ProbeError('Existing Docker CLI is unavailable')
    p=subprocess.run([executable,'--context',CONTEXT,*map(str,args)],capture_output=True,text=True,timeout=timeout)
    if p.returncode:raise ProbeError('Docker command failed: '+p.stderr[-3000:])
    return p.stdout.strip()

def engine():
    context=json.loads(docker('context','inspect',CONTEXT))[0]
    if not context['Endpoints']['docker']['Host'].startswith('npipe://'):raise ProbeError('Only local Docker Desktop named-pipe context is permitted')
    info=json.loads(docker('info','--format','{{json .}}'))
    if info['OSType']!='linux':raise ProbeError('Linux-container engine required')
    return {k:info[k] for k in ['ServerVersion','OSType','Architecture','NCPU','MemTotal','CgroupVersion']}

def request(port,path='/health',payload=None):
    data=None if payload is None else json.dumps(payload).encode()
    # Explicit loopback connection bypasses machine HTTP proxy configuration.
    opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with opener.open(urllib.request.Request(f'http://127.0.0.1:{port}{path}',data=data,headers={'Content-Type':'application/json'}),timeout=4) as response:return json.load(response)

class Backend:
    def __init__(self):
        engine() # Refuse redirected/remote contexts for every public operation.
        self.manifest=read_json(ROOT/'prototypes/science-platform/manifest.json');self.source=source_identity(ROOT,self.manifest)
        self.workspace='exodus-'+__import__('hashlib').sha256(str(ROOT).lower().encode()).hexdigest()[:12]
        self.profile=self.manifest['profiles']['container']
    def directory(self,name):return LOCAL/'instances'/safe_name(name)
    def inspect(self,record):
        if record['labels'].get('org.exodus.workspace')!=self.workspace or record['labels'].get('org.exodus.stage')!='PREP':raise ProbeError('Foreign workspace/stage; refusing operation')
        value=json.loads(docker('inspect',record['id']))[0]
        if any(value[k]!=record[k] for k in ['Id','Created','Image']):raise ProbeError('Container immutable identity mismatch; refusing operation')
        if value['Name']!='/'+record['name'] or value['Config']['Labels']!=record['labels']:raise ProbeError('Container name/labels changed; refusing operation')
        return value
    def image(self,clean=False):
        receipt=LOCAL/'image.json'
        if not clean and receipt.exists():
            value=read_json(receipt)
            if value['source_id']==self.source['id']:
                docker('image','inspect',value['image_id']);return value
        from bridge import prepare,linuxpath
        docker('image','inspect',self.profile['base_image']) # Explicit setup must supply the reviewed base; never silently pull.
        native=prepare();destination=LOCAL/'contexts'/self.source['id'];destination.mkdir(parents=True,exist_ok=True)
        p=subprocess.run(['wsl','-d','ExodusFeasibility','-u','genesis','--','python3',native['checkout']+'/scripts/feasibility/science/stage_container_context.py','--destination',linuxpath(destination)],capture_output=True,text=True,timeout=180)
        if p.returncode:raise ProbeError(p.stdout[-2000:]+p.stderr[-2000:])
        artifacts=read_json(destination/'artifacts.json')
        if artifacts['source']['id']!=self.source['id']:raise ProbeError('Native artifact source differs from Windows snapshot')
        shutil.copyfile(ROOT/self.profile['recipe'],destination/'Dockerfile')
        # Context is artifact-only; exclude its provenance metadata from the image.
        (destination/'.dockerignore').write_text('artifacts.json\nimage-id.txt\n')
        iid=destination/'image-id.txt';tag='genesis-science-prep:'+self.source['id'][:20]
        args=['build','--platform','linux/amd64','--pull=false','--label','org.exodus.stage=PREP','--iidfile',str(iid),'-t',tag]
        if clean:args.append('--no-cache')
        output=docker(*args,str(destination),timeout=300)
        value={'source_id':self.source['id'],'image_id':iid.read_text().strip(),'tag':tag,'base':self.profile['base_image'],'artifacts':artifacts['artifacts'],'build_output':output[-4000:]}
        write_json(receipt,value);return value
    def status(self,name):
        path=self.directory(name)/'state.json'
        if not path.exists():return {'status':'STOPPED','instance':name,'profile':'container'}
        record=read_json(path);value=self.inspect(record)
        healthy=False
        if value['State']['Running']:
            try:healthy=request(record['port'],'/identity')==record['identity'] and request(record['port'])['status']=='ok'
            except (OSError,ValueError):pass
        return {'status':'RUNNING' if healthy else 'UNHEALTHY','instance':name,'profile':'container','port':record['port'],'endpoint':f"http://127.0.0.1:{record['port']}",'stop_command':f'science-stop.bat --profile container --instance {name}','container_id':record['id'],'source_id':record['source_id'],'source_matches':record['source_id']==self.source['id'],'identity_verified':healthy,'state':value['State']['Status']}
    def stop(self,name):
        directory=self.directory(name)
        with instance_lock(directory):return self._stop(directory,name)
    def _stop(self,directory,name):
        path=directory/'state.json'
        if not path.exists():return {'status':'STOPPED','instance':name,'mutation':'none'}
        record=read_json(path);value=self.inspect(record)
        if value['State']['Running']:docker('stop','--time','8',record['id'],timeout=20)
        value=self.inspect(record)
        if value['State']['Running']:raise ProbeError('Owned container failed to stop')
        logs=docker('logs','--tail','100',record['id'])[-32768:]
        write_json(directory/('exit-'+record['run']+'.json'),{'record':record,'state':value['State'],'logs':logs})
        docker('rm',record['id']);path.unlink()
        return {'status':'STOPPED','instance':name,'removed_owned_container':record['id'],'exit_code':value['State']['ExitCode']}
    def start(self,name,port=None,rebuild=False,clean=False):
        engine();directory=self.directory(name)
        with instance_lock(directory):
            if (directory/'state.json').exists():
                current=self.status(name)
                if not rebuild and not clean:
                    if current['status']=='RUNNING' and current['source_matches'] and (port is None or port==current['port']):return current|{'idempotent':True}
                    raise ProbeError('Existing owned instance differs or is unhealthy; explicitly stop or --rebuild')
            image=self.image(clean)
            if (directory/'state.json').exists():self._stop(directory,name)
            port=self.profile['default_port'] if port is None else port
            if not (port==0 or 1024<=port<=65535):raise ProbeError('Port must be0(auto) or1024..65535')
            with socket.socket() as probe:
                probe.bind(('127.0.0.1',port));port=probe.getsockname()[1]
            run=uuid.uuid4().hex[:12];name_full=f'genesis-science-{self.workspace}-{safe_name(name)}-{run}'
            config=fingerprint({'profile':'container','port':port,'image':image['image_id']})
            labels={'org.exodus.workspace':self.workspace,'org.exodus.stage':'PREP','org.exodus.instance':name,'org.exodus.run':run,'org.exodus.source':self.source['id']}
            args=['create','--name',name_full,'--init','--read-only','--user','10001:10001','--cap-drop','ALL','--security-opt','no-new-privileges:true','--cpus','2','--memory','512m','--memory-swap','512m','--pids-limit','64','--tmpfs','/tmp:rw,nosuid,noexec,size=64m','--log-driver','local','--log-opt','max-size=512k','--log-opt','max-file=3','--stop-timeout','8','--publish',f'127.0.0.1:{port}:5091']
            for key,value in labels.items():args+=['--label',key+'='+value]
            for key,value in {'GENESIS_LIFECYCLE_INSTANCE':run,'GENESIS_LIFECYCLE_SOURCE':self.source['id'],'GENESIS_LIFECYCLE_CONFIG':config,'GENESIS_FEASIBILITY_FIXTURES':'0'}.items():args+=['--env',key+'='+value]
            identifier=docker(*args,image['image_id']);value=json.loads(docker('inspect',identifier))[0]
            expected={'instance':run,'source':self.source['id'],'config':config,'component':'legacy-orbit-host','stage':'PREP','maturity':'legacy-fixture'}
            record={'id':identifier,**{k:value[k] for k in ['Id','Created','Image']},'name':name_full,'labels':value['Config']['Labels'],'port':port,'run':run,'source_id':self.source['id'],'identity':expected}
            write_json(directory/'state.json',record)
            try:
                docker('start',identifier);deadline=time.monotonic()+15
                while time.monotonic()<deadline:
                    try:
                        if request(port,'/identity')==expected and request(port)['status']=='ok':return self.status(name)
                    except (OSError,ValueError):pass
                    time.sleep(.2)
                raise ProbeError('Container readiness deadline exceeded')
            except BaseException:
                self._stop(directory,name);raise

def main(argv=None):
    p=argparse.ArgumentParser();p.add_argument('action',choices=['doctor','start','status','stop','run','logs','test','visual']);p.add_argument('--profile',default='container');p.add_argument('--instance',default='user');p.add_argument('--port',type=int);p.add_argument('--rebuild',action='store_true');p.add_argument('--clean-rebuild',action='store_true');p.add_argument('--suite',default='all');p.add_argument('--source');p.add_argument('--workspace');a=p.parse_args(argv)
    try:
        b=Backend()
        if a.action=='doctor':result={'status':'READY','engine':engine(),'profile':b.profile,'image_prepared':(LOCAL/'image.json').exists(),'mutation':'none'}
        elif a.action=='status':result=b.status(a.instance)
        elif a.action=='stop':result=b.stop(a.instance)
        elif a.action in ['start','run']:
            result=b.start(a.instance,a.port,a.rebuild,a.clean_rebuild)
            if a.action=='run':result|={'mode':'HEADLESS','visual':'NOT AVAILABLE until R1'}
        elif a.action=='logs':
            record=read_json(b.directory(a.instance)/'state.json');b.inspect(record);result={'status':'PASS','tail':docker('logs','--tail','100',record['id'])[-32768:]}
        elif a.action=='visual':raise Unavailable('Science Test Bench is R1; no container visual implementation')
        else:
            from docker_tests import run_tests
            result=run_tests(b,a.suite)
        print(json.dumps(result,indent=2));return 1 if result.get('status')=='FAIL' else 0
    except Unavailable as e:print(json.dumps({'status':'NOT AVAILABLE','reason':str(e)}));return 3
    except (ProbeError,OSError,ValueError,subprocess.SubprocessError) as e:print(json.dumps({'status':'BLOCKED','reason':str(e)}));return 2
if __name__=='__main__':raise SystemExit(main())
