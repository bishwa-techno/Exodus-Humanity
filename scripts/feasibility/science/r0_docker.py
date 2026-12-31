"""Direct read-only container execution of R0 artifacts; no native fallback."""
import hashlib,json,subprocess,sys,time,uuid
from runtime import ProbeError,read_json
from evidence import publish_json
def run(b,entry):
    from docker_backend import docker,ROOT
    mode=entry['handler'];run='r0-container-'+time.strftime('%Y%m%dT%H%M%SZ',time.gmtime())+'-'+uuid.uuid4().hex[:6];out=ROOT/'docs/genesis/technical-research/evidence/runs'/run;out.mkdir(parents=True);rows=[]
    def check(id,actual,expected):
        rows.append({'id':id,'status':'PASS' if actual==expected else 'FAIL','observed':actual,'expected':expected});publish_json(out/'checks.json',rows)
    if mode=='visual-fixture':
        p=subprocess.run([sys.executable,str(ROOT/'scripts/feasibility/science/bridge.py'),'test','--profile','wsl','--suite','visual-fixture'],capture_output=True,text=True,timeout=180)
        (out/'delegated.log').write_text(p.stdout[-100000:]+p.stderr[-5000:]);import re
        ids=re.findall(r'prep-[0-9]{8}T[0-9]{6}Z-[a-z0-9]+',p.stdout)
        if not ids:raise ProbeError('No current delegated visual evidence')
        summary=read_json(ROOT/'docs/genesis/technical-research/evidence/runs'/ids[-1]/'summary.json')
        check('explicit-wsl-windows-adapter-delegation',{'exit':p.returncode,'status':summary['status'],'source':summary['source']['id']},{'exit':0,'status':'PASS','source':b.source['id']})
        result={'status':'PASS' if all(r['status']=='PASS' for r in rows) else 'FAIL','executed':sum(summary['counts'].values()),'scope':'Explicit WSL/Windows Node delegation; no Docker UI, Node or GPU claim','native_run':ids[-1],'run_id':run};publish_json(out/'summary.json',result);return result
    name='r0-test-'+uuid.uuid4().hex[:8];record=None
    try:
        b.start(name,0);record=read_json(b.directory(name)/'state.json');cid=record['id']
        check('source-bound-container',record['source_id'],b.source['id'])
        image=b.image();artifacts={r['file']:r['sha256'] for r in image['artifacts']}
        for artifact in ['foundation','foundation-codec/FoundationCodec.dll','fixtures/catalog.json']:
            check('container-artifact-'+artifact,docker('exec',cid,'sha256sum','/opt/genesis/'+artifact).split()[0],artifacts[artifact])
        data=ROOT/'prototypes/science-platform/foundation/fixtures';catalog=read_json(data/'catalog.json')
        for file in ['catalog.json']+catalog['files']:check('fixture-byte-parity-'+file,docker('exec',cid,'sha256sum','/opt/genesis/fixtures/'+file).split()[0],hashlib.sha256((data/file).read_bytes()).hexdigest())
        extra={'/opt/genesis/fixtures/extensions/s09-effect-context-v2.json':data/'extensions/s09-effect-context-v2.json'}
        extra['/opt/genesis/fixtures/extensions/s10-missing-entity-v2.json']=data/'extensions/s10-missing-entity-v2.json'
        extra.update({'/opt/genesis/corpus/'+p.name:p for p in (data.parent/'corpus').glob('*.json')})
        extra.update({'/opt/genesis/foundation-codec/'+p.name:p for p in (data.parent/'schemas').glob('*.json')})
        observed={line.split()[1]:line.split()[0] for line in docker('exec',cid,'sha256sum',*sorted(extra)).splitlines()}
        check('direct-extension-corpus-schema-byte-parity',observed,{name:hashlib.sha256(p.read_bytes()).hexdigest() for name,p in extra.items()})
        report=json.loads(docker('exec',cid,'/opt/genesis/foundation','report','/opt/genesis/fixtures'));check('direct-rust-report',report['status'],'PASS');publish_json(out/'report.json',report)
        if mode=='hardening':
            import shutil
            from docker_backend import CONTEXT
            from hardening import run as corpus_run
            def execute(language,operation,path):
                filename=path.name
                if filename!=str(path.relative_to(ROOT/'prototypes/science-platform/foundation/corpus')):raise ProbeError('Unexpected corpus path')
                command=['/opt/genesis/foundation',operation,'/opt/genesis/corpus/'+filename] if language=='rust' else ['dotnet','/opt/genesis/foundation-codec/FoundationCodec.dll','/opt/genesis/corpus/'+filename]
                started=time.monotonic();p=subprocess.run([shutil.which('docker'),'--context',CONTEXT,'exec',cid,*command],capture_output=True,text=True,encoding='utf-8',errors='strict',timeout=30)
                try:value=json.loads(p.stdout)
                except ValueError:raise ProbeError('Container reader supplied no JSON: '+p.stderr[-2000:])
                return p.returncode,value,time.monotonic()-started
            result=corpus_run(ROOT,out/'hardening-result.json',execute=execute,languages=('rust','dotnet'))
            for row in result['checks']:check(row['id'],row['status'],'PASS')
        elif mode=='contract':
            for file in catalog['files']:
                rust=json.loads(docker('exec',cid,'/opt/genesis/foundation','validate','/opt/genesis/fixtures/'+file));net=json.loads(docker('exec',cid,'dotnet','/opt/genesis/foundation-codec/FoundationCodec.dll','/opt/genesis/fixtures/'+file))
                check('direct-rust-dotnet-'+file,{'structural':net['structural_status'],'scientific':net['scientific_status'],'id':net['fixture_id'],'semantics':net['semantics']},{'structural':'STRUCTURALLY_VALID','scientific':'NOT_EVALUATED','id':rust['fixture_id'],'semantics':rust['semantics']})
                from hardening import transport_equal
                transport_equal(rust['projection'],net['projection']);check('direct-full-transport-'+file,True,True)
        else:
            for fixture in report['fixtures']:
                for row in fixture['checks']:check(fixture['fixture_id']+'/'+row['id'],row['status'],'PASS')
            bridge=read_json(ROOT/'.local/science/bridge.json');p=subprocess.run(['wsl','-d','ExodusFeasibility','-u','genesis','--','cat',bridge['checkout']+'/.local/science/r0/report.json'],capture_output=True,text=True,timeout=10)
            if p.returncode:raise ProbeError('Current native R0 report unavailable')
            check('native-container-report-semantic-parity',report,json.loads(p.stdout))
    except Exception as error:check('r0-runtime-error',str(error),'no runtime error')
    finally:
        if record:
            try:b.stop(name)
            except Exception as error:check('owned-cleanup-error',str(error),'owned cleanup complete')
    check('owned-container-stopped',b.status(name)['status'],'STOPPED')
    result={'status':'PASS' if rows and all(r['status']=='PASS' for r in rows) else 'FAIL','executed':len(rows),'passed':sum(r['status']=='PASS' for r in rows),'run_id':run,'source_id':b.source['id'],'scope':'Direct immutable Linux container Rust/.NET R0 fixtures; no SDK, UI or scientific solver'};publish_json(out/'summary.json',result);return result
