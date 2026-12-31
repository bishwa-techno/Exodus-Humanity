"""R0 build preparation and actual contract/reference checks, never a solver."""
import argparse,copy,hashlib,importlib.util,json,math,os,subprocess,sys,tempfile,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from runtime import source_identity,read_json,write_json,ProbeError

def module(path,name):
    spec=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(spec);sys.modules[name]=m;spec.loader.exec_module(m);return m
def execute(args,expect=0):
    p=subprocess.run(list(map(str,args)),capture_output=True,text=True,timeout=60)
    if p.returncode!=expect:raise ProbeError(f'Command exit {p.returncode}, expected {expect}: '+p.stdout[-2500:]+p.stderr[-2500:])
    return json.loads(p.stdout)
def settings(root):
    base=root/'prototypes/science-platform/foundation';data=base/'fixtures';binary=root/'.local/target-science/release/genesis-foundation';dotnet=Path.home()/'.local/dotnet/dotnet';dll=root/'.local/science/r0-codec/FoundationCodec.dll'
    return base,data,binary,dotnet,dll
def prepare(root):
    base,data,binary,_,_=settings(root);report=execute([binary,'report',data]);
    if report['status']!='PASS':raise ProbeError('R0 fixture report failed')
    out=root/'.local/science/r0';write_json(out/'report.json',report)
    from hardening import run as hardening_run
    hardening=hardening_run(root,out/'hardening-report.json')
    if hardening['status']!='PASS':raise ProbeError('R0-R structural/authority corpus failed; inspect hardening-report.json')
    m=read_json(root/'prototypes/science-platform/manifest.json');source=source_identity(root,m)
    names=[n for n in source['files'] if n.startswith(('prototypes/science-platform/foundation/fixtures/','prototypes/science-platform/foundation/corpus/','prototypes/science-platform/foundation/schemas/','prototypes/science-platform/visual-foundation/'))]
    meta={'schema_version':1,'catalog_id':report['catalog_id'],'source_id':source['id'],'base_commit':source['commit'],'evidence':'recorded Rust authority and independent structural corpus; synthetic/reference only','hashes':{n:source['files'][n] for n in names},'report_sha256':hashlib.sha256((out/'report.json').read_bytes()).hexdigest(),'hardening_sha256':hashlib.sha256((out/'hardening-report.json').read_bytes()).hexdigest(),'binary_sha256':hashlib.sha256(binary.read_bytes()).hexdigest()};write_json(out/'meta.json',meta);return {'status':'PASS','checks':report['passed'],'source_id':source['id']}
def run(root,mode,out):
    started=time.monotonic();base,data,binary,dotnet,dll=settings(root);codec=module(base/'codec.py','r0_independent_codec');checks=[]
    def check(id,fn,expected='assertions satisfied'):
        try:observed=fn();checks.append(dict(id=id,status='PASS',expected=expected,observed=observed))
        except Exception as e:checks.append(dict(id=id,status='FAIL',expected=expected,observed=repr(e)))
    def equal(a,b):
        if a!=b:raise AssertionError(str((a,b))[:3000])
        return a
    def reference_equal(a,b,path='reference'):
        # Canonical files stay byte-identical across profiles; regenerating sin/cos
        # with Windows/Linux libm may differ by ulps. Integer times/IDs stay exact.
        if isinstance(a,float) or isinstance(b,float):
            if type(a) not in (int,float) or type(b) not in (int,float) or not math.isfinite(a) or not math.isfinite(b) or abs(a-b)>1e-12+1e-12*abs(b):raise AssertionError((path,a,b))
        elif isinstance(a,dict):
            equal(set(a),set(b))
            for k in a:reference_equal(a[k],b[k],path+'.'+k)
        elif isinstance(a,list):
            equal(len(a),len(b))
            for i,(x,y) in enumerate(zip(a,b)):reference_equal(x,y,path+f'[{i}]')
        else:equal(a,b)
    if mode=='contract':
        for name in read_json(data/'catalog.json')['files']:
            def parity(name=name):
                from hardening import transport_equal
                begin=time.perf_counter();rust=execute([binary,'validate',data/name]);py=codec.load(data/name);net=execute([dotnet,dll,data/name]);equal(py.fixture_id,rust['fixture_id']);equal(net['fixture_id'],rust['fixture_id']);equal(py.summary(),rust['semantics']);equal(net['semantics'],rust['semantics']);equal(net['structural_status'],'STRUCTURALLY_VALID');equal(net['scientific_status'],'NOT_EVALUATED');transport_equal(py.projection(),rust['projection']);transport_equal(net['projection'],rust['projection']);return {'semantics':rust['semantics'],'full_transport':'all fields compared','independent_readers':'structural only, scientific NOT_EVALUATED','codecs':['Rust WSL','Python WSL','.NET WSL'],'bytes':(data/name).stat().st_size,'three_codec_elapsed_s':time.perf_counter()-begin}
            check('codec-parity-'+name,parity)
        solar=read_json(data/'s01-solar.json');track=read_json(data/'s05-trajectories.json');timefixture=read_json(data/'s03-time.json');ctx=read_json(data/'s06-context.json')
        mutations=[]
        def mutate(id,original,fn,code,portable=True):
            value=copy.deepcopy(original);fn(value);mutations.append((id,value,code,portable))
        mutate('unknown-top-field',solar,lambda v:v.update(unknown=1),'E_SCHEMA')
        mutate('version',solar,lambda v:v.update(schema_version=2),'E_VERSION')
        mutate('duplicate-entity',solar,lambda v:v['payload']['data']['entities'].append(copy.deepcopy(v['payload']['data']['entities'][0])),'E_DUPLICATE')
        mutate('missing-relationship',solar,lambda v:v['payload']['data']['relationships'][0].update(to='missing'),'E_MISSING')
        mutate('expired-component',solar,lambda v:v['payload']['data']['entities'][0]['validity'].update(until={'seconds':'-1','nanos':0,'epoch':'genesis-epoch','scale':'coordinate'}),'E_TIME')
        mutate('future-component',solar,lambda v:v['payload']['data']['entities'][0]['validity'].update(**{'from':{'seconds':'1','nanos':0,'epoch':'genesis-epoch','scale':'coordinate'}}),'E_EXPIRED')
        mutate('frame-mismatch',solar,lambda v:v['payload']['data']['entities'][0]['kinematics'].update(frame='missing'),'E_FRAME')
        mutate('time-mismatch',solar,lambda v:v['payload']['data']['entities'][0]['kinematics']['time'].update(nanos=1),'E_TIME')
        mutate('negative-mass',solar,lambda v:v['payload']['data']['entities'][0].update(mass_kg=-1),'E_RANGE')
        mutate('codec-summary-overflow',solar,lambda v:[e.update(mass_kg=1e308) for e in v['payload']['data']['entities']],'E_FINITE')
        mutate('unknown-nested-field',solar,lambda v:v['payload']['data']['entities'][0].update(arbitrary_property=1),'E_SCHEMA')
        mutate('missing-nullable-field',solar,lambda v:v['payload']['data']['entities'][0].pop('mass_kg'),'E_SCHEMA')
        mutate('unknown-request-field',ctx,lambda v:v['payload']['data']['cases'][0]['request'].update(unknown=1),'E_SCHEMA')
        mutate('rotating-frame',solar,lambda v:v['payload']['data']['frame'].update(dynamic=True),'E_FRAME')
        mutate('time-canonical',timefixture,lambda v:v['payload']['data']['base'].update(seconds='01'),'E_CANONICAL_INTEGER')
        mutate('time-overflow',timefixture,lambda v:v['payload']['data']['base'].update(seconds='9223372036854775808'),'E_CANONICAL_INTEGER')
        mutate('time-nanos',timefixture,lambda v:v['payload']['data']['base'].update(nanos=1000000000),'E_RANGE')
        mutate('nonmonotonic',track,lambda v:v['payload']['data']['trajectories'][0]['samples'][1].update(time=copy.deepcopy(v['payload']['data']['trajectories'][0]['samples'][0]['time'])),'E_TIME')
        mutate('expired-field',ctx,lambda v:v['payload']['data']['fields'][0]['validity'].update(until={'seconds':'-1','nanos':0,'epoch':'genesis-epoch','scale':'coordinate'}),'E_COMPARE',False)
        # Context cases carry expected errors; a changed source fixture must fail its recorded expectation.
        for id,value,code,portable in mutations:
            def negative(value=value,code=code,portable=portable):
                with tempfile.TemporaryDirectory(dir=root/'.local/science') as temp:
                    p=Path(temp)/'negative.json';p.write_text(json.dumps(value,allow_nan=False));rust=execute([binary,'validate',p],1);equal(rust['status'],'REJECTED');equal(rust['error']['code'],code)
                    if portable:
                        structural_bad=id in {'unknown-top-field','version','unknown-nested-field','missing-nullable-field','unknown-request-field','time-canonical','time-overflow','time-nanos'}
                        expected='REJECTED_STRUCTURE' if structural_bad else 'STRUCTURALLY_VALID'
                        result=execute([sys.executable,base/'codec.py',p],1 if structural_bad else 0);net=execute([dotnet,dll,p],1 if structural_bad else 0)
                        for reader in [result,net]:equal(reader['structural_status'],expected);equal(reader['scientific_status'],'NOT_EVALUATED')
                    return {'rust_error':rust['error'],'portable_boundary_classification':'structure versus canonical semantics','structural_bad':structural_bad if portable else None,'no_scientific_publication':not rust.get('publication_performed',False)}
            check('reject-'+id,negative,code)
        def large():
            with tempfile.TemporaryDirectory(dir=root/'.local/science') as temp:
                p=Path(temp)/'large.json';p.write_bytes(b' '*1048577);equal(execute([binary,'validate',p],1)['error']['code'],'E_BUDGET');return '1 MiB + 1 rejected before JSON parse'
        check('document-byte-bound',large)
        def overflow_collection():
            x=copy.deepcopy(solar);x['payload']['data']['entities']=[x['payload']['data']['entities'][0]]*257
            with tempfile.TemporaryDirectory(dir=root/'.local/science') as temp:
                p=Path(temp)/'large-array.json';p.write_text(json.dumps(x));equal(execute([binary,'validate',p],1)['error']['code'],'E_SCHEMA');return '257th collection element rejects bounded Rust reader'
        check('collection-bound',overflow_collection)
    elif mode=='foundation-reference':
        gen=module(base/'reference_generate.py','r0_independent_reference')
        for name,value in gen.generate():
            def reproduction(name=name,value=value):reference_equal(read_json(data/name),value);return {'file':name,'bytes':(data/name).stat().st_size,'semantic_reproduction':True,'float_abs_tol':1e-12,'float_rel_tol':1e-12,'integers_ids_exact':True}
            check('reference-reproduction-'+name,reproduction)
        schema=module(base/'schema_generate.py','r0_wire_schema')
        for version in (1,2):check('wire-schema-reproduction-v'+str(version),lambda version=version:equal(read_json(base/f'schemas/foundation-v{version}.schema.json'),schema.generate(version)) is not None)
        effects=module(base/'effects_generate.py','r0r_effect_reference')
        check('v2-effect-fixture-reproduction',lambda:equal(read_json(data/'extensions/s09-effect-context-v2.json'),effects.generate()) is not None)
        final=module(base/'missing_entity_generate.py','r0final_missing_entity')
        check('final-missing-entity-fixture-reproduction',lambda:equal(read_json(data/'extensions/s10-missing-entity-v2.json'),final.generate()) is not None)
        def history_preserved():
            history=read_json(base/'history/r0r-before-final.json');current=read_json(base/'corpus/manifest.json')
            equal(current['cases'][:len(history['original_cases'])],history['original_cases'])
            for name,digest in history['file_hashes'].items():equal(hashlib.sha256((base/name).read_bytes()).hexdigest(),digest)
            return 'original 80 inputs/expectations, S01-S08/catalog and all 41 S09 cases are unchanged'
        check('historical-fixtures-and-corpus-preserved',history_preserved)
        corpus=module(base/'corpus_generate.py','r0r_shared_corpus');files,corpus_manifest=corpus.generate()
        def corpus_reproduces():
            equal(read_json(base/'corpus/manifest.json'),corpus_manifest);equal(all((base/'corpus'/n).read_bytes()==raw for n,raw in files.items()),True);return 'manifest and every raw corpus input reproduced exactly'
        check('shared-corpus-regeneration',corpus_reproduces)
        actual=execute([binary,'report',data]);
        for fixture in actual['fixtures']:
            for row in fixture['checks']:
                check(fixture['fixture_id']+'/'+row['id'],lambda row=row:equal(row['status'],'PASS'),row['expected'])
        check('deliberate-mismatch-observed',lambda:equal(next(c for f in actual['fixtures'] for c in f['checks'] if c['id']=='deliberate-mismatch')['comparison_match'],False))
    elif mode=='visual-fixture':
        # Node is intentionally the existing Windows installation, not an implicit Linux install.
        bridge=read_json(root/'.local/science/windows-bridge.json');windows_root=str(Path(bridge['bridge']).parent) if os.name=='nt' else bridge['bridge'].rsplit('\\',3)[0]
        # Get the repository root robustly using Windows Python path semantics.
        from pathlib import PureWindowsPath
        windows_root=str(PureWindowsPath(bridge['bridge']).parents[3]);windows_script=str(PureWindowsPath(windows_root)/'prototypes/science-platform/visual-foundation/test-adapter.mjs');windows_data=str(PureWindowsPath(windows_root)/'prototypes/science-platform/foundation/fixtures')
        node='/mnt/c/Program Files/nodejs/node.exe'
        import uuid
        relative_report='.local/science/node-canonical-'+uuid.uuid4().hex+'.json';windows_report=str(PureWindowsPath(windows_root)/PureWindowsPath(relative_report));drive=PureWindowsPath(windows_root).drive[0].lower();mounted_root=Path('/mnt/'+drive+PureWindowsPath(windows_root).as_posix()[2:]);report_copy=mounted_root/relative_report
        raw=(root/'.local/science/r0/report.json').read_bytes();meta=read_json(root/'.local/science/r0/meta.json')
        if hashlib.sha256(raw).hexdigest()!=meta['report_sha256']:raise ProbeError('Node mapping report is stale')
        report_copy.write_bytes(raw)
        try:p=subprocess.run([node,windows_script,windows_data,windows_report],capture_output=True,text=True,timeout=30)
        finally:report_copy.unlink(missing_ok=True)
        if p.returncode:raise ProbeError(p.stdout+p.stderr)
        rows=[json.loads(line) for line in p.stdout.splitlines() if line.startswith('{')]
        for row in rows[:-1]:check('windows-node/'+row['id'],lambda row=row:equal(row['status'],'PASS'))
        check('node-nonempty',lambda:equal(rows[-1]['passed'],15))
        # Validate source-policy coverage without changing the actual approved checkout.
        from runtime import fingerprint
        m=read_json(root/'prototypes/science-platform/manifest.json');source=source_identity(root,m)
        for suffix in ['foundation/fixtures/s01-solar.json','visual-foundation/app.mjs','foundation/src/wire.rs','foundation/schemas/foundation-v2.schema.json','foundation/corpus/manifest.json','foundation/fixtures/extensions/s09-effect-context-v2.json','foundation/fixtures/extensions/s10-missing-entity-v2.json']:
            n='prototypes/science-platform/'+suffix
            def mutation(n=n):
                hashes=dict(source['files']);old=hashes[n];hashes[n]=hashlib.sha256((root/n).read_bytes()+b'\n').hexdigest();new=fingerprint({'commit':source['commit'],'files':hashes});
                if old==hashes[n] or new==source['id']:raise AssertionError('mutation invisible')
                return {'file':n,'before_source':source['id'],'mutated_source':new,'scope':'raw-byte mutation calculation; production snapshot not modified'}
            check('identity-mutation-'+suffix,mutation)
        # Exercise the real owned lifecycle, all served assets and rejected paths.
        from controller import Controller
        import urllib.request,urllib.error,uuid
        c=Controller(root,workspace='r0-visual-test-'+uuid.uuid4().hex[:8]);instance='inspector'
        try:
            result=c.visual(instance);port=result['components'][0]['port']
            def httpcheck():
                for route in ['/','/app.mjs','/adapter.mjs','/style.css','/report.json','/hardening-report.json','/meta.json','/data/extensions/s09-effect-context-v2.json','/data/extensions/s10-missing-entity-v2.json']+['/data/'+n for n in ['catalog.json']+read_json(data/'catalog.json')['files']]:
                    with urllib.request.urlopen(f'http://127.0.0.1:{port}'+route,timeout=3) as r:need=r.status==200 and bool(r.read());equal(need,True)
                try:urllib.request.urlopen(f'http://127.0.0.1:{port}/../Cargo.toml',timeout=3)
                except urllib.error.HTTPError as e:equal(e.code,404)
                else:raise AssertionError('path exposed')
                return 'all declared assets HTTP 200; traversal 404; loopback-owned inspector'
            check('managed-readonly-http-assets',httpcheck)
            def iconcheck():
                with urllib.request.urlopen(f'http://127.0.0.1:{port}/favicon.ico',timeout=3) as r:equal((r.status,r.read()),(204,b''))
                return 'optional icon explicitly absent; required and unknown asset handling unchanged'
            check('optional-icon-no-content',iconcheck)
            check('idempotent-inspector-start',lambda:equal(c.visual(instance)['reused'],True))
        finally:c.stop(instance)
        check('managed-stop-no-survivors',lambda:equal(c.status(instance)['status'],'STOPPED'))
        from test_r0_snapshot import verify_immutable_view
        check('actual-isolated-fixture-mutation-immutable-serving-stale-restart',lambda:verify_immutable_view(root))
    else:raise ProbeError('Unknown R0 suite')
    result={'suite':mode,'status':'PASS' if checks and all(x['status']=='PASS' for x in checks) else 'FAIL','passed':sum(x['status']=='PASS' for x in checks),'failed':sum(x['status']=='FAIL' for x in checks),'elapsed_s':time.monotonic()-started,'checks':checks,'source_id':source_identity(root,read_json(root/'prototypes/science-platform/manifest.json'))['id']};write_json(out,result);return result
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['prepare','contract','foundation-reference','visual-fixture']);p.add_argument('--root',type=Path,required=True);p.add_argument('--output',type=Path);a=p.parse_args()
    result=prepare(a.root) if a.mode=='prepare' else run(a.root,a.mode,a.output);print(json.dumps({k:v for k,v in result.items() if k!='checks'}));sys.exit(0 if result['status']=='PASS' else 1)
