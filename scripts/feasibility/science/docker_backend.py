"""Windows Docker Desktop adapter for the shared PREP command family.

Only immutable, labelled containers created by this workspace may be stopped.
No daemon configuration, broad cleanup, source mounts or tool installation.
"""
import argparse,datetime,json,os,shutil,socket,subprocess,sys,time,uuid,urllib.request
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
                actual=json.loads(docker('image','inspect',value['image_id']))[0]
                if actual['Id']!=value['image_id'] or actual['Config'].get('Labels',{}).get('org.exodus.source')!=self.source['id'] or value['base']!=self.profile['base_image']:raise ProbeError('Actual cached image identity differs from receipt/source')
                return value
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
        args=['build','--platform','linux/amd64','--pull=false','--label','org.exodus.stage=PREP','--label','org.exodus.source='+self.source['id'],'--iidfile',str(iid),'-t',tag]
        if clean:args.append('--no-cache')
        output=docker(*args,str(destination),timeout=300)
        value={'source_id':self.source['id'],'image_id':iid.read_text().strip(),'tag':tag,'base':self.profile['base_image'],'artifacts':artifacts['artifacts'],'build_output':output[-4000:]}
        write_json(receipt,value);return value
    def doctor(self,name='user'):
        result={'status':'BLOCKED','engine':engine(),'profile':self.profile,'mutation':'none','source_id':self.source['id'],'blockers':[]}
        receipt=LOCAL/'image.json'
        if not receipt.exists():result['blockers'].append('Prepared image receipt absent')
        else:
            value=read_json(receipt)
            try:
                actual=json.loads(docker('image','inspect',value['image_id']))[0]
                result['image']={'actual_id':actual['Id'],'receipt_id':value['image_id'],'source_matches':value['source_id']==self.source['id'],'labels':actual['Config'].get('Labels',{})}
                if actual['Id']!=value['image_id'] or value['source_id']!=self.source['id'] or actual['Config'].get('Labels',{}).get('org.exodus.source')!=self.source['id']:result['blockers'].append('Prepared image/source identity mismatch')
                if value['base']!=self.profile['base_image']:result['blockers'].append('Base image receipt mismatch')
            except ProbeError:result['blockers'].append('Actual prepared image absent')
        directory=self.directory(name)
        if (directory/'pending.json').exists():result['blockers'].append('Incomplete instance start transaction')
        if (directory/'state.json').exists():
            record=read_json(directory/'state.json');actual=self.inspect(record);policy=actual['HostConfig']
            result['runtime_policy']={key:policy[key] for key in ['Memory','MemorySwap','NanoCpus','PidsLimit','ReadonlyRootfs','PortBindings','CapDrop','SecurityOpt','LogConfig']}
            valid=policy['Memory']==536870912 and policy['MemorySwap']==536870912 and policy['NanoCpus']==2000000000 and policy['PidsLimit']==64 and policy['ReadonlyRootfs'] and actual['Config']['User']=='10001:10001' and not actual['Mounts'] and policy['CapDrop']==['ALL'] and 'no-new-privileges:true' in policy['SecurityOpt'] and policy['PortBindings']=={'5091/tcp':[{'HostIp':'127.0.0.1','HostPort':str(record['port'])}]} and policy['LogConfig']['Type']=='local' and policy['LogConfig']['Config'].get('max-size')=='512k' and policy['LogConfig']['Config'].get('max-file')=='3'
            if not valid:result['blockers'].append('Active container runtime policy mismatch')
            if record['source_id']!=self.source['id']:result['blockers'].append('Active container source is outdated')
        result['status']='READY' if not result['blockers'] else 'BLOCKED';return result

    def status(self,name):
        path=self.directory(name)/'state.json'
        if (path.parent/'pending.json').exists():return {'status':'ATTENTION','instance':name,'profile':'container','reason':'Incomplete start transaction; run stop to reconcile','pending':read_json(path.parent/'pending.json')}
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
        self.recover_pending(directory)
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
    def recover_pending(self,directory):
        path=directory/'pending.json'
        if not path.exists():return
        engine();pending=read_json(path)
        if pending['labels'].get('org.exodus.workspace')!=self.workspace or pending['labels'].get('org.exodus.run')!=pending['run']:raise ProbeError('Foreign pending Docker operation')
        ids=docker('ps','-a','--filter','name=^/'+pending['name']+'$','--format','{{.ID}}').splitlines()
        if len(ids)>1:raise ProbeError('Ambiguous pending container; refusing cleanup')
        if ids:
            value=json.loads(docker('inspect',pending['name']))[0]
            if value['Name']!='/'+pending['name'] or value['Image']!=pending['image_id'] or any(value['Config']['Labels'].get(k)!=v for k,v in pending['labels'].items()):raise ProbeError('Pending container ownership mismatch')
            if pending.get('id') and value['Id']!=pending['id']:raise ProbeError('Pending immutable ID mismatch')
            created=datetime.datetime.fromisoformat(value['Created'].replace('Z','+00:00'))
            if created<datetime.datetime.fromisoformat(pending['created_after']):raise ProbeError('Pending creation time mismatch')
            if value['State']['Running']:docker('stop','--time','8',value['Id'],timeout=20)
            final=json.loads(docker('inspect',value['Id']))[0]
            if final['State']['Running'] or final['Config']['Labels']!=value['Config']['Labels'] or final['Created']!=value['Created']:raise ProbeError('Pending cleanup identity changed')
            write_json(directory/('pending-exit-'+pending['run']+'.json'),{'pending':pending,'id':value['Id'],'state':final['State']})
            docker('rm',value['Id'])
        state=directory/'state.json'
        if state.exists():
            record=read_json(state)
            if record['run']!=pending['run']:raise ProbeError('Ready-state belongs to another operation')
            state.unlink()
        pending['phase']='CLEANED';write_json(directory/('recovered-'+pending['run']+'.json'),pending);path.unlink()

    def start(self,name,port=None,rebuild=False,clean=False):
        engine();directory=self.directory(name)
        with instance_lock(directory):
            if (directory/'pending.json').exists():raise ProbeError('Pending Docker start must be reconciled with stop')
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
            pending={'name':name_full,'run':run,'labels':labels,'image_id':image['image_id'],'source_id':self.source['id'],'port':port,'created_after':docker('info','--format','{{.SystemTime}}').replace('Z','+00:00'),'clock_source':'Docker engine SystemTime','client_observed':datetime.datetime.now(datetime.timezone.utc).isoformat(),'phase':'INTENDED'}
            write_json(directory/'pending.json',pending)
            try:
                identifier=docker(*args,image['image_id']);pending.update(id=identifier,phase='CREATED');write_json(directory/'pending.json',pending)
                value=json.loads(docker('inspect',identifier))[0]
                expected={'instance':run,'source':self.source['id'],'config':config,'component':'legacy-orbit-host','stage':'PREP','maturity':'legacy-fixture'}
                record={'id':identifier,**{k:value[k] for k in ['Id','Created','Image']},'name':name_full,'labels':value['Config']['Labels'],'port':port,'run':run,'source_id':self.source['id'],'identity':expected}
                write_json(directory/'state.json',record)
                docker('start',identifier);deadline=time.monotonic()+15
                while time.monotonic()<deadline:
                    try:
                        if request(port,'/identity')==expected and request(port)['status']=='ok':
                            pending['phase']='COMMITTED';write_json(directory/('start-'+run+'.json'),pending);(directory/'pending.json').unlink();return self.status(name)
                    except (OSError,ValueError):pass
                    time.sleep(.2)
                raise ProbeError('Container readiness deadline exceeded')
            except BaseException:
                self.recover_pending(directory);raise

def main(argv=None):
    p=argparse.ArgumentParser();p.add_argument('action',choices=['doctor','start','status','stop','run','logs','test','visual']);p.add_argument('--profile',default='container');p.add_argument('--instance',default='user');p.add_argument('--port',type=int);p.add_argument('--rebuild',action='store_true');p.add_argument('--clean-rebuild',action='store_true');p.add_argument('--suite',default='all');p.add_argument('--source');p.add_argument('--workspace');a=p.parse_args(argv)
    try:
        b=Backend()
        if a.action=='doctor':result=b.doctor(a.instance)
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
        print(json.dumps(result,indent=2));return 1 if result.get('status')=='FAIL' else 2 if result.get('status') in ('BLOCKED','ATTENTION') else 0
    except Unavailable as e:print(json.dumps({'status':'NOT AVAILABLE','reason':str(e)}));return 3
    except (ProbeError,OSError,ValueError,subprocess.SubprocessError) as e:print(json.dumps({'status':'BLOCKED','reason':str(e)}));return 2
if __name__=='__main__':raise SystemExit(main())
