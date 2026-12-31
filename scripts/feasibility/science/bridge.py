"""Thin Windows -> WSL source transport; lifecycle logic stays in controller.py."""
import hashlib,io,json,os,re,subprocess,sys,tarfile,uuid
from runtime import ProbeError
from snapshot import inventory
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
def linuxpath(path):
    value=str(path.resolve()).replace('\\','/');return '/mnt/'+value[0].lower()+value[2:]
def prepare():
    local=ROOT/'.local/science';local.mkdir(parents=True,exist_ok=True);head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip();branch=subprocess.check_output(['git','branch','--show-current'],cwd=ROOT,text=True).strip()
    manifest=json.loads((ROOT/'prototypes/science-platform/manifest.json').read_text());files=inventory(ROOT,manifest);contents={n:(ROOT/n).read_bytes() for n in files}
    if any(hashlib.sha256(data).hexdigest()!=files[n] for n,data in contents.items()):raise ProbeError('Source changed during snapshot capture')
    metadata={'commit':head,'branch':branch,'windows_bridge':{'python':sys.executable,'bridge':str(Path(__file__).resolve())},'source_roots':manifest['source_roots'],'source_extensions':manifest['source_extensions'],'source_filenames':manifest.get('source_filenames',[]),'workspace':'exodus-'+hashlib.sha256(str(ROOT).lower().encode()).hexdigest()[:12],'files':files}
    archive=local/('snapshot-'+uuid.uuid4().hex[:10]+'.tar');meta=archive.with_suffix('.json');meta.write_text(json.dumps(metadata))
    with tarfile.open(archive,'w') as tar:
        for name,data in contents.items():
            item=tarfile.TarInfo(name);item.size=len(data);tar.addfile(item,io.BytesIO(data))
    if inventory(ROOT,manifest)!=files:raise ProbeError('Source changed during transfer; archive not applied')
    bundle=local/('baseline-'+head[:12]+'-'+hashlib.sha256(branch.encode()).hexdigest()[:8]+'.bundle')
    if not bundle.exists():subprocess.run(['git','bundle','create',str(bundle),branch],cwd=ROOT,check=True)
    result=subprocess.run(['wsl','-d','ExodusFeasibility','-u','genesis','--','python3',linuxpath(Path(__file__).with_name('sync_native.py')),'--archive',linuxpath(archive),'--metadata',linuxpath(meta),'--bundle',linuxpath(bundle)],capture_output=True,text=True)
    if result.returncode:sys.stderr.write(result.stderr+result.stdout);raise RuntimeError('Reviewed source preparation blocked; no checkout reset')
    if inventory(ROOT,manifest)!=files:raise ProbeError('Windows source changed during native apply; snapshot not current, no launch authorized')
    data=json.loads(result.stdout);(local/'bridge.json').write_text(json.dumps(data,indent=2));return data

def main():
    if os.name!='nt':raise SystemExit('Use python3 controller.py within Linux')
    if len(sys.argv)<2:raise SystemExit('Choose doctor/start/status/stop/test/visual/run/logs')
    action=sys.argv[1];pointer=ROOT/'.local/science/bridge.json'
    if '--profile=kubernetes' in sys.argv[2:] or ('--profile' in sys.argv[2:] and sys.argv.index('--profile')+1<len(sys.argv) and sys.argv[sys.argv.index('--profile')+1]=='kubernetes'):
        from kubernetes_backend import main as kubernetes_main
        return kubernetes_main(sys.argv[1:])
    if ('--profile' in sys.argv[2:] and sys.argv.index('--profile')+1<len(sys.argv) and sys.argv[sys.argv.index('--profile')+1]=='container') or '--profile=container' in sys.argv[2:]:
        from docker_backend import main as container_main
        return container_main(sys.argv[1:])
    if action in ['start','run','test','visual'] or '--sync' in sys.argv[2:]:data=prepare()
    elif pointer.exists():data=json.loads(pointer.read_text())
    else:
        print(json.dumps({'status':'BLOCKED','reason':'Native science checkout not prepared. Run science-doctor.bat --sync once; no tool installation is performed.'}));return 2
    args=[x for x in sys.argv[2:] if x!='--sync'];command=['wsl','-d','ExodusFeasibility','-u','genesis','--','python3',data['checkout']+'/scripts/feasibility/science/controller.py',action,'--workspace',data['workspace'],*args]
    # The process returns after background startup; user terminal is not held by a server.
    if action=='doctor':
        result=subprocess.run(command,cwd=ROOT,capture_output=True,text=True)
        try:
            data_out=json.loads(result.stdout)
            current=__import__('runtime').source_identity(ROOT,json.loads((ROOT/'prototypes/science-platform/manifest.json').read_text()))
            applied=data_out.get('source',{}).get('id');data_out['windows_source_id']=current['id'];data_out['native_source_id']=applied
            if current['id']!=applied:data_out.update(status='BLOCKED',source_warning='Windows snapshot differs from pointer/native checkout; explicit doctor --sync or start/test required');result.returncode=2
            node=subprocess.run(['node','--version'],capture_output=True,text=True,timeout=3)
            data_out['windows_node']={'exit':node.returncode,'version':node.stdout.strip(),'scope':'existing Windows visual tool; no Linux Node installed'}
            print(json.dumps(data_out,indent=2))
        except (ValueError,OSError,subprocess.TimeoutExpired):sys.stdout.write(result.stdout);sys.stderr.write(result.stderr)
        return result.returncode
    if action=='status':
        result=subprocess.run(command,cwd=ROOT,capture_output=True,text=True);value=json.loads(result.stdout)
        current=__import__('runtime').source_identity(ROOT,json.loads((ROOT/'prototypes/science-platform/manifest.json').read_text()))['id'];value['windows_source_id']=current
        for component in value.get('components',[]):
            if component.get('source_id')!=current:component['status']='OUTDATED_SOURCE';value['status']='ATTENTION'
        print(json.dumps(value,indent=2));return 2 if value['status']=='ATTENTION' else result.returncode
    if action=='test':
        expected_source=__import__('runtime').source_identity(ROOT,json.loads((ROOT/'prototypes/science-platform/manifest.json').read_text()))['id']
        tested=subprocess.run(command,cwd=ROOT,capture_output=True,text=True)
        sys.stdout.write(tested.stdout);sys.stderr.write(tested.stderr);code=tested.returncode
        ids=re.findall(r'"run_id"\s*:\s*"(prep-[0-9]{8}T[0-9]{6}Z-[a-z0-9]+)"',tested.stdout)
        if not ids:
            if code==0:print(json.dumps({'status':'BLOCKED','reason':'Successful child supplied no current-run evidence identity','original_evidence':data['checkout']+'/.local/science/evidence'}));return 2
            return code # Unavailable/invalid selection: never export an earlier run.
        exported=subprocess.run(['wsl','-d','ExodusFeasibility','-u','genesis','--','python3',data['checkout']+'/scripts/feasibility/science/export_results.py','--windows-root',linuxpath(ROOT),'--checkout',data['checkout'],'--run-id',ids[-1],'--expected-source',expected_source],check=False)
        current=__import__('runtime').source_identity(ROOT,json.loads((ROOT/'prototypes/science-platform/manifest.json').read_text()))['id']
        if exported.returncode or current!=expected_source:
            print(json.dumps({'status':'BLOCKED','tests_exit':code,'evidence_export_exit':exported.returncode,'source_changed':current!=expected_source,'original_evidence':data['checkout']+'/.local/science/evidence','reason':'Required current-run evidence/source validation failed; test success does not imply qualification'}));return 2
    elif action=='visual':
        result=subprocess.run(command,cwd=ROOT,capture_output=True,text=True);code=result.returncode
        if code:sys.stdout.write(result.stdout);sys.stderr.write(result.stderr);return code
        value=json.loads(result.stdout)
        try:
            from visual_readiness import wait_identity
            value['windows_loopback']=wait_identity(value['identity_url'],value['identity'])
            current=__import__('runtime').source_identity(ROOT,json.loads((ROOT/'prototypes/science-platform/manifest.json').read_text()))['id']
            if current!=value['identity']['source']:raise ProbeError('Source changed while waiting for visual readiness')
        except (ProbeError,OSError,ValueError) as error:
            cleanup=None
            if not value.get('reused'):
                stopped=subprocess.run(['wsl','-d','ExodusFeasibility','-u','genesis','--','python3',data['checkout']+'/scripts/feasibility/science/controller.py','stop','--workspace',data['workspace'],'--instance',value['instance'],'--expected-run',value['identity']['instance']],capture_output=True,text=True,timeout=20);cleanup={'exit':stopped.returncode,'output':stopped.stdout[-2000:]}
            print(json.dumps({'status':'BLOCKED','reason':str(error),'instance':value['instance'],'cleanup':cleanup,'preexisting_reused_instance_preserved':bool(value.get('reused'))}));return 2
        print(json.dumps(value,indent=2))
    else:code=subprocess.call(command,cwd=ROOT)

    return code
if __name__=='__main__':
    try:raise SystemExit(main())
    except (OSError,subprocess.SubprocessError,RuntimeError) as e:print(json.dumps({'status':'BLOCKED','reason':str(e)}));raise SystemExit(2)
