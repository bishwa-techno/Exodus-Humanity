"""Actual subprocess corpus qualification; transport validity is not science."""
import hashlib,json,math,subprocess,sys,time
from pathlib import Path
from runtime import ProbeError,read_json,write_json,source_identity

def transport_equal(a,b,path='$'):
    if type(a) is dict and type(b) is dict:
        if set(a)!=set(b):raise AssertionError(path+' keys differ')
        for k in a:transport_equal(a[k],b[k],path+'.'+k)
    elif type(a) is list and type(b) is list:
        if len(a)!=len(b):raise AssertionError(path+' length differs')
        for i,(x,y) in enumerate(zip(a,b)):transport_equal(x,y,path+f'[{i}]')
    elif type(a) is float or type(b) is float:
        if type(a) not in (int,float) or type(b) not in (int,float) or not math.isfinite(a) or not math.isfinite(b) or abs(a-b)>4*max(math.ulp(float(a)),math.ulp(float(b))):raise AssertionError(path+' f64 transport differs')
    elif type(a) is not type(b) or a!=b:raise AssertionError(path+' exact value differs')

def run(root,out,execute=None,languages=('rust','python','dotnet')):
    root=Path(root);base=root/'prototypes/science-platform/foundation';manifest=read_json(base/'corpus/manifest.json');rows=[];begin=time.monotonic()
    def native(language,operation,path):
        args={'rust':[root/'.local/target-science/release/genesis-foundation',operation,path],'python':[sys.executable,base/'codec.py',path],'dotnet':[Path.home()/'.local/dotnet/dotnet',root/'.local/science/r0-codec/FoundationCodec.dll',path]}[language]
        started=time.monotonic();p=subprocess.run(list(map(str,args)),capture_output=True,text=True,timeout=30)
        try:value=json.loads(p.stdout)
        except ValueError:raise ProbeError(language+' returned no JSON: '+p.stdout[-1000:]+p.stderr[-1000:])
        return p.returncode,value,time.monotonic()-started
    execute=execute or native
    def check(id,ok,actual,expected):rows.append(dict(id=id,status='PASS' if ok else 'FAIL',observed=actual,expected=expected))
    for case in manifest['cases']:
        path=base/'corpus'/case['file'];decoded={}
        for language in languages:
            try:
                code,value,elapsed=execute(language,'decode',path);decoded[language]=value
                expected=case['structural_expected'];actual=value.get('structural_status');expected_exit=0 if expected=='STRUCTURALLY_VALID' else 1
                ok=actual==expected and code==expected_exit and value.get('scientific_status')=='NOT_EVALUATED' and not value.get('snapshot_accepted',False)
                observed=dict(exit=code,structural=actual,scientific=value.get('scientific_status'),elapsed_s=elapsed,input_bytes=path.stat().st_size,input_sha256=hashlib.sha256(path.read_bytes()).hexdigest())
                if not ok:observed['error']=str(value.get('error',''))[:2000]
                check(case['id']+'/'+language+'-structure',ok,observed,dict(exit=expected_exit,structural=expected,scientific='NOT_EVALUATED'))
            except Exception as error:check(case['id']+'/'+language+'-structure',False,str(error),'actual bounded subprocess matches structure expectation')
        if case['structural_expected']=='STRUCTURALLY_VALID':
            for language in languages:
                if language=='rust':continue
                try:
                    transport_equal(decoded['rust']['projection'],decoded[language]['projection'])
                    check(case['id']+'/'+language+'-full-transport',True,'all fields retained; integers/strings/null exact; f64 ≤4 ULP','same complete transport values, not only summaries')
                except Exception as error:check(case['id']+'/'+language+'-full-transport',False,str(error),'same full transport values')
        try:
            code,value,elapsed=execute('rust','validate',path);struct=value.get('structural_status');science=value.get('scientific_status');expected=case['scientific_expected'];expected_exit=1 if case['structural_expected']=='REJECTED_STRUCTURE' or expected=='REJECTED_SEMANTICS' else 0
            error=value.get('error',{}).get('code');ok=code==expected_exit and struct==case['structural_expected'] and science==expected and not value.get('publication_performed',False)
            if case['rust_code']:ok=ok and error==case['rust_code']
            if expected!='SCIENTIFICALLY_VALID':ok=ok and not value.get('snapshot_accepted',False)
            if case.get('nested_code'):
                nested=value.get('checks',[])
                ok=ok and bool(nested) and all((c.get('error') or {}).get('code')==case['nested_code'] and c.get('scientific_status')=='REJECTED_SEMANTICS' for c in nested)
            check(case['id']+'/rust-authority',ok,dict(exit=code,structural=struct,scientific=science,code=error,snapshot_accepted=value.get('snapshot_accepted'),publication_performed=value.get('publication_performed'),elapsed_s=elapsed),dict(exit=expected_exit,structural=case['structural_expected'],scientific=expected,code=case['rust_code'],publication=False))
            if case.get('nested_code'):
                rows[-1]['observed']['underlying_codes']=[(c.get('error') or {}).get('code') for c in nested]
                rows[-1]['observed']['check_scientific_statuses']=[c.get('scientific_status') for c in nested]
                rows[-1]['expected']['each_underlying_code']=case['nested_code']
                rows[-1]['expected']['each_check_scientific_status']='REJECTED_SEMANTICS'
        except Exception as error:check(case['id']+'/rust-authority',False,str(error),'actual Rust semantic result, no publication')
    result=dict(status='PASS' if rows and all(x['status']=='PASS' for x in rows) else 'FAIL',passed=sum(x['status']=='PASS' for x in rows),failed=sum(x['status']=='FAIL' for x in rows),cases=len(manifest['cases']),languages=list(languages),checks=rows,elapsed_s=time.monotonic()-begin,source_id=source_identity(root,read_json(root/'prototypes/science-platform/manifest.json'))['id'],scope='native subprocesses' if languages==('rust','python','dotnet') else 'direct container Rust/.NET; no Python runtime claim',transport_policy=manifest['policy'])
    write_json(Path(out),result);return result
if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();r=run(a.root,a.output);print(json.dumps({k:v for k,v in r.items() if k!='checks'}));sys.exit(0 if r['status']=='PASS' else 1)
