"""Isolated local container checks; original native full regression remains separate."""
import json,socket,subprocess,sys,time,uuid,urllib.error,urllib.request
from unittest.mock import patch
from docker_backend import ROOT,LOCAL,docker,engine,request
from runtime import ProbeError,Unavailable,read_json,write_json as state_write_json
from evidence import publish_json as write_json,PublicationError

RUNTIME_CHECKS=['health-and-identity','idempotent-start','resource-config','nonroot-readonly-no-host-mounts','least-privilege','loopback-publication','effective-cgroup-and-uid','readonly-enforcement-tmp-writable','unchanged-independent-reference','legacy-calculation','native-container-scientific-state-parity','invalid','oversized','timeout','timeout-recovery','occupied-port-preserved','isolated-second-instance','failed-readiness-rolls-back-only-owned-container','changed-identity-refuses-operation','active-worker-before-stop','owned-stop-removes-namespace','repeated-stop']

def _run_legacy(b,suite):
    if suite not in ('all','integration','reference','unit','regression'):raise Unavailable('Suite belongs to a future science stage')
    if suite in ('unit','regression'):
        # Pure launcher units are platform-independent; the qualified toolchain checks run in WSL.
        p=subprocess.run([sys.executable,str(ROOT/'scripts/feasibility/science/bridge.py'),'test','--profile','wsl','--suite',suite],capture_output=True,text=True,timeout=180)
        return {'status':'PASS' if p.returncode==0 else 'FAIL','suite':'shared-'+suite+'-via-wsl','exit':p.returncode,'output':p.stdout[-3000:]}
    run='prep-docker-'+time.strftime('%Y%m%dT%H%M%SZ',time.gmtime())+'-'+uuid.uuid4().hex[:6]
    evidence=ROOT/'docs/genesis/technical-research/evidence/runs'/run;evidence.mkdir(parents=True)
    rows=[];name='test-'+uuid.uuid4().hex[:8];second=name+'-second';record=None;reference_state='NOT RUN';publication_failure=None
    def check(label,test,detail=None):
        passed=bool(test);rows.append({'name':label,'status':'PASS' if passed else 'FAIL','detail':detail});write_json(evidence/'checks.json',rows)
        if not passed:raise ProbeError('Check failed: '+label)
    try:
        write_json(evidence/'engine.json',engine());started=b.start(name,0);record=read_json(b.directory(name)/'state.json');port=record['port'];value=b.inspect(record)
        check('health-and-identity',started['identity_verified'])
        check('idempotent-start',b.start(name)['idempotent'])
        hc=value['HostConfig'];write_json(evidence/'container-policy.json',{'user':value['Config']['User'],'host_config':{k:hc[k] for k in ['ReadonlyRootfs','Memory','MemorySwap','NanoCpus','PidsLimit','CapDrop','SecurityOpt','Tmpfs','LogConfig','PortBindings','Init']},'mounts':value['Mounts'],'image':value['Image']})
        check('resource-config',hc['Memory']==536870912 and hc['MemorySwap']==536870912 and hc['NanoCpus']==2000000000 and hc['PidsLimit']==64)
        check('nonroot-readonly-no-host-mounts',value['Config']['User']=='10001:10001' and hc['ReadonlyRootfs'] and not value['Mounts'] and hc['Init'])
        check('least-privilege',hc['CapDrop']==['ALL'] and 'no-new-privileges:true' in hc['SecurityOpt'])
        check('loopback-publication',hc['PortBindings']=={'5091/tcp':[{'HostIp':'127.0.0.1','HostPort':str(port)}]})
        actual=docker('exec',record['id'],'sh','-c','cat /sys/fs/cgroup/memory.max /sys/fs/cgroup/cpu.max /sys/fs/cgroup/pids.max; id -u')
        check('effective-cgroup-and-uid',actual.splitlines()==['536870912','200000 100000','64','10001'],actual)
        denied=docker('exec',record['id'],'sh','-c','if touch /opt/genesis/forbidden 2>/dev/null; then echo FAILED; else echo READ_ONLY; fi; touch /tmp/allowed')
        check('readonly-enforcement-tmp-writable',denied=='READ_ONLY')
        if suite in ('reference','all','regression'):
            python=ROOT/'prototypes/platform-feasibility/science/.venv/Scripts/python.exe'
            if not python.exists():raise ProbeError('Existing Windows scientific venv absent; no automatic installation')
            reference_state='STARTED'
            p=subprocess.run([str(python),str(PathHere/'docker_reference.py'),record['id'],str(evidence/'reference.json')],capture_output=True,text=True,timeout=120)
            reference_state='PASS' if p.returncode==0 else 'FAIL'
            check('unchanged-independent-reference',p.returncode==0,p.stdout[-1500:]+p.stderr[-1500:])
        response=request(port,'/run',{'steps':4096,'seed':42});write_json(evidence/'calculation.json',response);check('legacy-calculation',response.get('state') is not None)
        native=read_json(ROOT/'.local/science/bridge.json')
        worker=native['checkout']+'/.local/target-science/release/genesis-science-smoke'
        p=subprocess.run(['wsl','-d','ExodusFeasibility','-u','genesis','--',worker],input=json.dumps({'steps':4096,'seed':42}),capture_output=True,text=True,timeout=10)
        native_state=json.loads(p.stdout)['state'];write_json(evidence/'native-parity.json',{'expected':'Exact same worker artifact and request: all scientific state fields equal; runtime excluded','native':native_state,'container':response['state']})
        check('native-container-scientific-state-parity',p.returncode==0 and native_state==response['state'])
        for label,path,payload,expected in [('invalid','/run',{'steps':0,'seed':42},400),('oversized','/run',{'padding':'x'*5000},413),('timeout','/run?timeoutFixture=1',{'steps':4096,'seed':42},504)]:
            try:request(port,path,payload);code=200
            except urllib.error.HTTPError as e:code=e.code
            check(label,code==expected,code)
        check('timeout-recovery',request(port,'/run',{'steps':4096,'seed':42})['state']==response['state'])
        with socket.socket() as foreign:
            foreign.bind(('127.0.0.1',0));foreign.listen();occupied=foreign.getsockname()[1]
            try:b.start(second,occupied);blocked=False
            except OSError:blocked=True
            check('occupied-port-preserved',blocked and foreign.getsockname()[1]==occupied)
        check('isolated-second-instance',b.start(second,0)['identity_verified'] and b.status(name)['identity_verified']);b.stop(second)
        with patch('docker_backend.request',side_effect=OSError('Injected readiness transport failure')):
            try:b.start(second,0);rolled_back=False
            except ProbeError:rolled_back=not (b.directory(second)/'state.json').exists()
        check('failed-readiness-rolls-back-only-owned-container',rolled_back and b.status(name)['identity_verified'])
        # Forge only an in-memory record; never relax the persisted ownership record.
        forged=dict(record);forged['Created']='not-the-original-creation'
        try:b.inspect(forged);guard=False
        except ProbeError:guard=True
        check('changed-identity-refuses-operation',guard)
        write_json(evidence/'runtime-stats.json',json.loads(docker('stats','--no-stream','--format','{{json .}}',record['id'])))
        # Stop while a deliberately delayed legacy worker is active. Removal of the
        # verified container destroys its PID namespace, including its descendants.
        with socket.create_connection(('127.0.0.1',port),timeout=3) as connection:
            body=b'{"steps":4096,"seed":42}'
            connection.sendall(b'POST /run?timeoutFixture=1 HTTP/1.1\r\nHost: localhost\r\nContent-Length: '+str(len(body)).encode()+b'\r\nContent-Type: application/json\r\n\r\n'+body)
            time.sleep(.2)
            processes=docker('top',record['id'],'-eo','pid,args')
            check('active-worker-before-stop','--delay-test' in processes,processes[-2000:])
            check('owned-stop-removes-namespace',b.stop(name)['status']=='STOPPED')
        check('repeated-stop',b.stop(name)['mutation']=='none')
    except PublicationError as e:
        publication_failure=e.diagnostic;rows.append({'name':'evidence-publication','status':'FAIL','category':'EVIDENCE_PUBLICATION','detail':e.diagnostic})
    except Exception as e:rows.append({'name':'execution','status':'FAIL','detail':str(e)})
    finally:
        for instance in (second,name):
            try:b.stop(instance)
            except Exception as e:rows.append({'name':'cleanup','status':'FAIL','detail':str(e)})
    expected=[check for check in RUNTIME_CHECKS if suite in ('reference','all','regression') or check!='unchanged-independent-reference'];executed={row['name'] for row in rows}
    result={'status':'PASS' if all(r['status']=='PASS' for r in rows) and set(expected)<=executed else 'FAIL','run_id':run,'suite':suite,'checks':rows,'source_id':b.source['id'],'reference_execution':reference_state,'publication_failure':publication_failure,'not_run':[{'name':check,'status':'NOT RUN','reason':'Execution ended before this check'} for check in expected if check not in executed],'scope':'local PREP container; legacy fixture only; no R0 or production qualification'}
    write_json(evidence/'summary.json',result);state_write_json(LOCAL/'latest-test.json',{'run_id':run,'status':result['status']})
    return {k:v for k,v in result.items() if k!='checks'}|{'passed':sum(r['status']=='PASS' for r in rows),'failed':sum(r['status']=='FAIL' for r in rows)}
PathHere=__import__('pathlib').Path(__file__).resolve().parent


def run_tests(b,selection):
    from suite_registry import select_suites,outcome
    def legacy(entry):return _run_legacy(b,entry['handler'])
    def synthetic(entry):
        mode=entry.get('synthetic_result','pass')
        if mode=='exception':raise RuntimeError('Synthetic Docker suite exception')
        status={'pass':'PASS','zero':'BLOCKED','skip':'BLOCKED','blocked':'BLOCKED','fail':'FAIL','unexpected-success':'FAIL'}.get(mode,'BLOCKED')
        return {'status':status,'executed':0 if mode=='zero' else 1,'scope':'synthetic infrastructure only'}
    def recovery(entry):
        from test_docker_recovery import run_recovery
        return run_recovery(b)
    handlers={name:legacy for name in ['unit','reference','integration','regression']};handlers.update({'synthetic-probe':synthetic,'docker-recovery':recovery})
    from r0_docker import run as foundation_run
    for name in ['contract','foundation-reference','visual-fixture','hardening']:handlers[name]=lambda entry:foundation_run(b,entry)
    plan,deferred=select_suites(b.manifest,selection,'container',handlers)
    records=[];run='prep-r-container-'+time.strftime('%Y%m%dT%H%M%SZ',time.gmtime())+'-'+uuid.uuid4().hex[:6]
    folder=ROOT/'docs/genesis/technical-research/evidence/runs'/run;folder.mkdir(parents=True)
    for name,entry,handler in plan:
        started=time.monotonic()
        try:
            result=handler(entry)
            executed=result.get('passed',result.get('executed',0))
            if entry['handler'] in ('unit','regression'):
                # The native bridge requires a successful export; read that exact
                # exported child run rather than treating a zero exit as assertions.
                import re
                ids=re.findall(r'prep-[0-9]{8}T[0-9]{6}Z-[a-z0-9]+',result.get('output',''))
                if not ids:raise ProbeError('Delegated suite lacks exported run evidence')
                evidence=ROOT/'docs/genesis/technical-research/evidence/runs'/ids[-1]/'summary.json'
                native=read_json(evidence);executed=sum(native['counts'].values());result.update(executed=executed,native_run=ids[-1],scope='Explicit native '+entry['handler']+' delegation')
                if native['status']!='PASS':result['status']=native['status']
            if not executed:result['status']='BLOCKED';result['reason']='No executed assertions'
        except Exception as error:result={'status':'FAIL','reason':str(error),'executed':0}
        record={'suite':name,'handler':entry['handler'],'elapsed_s':time.monotonic()-started,**result};records.append(record);write_json(folder/(name+'-result.json'),record)
    result={'status':outcome(records),'run_id':run,'profile':'container','selection':selection,'source_id':b.source['id'],'suites':records,'deferred':deferred,'executed_by_suite':{r['suite']:r.get('passed',r.get('executed',0)) for r in records}}
    write_json(folder/'summary.json',result);return {k:v for k,v in result.items() if k!='suites'}
