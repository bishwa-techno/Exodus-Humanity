"""Bounded local kind qualification of the legacy fixture, never production science."""
import copy,json,math,socket,statistics,subprocess,sys,time,uuid
from pathlib import Path
from unittest.mock import patch
from kubernetes_backend import ROOT,LOCAL
from docker_backend import docker,request
from runtime import ProbeError,read_json,write_json,Unavailable
from suite_registry import select_suites,outcome

def run_tests(b,selection):
    def native_unit(entry):
        p=subprocess.run([sys.executable,str(ROOT/'scripts/feasibility/science/bridge.py'),'test','--suite','unit'],capture_output=True,text=True,timeout=180)
        import re
        ids=re.findall(r'prep-[0-9]{8}T[0-9]{6}Z-[a-z0-9]+',p.stdout)
        if p.returncode or not ids:raise ProbeError('Shared native unit/export failed: '+p.stderr[-1000:])
        result=read_json(ROOT/'docs/genesis/technical-research/evidence/runs'/ids[-1]/'summary.json')
        return {'status':result['status'],'executed':sum(result['counts'].values()),'scope':'Explicit shared native no-service unit delegation','native_run':ids[-1]}
    handlers={'unit':native_unit,'kubernetes-runtime':lambda entry:runtime_checks(b)}
    plan,deferred=select_suites(b.docker.manifest,selection,'kubernetes',handlers);records=[]
    for name,entry,handler in plan:
        try:result=handler(entry)
        except Exception as e:result={'status':'FAIL','executed':0,'reason':str(e)}
        if not result.get('executed'):result['status']='BLOCKED'
        records.append({'suite':name,**result})
    run='prep-r-kubernetes-selection-'+time.strftime('%Y%m%dT%H%M%SZ',time.gmtime())+'-'+uuid.uuid4().hex[:6];folder=ROOT/'docs/genesis/technical-research/evidence/runs'/run
    result={'status':outcome(records),'run_id':run,'source_id':b.source['id'],'profile':'kubernetes','suites':records,'deferred':deferred};write_json(folder/'summary.json',result);return result

def runtime_checks(b):
    run='prep-r-kubernetes-'+time.strftime('%Y%m%dT%H%M%SZ',time.gmtime())+'-'+uuid.uuid4().hex[:6];folder=ROOT/'docs/genesis/technical-research/evidence/runs'/run;folder.mkdir(parents=True)
    checks=[];name='test-'+uuid.uuid4().hex[:8];second=name+'-two';record=None
    def check(label,passed,observed=None):
        checks.append({'id':label,'status':'PASS' if passed else 'FAIL','observed':observed});write_json(folder/'checks.json',checks)
        if not passed:raise ProbeError('Kubernetes check failed: '+label)
    try:
        doctor=b.doctor();write_json(folder/'doctor.json',doctor);check('K01-local-node-ready',doctor['status']=='READY')
        node=b.cluster_record();write_json(folder/'baseline-node-stats.json',json.loads(docker('stats','--no-stream','--format','{{json .}}',node['id'])))
        started=time.monotonic();result=b.start(name,0);cold=time.monotonic()-started;record=read_json(b.directory(name)/'state.json');port=record['port'];namespace=record['namespace']
        check('K02-ready-image-source',result['status']=='RUNNING' and result['identity_verified'])
        image=read_json(ROOT/'.local/science/docker/image.json');args=['/opt/genesis/worker',*['/opt/genesis/'+a['file'] for a in image['artifacts'] if a['file'].startswith('host/')]]
        hashes=b.kubectl_command('-n',namespace,'exec','deployment/legacy-orbit-host','--','sha256sum',*args)
        expected={('/opt/genesis/worker' if a['file']=='worker' else '/opt/genesis/'+a['file']):a['sha256'] for a in image['artifacts']}
        observed={line.split()[1]:line.split()[0] for line in hashes.splitlines()};check('K02-artifact-hashes-match-prepared-image',observed==expected,observed)
        pods=json.loads(b.kubectl_command('-n',namespace,'get','pods','-o','json'))['items'];pod=pods[0];pod_uid=pod['metadata']['uid'];write_json(folder/'pod-policy.json',{'spec':pod['spec'],'status':pod['status']})
        # Finite synthetic Job uses the same approved image; no probe-image download.
        dns='legacy-orbit-host.'+namespace+'.svc.cluster.local'
        script="getent hosts "+dns+"; exec 3<>/dev/tcp/"+dns+"/5091; printf 'GET /health HTTP/1.1\\r\\nHost: localhost\\r\\nConnection: close\\r\\n\\r\\n' >&3; cat <&3"
        job={'apiVersion':'batch/v1','kind':'Job','metadata':{'name':'dns-health-probe','namespace':namespace,'labels':record['labels']},'spec':{'backoffLimit':0,'activeDeadlineSeconds':15,'template':{'metadata':{'labels':record['labels']},'spec':{'restartPolicy':'Never','automountServiceAccountToken':False,'containers':[{'name':'probe','image':record['tag'],'imagePullPolicy':'Never','command':['/bin/bash','-ec',script],'resources':{'requests':{'cpu':'25m','memory':'16Mi'},'limits':{'cpu':'100m','memory':'64Mi'}},'securityContext':{'runAsUser':10001,'runAsNonRoot':True,'readOnlyRootFilesystem':True,'allowPrivilegeEscalation':False,'capabilities':{'drop':['ALL']},'seccompProfile':{'type':'RuntimeDefault'}}}]}}}}
        path=b.directory(name)/'probe.json';write_json(path,job);b.kubectl_command('create','-f',path);b.kubectl_command('-n',namespace,'wait','--for=condition=complete','job/dns-health-probe','--timeout=25s',timeout=35)
        probe=b.kubectl_command('-n',namespace,'logs','job/dns-health-probe','--limit-bytes=4096');check('K03-in-cluster-service-DNS-and-HTTP','200 OK' in probe and '"status":"ok"' in probe,probe)
        check('K04-loopback-idempotence',b.start(name)['idempotent'] and request(port)['status']=='ok')
        configuration={'kubectl':b.kubectl,'kubeconfig':str(b.kubeconfig),'context':b.context,'namespace':namespace};config=b.directory(name)/'reference-transport.json';write_json(config,configuration)
        p=subprocess.run([str(ROOT/'prototypes/platform-feasibility/science/.venv/Scripts/python.exe'),str(ROOT/'scripts/feasibility/science/kubernetes_reference.py'),str(config),str(folder/'reference.json')],capture_output=True,text=True,timeout=120)
        check('K05-unchanged-independent-reference',p.returncode==0,p.stdout[-1000:]+p.stderr[-1000:])
        state=request(port,'/run',{'steps':4096,'seed':42})['state'];bridge=read_json(ROOT/'.local/science/bridge.json')
        p=subprocess.run(['wsl','-d','ExodusFeasibility','-u','genesis','--',bridge['checkout']+'/.local/target-science/release/genesis-science-smoke'],input=json.dumps({'steps':4096,'seed':42}),capture_output=True,text=True,timeout=10)
        native=json.loads(p.stdout)['state'];check('K05-native-kubernetes-state-parity',state==native)
        policy=pod['spec']['containers'][0]['securityContext'];check('K06-policy',policy['runAsUser']==10001 and policy['readOnlyRootFilesystem'] and not policy['allowPrivilegeEscalation'] and policy['capabilities']['drop']==['ALL'] and not pod['spec']['automountServiceAccountToken'])
        actual=b.kubectl_command('-n',namespace,'exec','deployment/legacy-orbit-host','--','sh','-c','id -u; cat /sys/fs/cgroup/memory.max /sys/fs/cgroup/cpu.max /sys/fs/cgroup/pids.max; if touch /opt/genesis/forbidden 2>/dev/null; then echo FAILED; else echo READ_ONLY; fi; touch /tmp/allowed')
        check('K06-effective-nonroot-memory-cpu-pids-readonly',actual.splitlines()==['10001','536870912','200000 100000','64','READ_ONLY'],actual)
        kubelet=json.loads(b.kubectl_command('get','--raw','/api/v1/nodes/'+doctor['nodes'][0]['name']+'/proxy/configz'))['kubeletconfig'];write_json(folder/'kubelet-policy.json',{k:kubelet.get(k) for k in ['podPidsLimit','containerLogMaxSize','containerLogMaxFiles']})
        check('K06-effective-kubelet-log-policy',kubelet['containerLogMaxSize']=='512Ki' and kubelet['containerLogMaxFiles']==3)
        # Replacement is observed; port-forward recovery is an explicit rebuild,
        # not a claim that interrupted requests or in-memory jobs survive.
        if pod['metadata']['labels'].get('org.exodus.run')!=record['run']:raise ProbeError('Replacement target label mismatch')
        b.kubectl_command('-n',namespace,'delete','pod',pod['metadata']['name'],'--wait=true','--timeout=20s')
        b.kubectl_command('-n',namespace,'rollout','status','deployment/legacy-orbit-host','--timeout=45s',timeout=55)
        replacement=json.loads(b.kubectl_command('-n',namespace,'get','pods','-o','json'))['items'][0]
        check('K08-deployment-replaces-owned-pod',replacement['metadata']['uid']!=pod_uid)
        b.start(name,port,rebuild=True);record=read_json(b.directory(name)/'state.json');namespace=record['namespace'];check('K08-explicit-forward-recovery',b.status(name)['identity_verified'])
        with socket.socket() as foreign:
            foreign.bind(('127.0.0.1',0));foreign.listen()
            try:b.start(second,foreign.getsockname()[1]);collision=False
            except OSError:collision=True
            check('K09-foreign-port-preserved',collision)
        check('K09-second-instance',b.start(second,0)['identity_verified'] and b.status(name)['identity_verified']);b.stop(second)
        forged=copy.deepcopy(record);forged['namespace_uid']='not-the-real-uid'
        try:b.namespace(forged);refused=False
        except ProbeError:refused=True
        check('K09-wrong-namespace-uid-refused',refused)
        with patch('kubernetes_backend.request',side_effect=OSError('Injected forwarded identity failure')):
            try:b.start(second,0);rolled=False
            except ProbeError:rolled=not (b.directory(second)/'pending.json').exists()
        check('K07-readiness-rollback',rolled and b.status(name)['identity_verified'])
        samples=[];payload={'steps':4096,'seed':42}
        for _ in range(20):
            began=time.perf_counter();request(port,'/run',payload);samples.append((time.perf_counter()-began)*1000)
        measurements={'cold_start_s':cold,'warm_requests':20,'payload_bytes':len(json.dumps(payload).encode()),'roundtrip_ms':samples,'median_ms':statistics.median(samples),'p95_nearest_rank_ms':sorted(samples)[math.ceil(.95*len(samples))-1],'stdev_ms':statistics.stdev(samples),'scope':'Windows loopback,API/process/worker roundtrip; no GPU/network-per-step/production throughput inference'};write_json(folder/'measurements.json',measurements)
        write_json(folder/'loaded-node-stats.json',json.loads(docker('stats','--no-stream','--format','{{json .}}',node['id'])));check('K12-bounded-observations',len(samples)==20,measurements)
        check('K10-stop',b.stop(name)['status']=='STOPPED');check('K10-repeat-stop',b.stop(name).get('mutation')=='none')
    except Exception as e:checks.append({'id':'execution','status':'FAIL','reason':str(e)})
    finally:
        for instance in (second,name):
            try:b.stop(instance)
            except Exception as e:checks.append({'id':'cleanup','status':'FAIL','reason':str(e)})
    result={'status':outcome(checks),'run_id':run,'source_id':b.source['id'],'profile':'kubernetes','executed':len(checks),'checks':checks,'not_run':{'K11':'Full batch timeout/failure matrix optional; only finite DNS Job success exercised','K13':'Cluster teardown performed separately after qualification; see master cleanup evidence'}};write_json(folder/'summary.json',result);return {k:v for k,v in result.items() if k!='checks'}
