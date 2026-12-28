"""Opt-in, owned single-node kind experiment; no global kubeconfig changes."""
import argparse,datetime,json,os,shutil,socket,subprocess,sys,time,uuid
from pathlib import Path
from docker_backend import ROOT,Backend as DockerBackend,docker,engine,request
from runtime import ProbeError,Unavailable,read_json,write_json,fingerprint,safe_name,instance_lock
import windows_process as windows
LOCAL=ROOT/'.local/science/kubernetes'
PINS=ROOT/'prototypes/science-platform/kubernetes/pins.json'

class Backend:
    def __init__(self):
        self.docker=DockerBackend();self.workspace=self.docker.workspace;self.source=self.docker.source;self.pins=read_json(PINS)
        self.name='genesis-science-'+self.workspace.removeprefix('exodus-');self.context='kind-'+self.name
        self.kubeconfig=LOCAL/'kubeconfig';self.kind=LOCAL/'tools/kind.exe';self.kubectl=shutil.which('kubectl')
    def tools(self):
        from runtime import digest
        if not self.kind.is_file() or digest(self.kind.read_bytes())!=self.pins['kind_windows_amd64_sha256']:raise ProbeError('Reviewed kind binary missing or hash mismatch; explicit setup required')
        if not self.kubectl:raise ProbeError('Existing kubectl absent')
        version=json.loads(subprocess.check_output([self.kubectl,'version','--client','-o','json'],text=True))['clientVersion']['gitVersion']
        if version!=self.pins['kubectl']:raise ProbeError('kubectl version differs from reviewed pin')
    def kind_command(self,*args,timeout=180):
        self.tools();p=subprocess.run([str(self.kind),*map(str,args)],env=os.environ|{'DOCKER_CONTEXT':'desktop-linux','KIND_EXPERIMENTAL_PROVIDER':'docker'},capture_output=True,text=True,timeout=timeout)
        if p.returncode:raise ProbeError('kind failed: '+p.stderr[-3000:])
        return p.stdout
    def cluster_record(self):
        path=LOCAL/'cluster.json'
        if not path.exists():raise ProbeError('Owned cluster absent; explicitly run cluster-create')
        record=read_json(path);value=json.loads(docker('inspect',record['id']))[0]
        if any(value[k]!=record[k] for k in ['Id','Created','Image']) or value['Name']!='/'+self.name+'-control-plane' or value['Config']['Labels'].get('io.x-k8s.kind.cluster')!=self.name:raise ProbeError('Cluster node ownership changed; refusing operation')
        return record
    def raw_kubectl(self,*args,timeout=30):
        self.tools()
        p=subprocess.run([self.kubectl,'--kubeconfig',str(self.kubeconfig),'--context',self.context,'--request-timeout=8s',*map(str,args)],capture_output=True,text=True,timeout=timeout)
        if p.returncode:raise ProbeError('kubectl failed: '+p.stderr[-3000:])
        return p.stdout
    def guard(self):
        record=self.cluster_record();config=json.loads(self.raw_kubectl('config','view','--minify','-o','json'))
        server=config['clusters'][0]['cluster']['server']
        if server!=record['server'] or not server.startswith('https://127.0.0.1:'):raise ProbeError('Unexpected/nonlocal Kubernetes API context')
        system=json.loads(self.raw_kubectl('get','namespace','kube-system','-o','json'))
        if system['metadata']['uid']!=record['system_uid']:raise ProbeError('Cluster API UID changed')
        return record
    def kubectl_command(self,*args,timeout=30):
        self.guard();return self.raw_kubectl(*args,timeout=timeout)
    def cluster_create(self):
        engine();self.tools();LOCAL.mkdir(parents=True,exist_ok=True)
        with instance_lock(LOCAL/'cluster-lock'):
            if (LOCAL/'cluster.json').exists():self.guard();return {'status':'READY','cluster':self.name,'reused':True}
            if docker('ps','-a','--filter','label=io.x-k8s.kind.cluster='+self.name,'--format','{{.ID}}'):raise ProbeError('Named node already exists without ownership receipt; inspect pending cluster journal')
            docker('image','inspect',self.pins['node']) # No automatic downloads on setup/start.
            expected_image=json.loads(docker('image','inspect',self.pins['node']))[0]['Id']
            pending={'name':self.name,'image':expected_image,'context':self.context,'phase':'CREATING','created_after':docker('info','--format','{{.SystemTime}}')};write_json(LOCAL/'cluster-pending.json',pending)
            command=[str(self.kind),'create','cluster','--name',self.name,'--image',self.pins['node'],'--config',str(ROOT/'prototypes/science-platform/kubernetes/kind.json'),'--kubeconfig',str(self.kubeconfig),'--wait','120s']
            log=LOCAL/'cluster-create.log'
            with log.open('w') as stream,subprocess.Popen(command,stdout=stream,stderr=subprocess.STDOUT,env=os.environ|{'DOCKER_CONTEXT':'desktop-linux','KIND_EXPERIMENTAL_PROVIDER':'docker'},creationflags=subprocess.CREATE_NO_WINDOW) as process:
                deadline=time.monotonic()+180;limited=False
                try:
                    while process.poll() is None:
                        if time.monotonic()>deadline:raise ProbeError('Cluster creation deadline exceeded')
                        ids=docker('ps','-a','--filter','label=io.x-k8s.kind.cluster='+self.name,'--format','{{.ID}}').splitlines()
                        if ids and not limited:
                            value=json.loads(docker('inspect',ids[0]))[0]
                            if value['Image']!=expected_image or value['Name']!='/'+self.name+'-control-plane':raise ProbeError('Unexpected node during creation')
                            pending.update(id=value['Id'],Id=value['Id'],Image=value['Image'],Created=value['Created']);write_json(LOCAL/'cluster-pending.json',pending)
                            docker('update','--cpus','2','--memory','3g','--memory-swap','3g',value['Id']);limited=True
                        time.sleep(.5)
                    if process.returncode:raise ProbeError('Cluster creation failed; inspect ignored bounded log and retained pending node identity')
                except BaseException:
                    if process.poll() is None:process.terminate();process.wait(timeout=10)
                    raise
            config=json.loads(self.raw_kubectl('config','view','--minify','-o','json'));server=config['clusters'][0]['cluster']['server']
            if not server.startswith('https://127.0.0.1:'):raise ProbeError('Cluster API is not loopback')
            system=json.loads(self.raw_kubectl('get','namespace','kube-system','-o','json'))
            record={**pending,'server':server,'system_uid':system['metadata']['uid'],'phase':'READY'};write_json(LOCAL/'cluster.json',record);(LOCAL/'cluster-pending.json').unlink()
            return self.doctor()
    def cluster_delete(self):
        with instance_lock(LOCAL/'cluster-lock'):
            path=LOCAL/'cluster.json'
            if path.exists():
                self.guard()
                for entry in (LOCAL/'instances').glob('*/state.json'):self.stop(entry.parent.name)
                for entry in (LOCAL/'instances').glob('*/pending.json'):self.stop(entry.parent.name)
                record=self.cluster_record()
            elif (LOCAL/'cluster-pending.json').exists():
                record=read_json(LOCAL/'cluster-pending.json')
                if 'id' not in record:raise ProbeError('Pending cluster lacks immutable node identity; inspect before recovery')
                value=json.loads(docker('inspect',record['id']))[0]
                if any(value[k]!=record[k] for k in ['Id','Image','Created']) or value['Config']['Labels'].get('io.x-k8s.kind.cluster')!=self.name:raise ProbeError('Pending node identity mismatch')
            else:return {'status':'STOPPED','cluster':self.name,'mutation':'none'}
            self.kind_command('delete','cluster','--name',self.name,'--kubeconfig',self.kubeconfig)
            if docker('ps','-a','--filter','label=io.x-k8s.kind.cluster='+self.name,'--format','{{.ID}}'):raise ProbeError('Owned cluster deletion not proved')
            write_json(LOCAL/'cluster-deleted.json',record);path.unlink(missing_ok=True);(LOCAL/'cluster-pending.json').unlink(missing_ok=True)
            return {'status':'STOPPED','cluster':self.name,'removed_node_id':record['id']}
    def directory(self,name):return LOCAL/'instances'/safe_name(name)
    def namespace(self,record):
        value=json.loads(self.kubectl_command('get','namespace',record['namespace'],'-o','json'))
        if any(value['metadata']['labels'].get(k)!=v for k,v in record['labels'].items()) or record.get('namespace_uid') and value['metadata']['uid']!=record['namespace_uid']:raise ProbeError('Namespace UID/labels mismatch; refusing mutation')
        return value
    def status(self,name):
        directory=self.directory(name)
        if (directory/'pending.json').exists():return {'status':'ATTENTION','reason':'Pending Kubernetes start; run stop to reconcile','instance':name}
        if not (directory/'state.json').exists():return {'status':'STOPPED','instance':name,'profile':'kubernetes'}
        record=read_json(directory/'state.json');self.namespace(record);healthy=False
        if windows.matches(record['forward']):
            try:healthy=request(record['port'],'/identity')==record['identity']
            except (OSError,ValueError):pass
        return {'status':'RUNNING' if healthy and record['source_id']==self.source['id'] else 'ATTENTION','profile':'kubernetes','instance':name,'namespace':record['namespace'],'endpoint':f"http://127.0.0.1:{record['port']}",'source_id':record['source_id'],'identity_verified':healthy,'forward_pid':record['forward']['pid']}
    def stop(self,name):
        directory=self.directory(name)
        with instance_lock(directory):return self._stop(directory,name)
    def _stop(self,directory,name):
        pending=directory/'pending.json';state=directory/'state.json';path=pending if pending.exists() else state
        if not path.exists():return {'status':'STOPPED','instance':name,'mutation':'none'}
        record=read_json(path);self.guard()
        forward=directory/'forward.json'
        if forward.exists():windows.stop(read_json(forward))
        elif record.get('phase')=='FORWARD_CREATING':raise ProbeError('Forward creation incomplete without identity proof; inspect retained transaction')
        namespaces=json.loads(self.kubectl_command('get','namespace','-o','json'))['items']
        if any(n['metadata']['name']==record['namespace'] for n in namespaces):
            self.namespace(record);self.kubectl_command('delete','namespace',record['namespace'],'--wait=true','--timeout=40s',timeout=50)
        write_json(directory/('stopped-'+record['run']+'.json'),record);pending.unlink(missing_ok=True);state.unlink(missing_ok=True);forward.unlink(missing_ok=True)
        return {'status':'STOPPED','instance':name,'removed_namespace':record['namespace']}
    def start(self,name,port=None,rebuild=False):
        self.guard();directory=self.directory(name)
        with instance_lock(directory):
            if (directory/'pending.json').exists():raise ProbeError('Pending Kubernetes transaction must be recovered first')
            if (directory/'state.json').exists():
                current=self.status(name)
                if current['status']=='RUNNING' and not rebuild:return current|{'idempotent':True}
                if not rebuild:raise ProbeError('Existing Kubernetes instance needs explicit stop/rebuild')
                self._stop(directory,name)
            image=self.docker.image();self.kind_command('load','docker-image',image['tag'],'--name',self.name,timeout=180)
            if port is None:port=5093
            if not (port==0 or 1024<=port<=65535):raise ProbeError('Invalid port')
            with socket.socket() as probe:probe.bind(('127.0.0.1',port));port=probe.getsockname()[1]
            run=uuid.uuid4().hex[:12];namespace='genesis-'+self.workspace[-12:]+'-'+safe_name(name)[:12]+'-'+run
            labels={'org.exodus.workspace':self.workspace,'org.exodus.instance':name,'org.exodus.run':run,'org.exodus.source':self.source['id'][:16]}
            identity={'instance':run,'source':self.source['id'],'config':fingerprint({'run':run,'image':image['image_id'],'port':port}),'component':'legacy-orbit-host','stage':'PREP','maturity':'legacy-fixture'}
            record={'namespace':namespace,'labels':labels,'run':run,'source_id':self.source['id'],'port':port,'identity':identity,'image_id':image['image_id'],'tag':image['tag'],'phase':'NAMESPACE_CREATING'};write_json(directory/'pending.json',record)
            try:
                ns={'apiVersion':'v1','kind':'Namespace','metadata':{'name':namespace,'labels':labels}}
                write_json(directory/'namespace.json',ns);self.kubectl_command('create','-f',directory/'namespace.json')
                record['namespace_uid']=self.namespace(record)['metadata']['uid'];record['phase']='DEPLOYING';write_json(directory/'pending.json',record)
                objects=deployment(record);write_json(directory/'deployment.json',objects);self.kubectl_command('apply','-f',directory/'deployment.json')
                self.kubectl_command('-n',namespace,'rollout','status','deployment/legacy-orbit-host','--timeout=90s',timeout=100)
                command=[self.kubectl,'--kubeconfig',str(self.kubeconfig),'--context',self.context,'-n',namespace,'port-forward','service/legacy-orbit-host',str(port)+':5091','--address','127.0.0.1']
                record['phase']='FORWARD_CREATING';write_json(directory/'pending.json',record)
                record['forward']=windows.start(command,directory/'forward.json');record['phase']='READINESS';write_json(directory/'pending.json',record)
                end=time.monotonic()+15
                while time.monotonic()<end:
                    try:
                        if request(port,'/identity')==identity and request(port)['status']=='ok':break
                    except (OSError,ValueError):pass
                    time.sleep(.2)
                else:raise ProbeError('Kubernetes forwarded readiness deadline')
                record['phase']='COMMITTED';write_json(directory/'state.json',record);(directory/'pending.json').unlink();return self.status(name)
            except BaseException:self._stop(directory,name);raise
    def doctor(self):
        self.tools();record=self.guard()
        nodes=json.loads(self.raw_kubectl('get','nodes','-o','json'))['items']
        ready=all(any(c['type']=='Ready' and c['status']=='True' for c in n['status']['conditions']) for n in nodes)
        return {'status':'READY' if ready and len(nodes)==1 else 'BLOCKED','profile':'kubernetes','cluster':self.name,'server':record['server'],'system_uid':record['system_uid'],'nodes':[{'name':n['metadata']['name'],'allocatable':n['status']['allocatable'],'version':n['status']['nodeInfo']['kubeletVersion']} for n in nodes],'mutation':'none','scope':'Cluster readiness only; science qualification recorded separately'}

def deployment(r):
    # Versioned plain JSON template, rendered as data; no shell/code evaluation.
    bindings={'__NAMESPACE__':r['namespace'],'__LABELS__':r['labels'],'__RUN__':r['run'],'__IMAGE_TAG__':r['tag'],'__SOURCE_ID__':r['source_id'],'__CONFIG_ID__':r['identity']['config']}
    def render(value):
        if isinstance(value,str):return bindings.get(value,value)
        if isinstance(value,list):return [render(item) for item in value]
        if isinstance(value,dict):return {key:render(item) for key,item in value.items()}
        return value
    return render(read_json(ROOT/'prototypes/science-platform/kubernetes/deployment.template.json'))


def main(argv=None):
    p=argparse.ArgumentParser();p.add_argument('action',choices=['doctor','start','run','status','stop','logs','test','visual','cluster-create','cluster-delete']);p.add_argument('--profile',default='kubernetes');p.add_argument('--instance',default='user');p.add_argument('--port',type=int);p.add_argument('--rebuild',action='store_true');p.add_argument('--suite',default='all');p.add_argument('--workspace');a=p.parse_args(argv)
    try:
        b=Backend()
        if a.action=='doctor' and not b.docker.manifest['profiles']['kubernetes']['available']:
            print(json.dumps({'status':'BLOCKED','profile':'kubernetes','reason':b.docker.manifest['profiles']['kubernetes']['reason'],'mutation':'none','cluster_retained':(LOCAL/'cluster.json').exists(),'qualification':'NOT QUALIFIED'},indent=2));return 2
        if not b.docker.manifest['profiles']['kubernetes']['available'] and a.action not in ('cluster-delete','status') and not (a.action=='test' and a.suite=='unit'):
            raise Unavailable(b.docker.manifest['profiles']['kubernetes']['reason'])
        if a.action=='cluster-create':result=b.cluster_create()
        elif a.action=='cluster-delete':result=b.cluster_delete()
        elif a.action=='doctor':result=b.doctor()
        elif a.action in ('run','start'):result=b.start(a.instance,a.port,a.rebuild)|{'mode':'HEADLESS','visual':'NOT AVAILABLE until R1'}
        elif a.action=='status':result=b.status(a.instance)
        elif a.action=='stop':result=b.stop(a.instance)
        elif a.action=='logs':
            record=read_json(b.directory(a.instance)/'state.json');b.namespace(record);result={'status':'PASS','tail':b.kubectl_command('-n',record['namespace'],'logs','deployment/legacy-orbit-host','--tail=100','--limit-bytes=32768')}
        elif a.action=='visual':raise Unavailable('R1 science Test Bench not implemented')
        else:
            from kubernetes_tests import run_tests
            result=run_tests(b,a.suite)
        print(json.dumps(result,indent=2));return 1 if result['status']=='FAIL' else 2 if result['status'] in ('BLOCKED','ATTENTION') else 0
    except Unavailable as e:print(json.dumps({'status':'NOT AVAILABLE','reason':str(e)}));return 3
    except (ProbeError,OSError,ValueError,subprocess.SubprocessError) as e:print(json.dumps({'status':'BLOCKED','reason':str(e)}));return 2
if __name__=='__main__':raise SystemExit(main())
