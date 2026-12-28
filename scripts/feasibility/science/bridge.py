"""Thin Windows -> WSL source transport; lifecycle logic stays in controller.py."""
import hashlib,json,os,subprocess,sys,tarfile,uuid
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
def linuxpath(path):
    value=str(path.resolve()).replace('\\','/');return '/mnt/'+value[0].lower()+value[2:]
def prepare():
    local=ROOT/'.local/science';local.mkdir(parents=True,exist_ok=True);head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip();branch=subprocess.check_output(['git','branch','--show-current'],cwd=ROOT,text=True).strip()
    manifest=json.loads((ROOT/'prototypes/science-platform/manifest.json').read_text());names=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard'],cwd=ROOT,text=True).splitlines();names=sorted(set(n for n in names if any(n==r or n.startswith(r) for r in manifest['source_roots']) and (Path(n).suffix in manifest['source_extensions'] or Path(n).name in manifest.get('source_filenames',[])) and (ROOT/n).is_file()))
    metadata={'commit':head,'branch':branch,'windows_bridge':{'python':sys.executable,'bridge':str(Path(__file__).resolve())},'source_roots':manifest['source_roots'],'workspace':'exodus-'+hashlib.sha256(str(ROOT).lower().encode()).hexdigest()[:12],'files':{n:hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in names}}
    archive=local/('snapshot-'+uuid.uuid4().hex[:10]+'.tar');meta=archive.with_suffix('.json');meta.write_text(json.dumps(metadata))
    with tarfile.open(archive,'w') as tar:
        for name in names:tar.add(ROOT/name,arcname=name,recursive=False)
    bundle=local/('baseline-'+head[:12]+'.bundle')
    if not bundle.exists():subprocess.run(['git','bundle','create',str(bundle),branch],cwd=ROOT,check=True)
    result=subprocess.run(['wsl','-d','ExodusFeasibility','-u','genesis','--','python3',linuxpath(Path(__file__).with_name('sync_native.py')),'--archive',linuxpath(archive),'--metadata',linuxpath(meta),'--bundle',linuxpath(bundle)],capture_output=True,text=True)
    if result.returncode:sys.stderr.write(result.stderr+result.stdout);raise RuntimeError('Reviewed source preparation blocked; no checkout reset')
    data=json.loads(result.stdout);(local/'bridge.json').write_text(json.dumps(data,indent=2));return data

def main():
    if os.name!='nt':raise SystemExit('Use python3 controller.py within Linux')
    if len(sys.argv)<2:raise SystemExit('Choose doctor/start/status/stop/test/visual/run/logs')
    action=sys.argv[1];pointer=ROOT/'.local/science/bridge.json'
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
            node=subprocess.run(['node','--version'],capture_output=True,text=True,timeout=3)
            data_out['windows_node']={'exit':node.returncode,'version':node.stdout.strip(),'scope':'existing Windows visual tool; no Linux Node installed'}
            print(json.dumps(data_out,indent=2))
        except (ValueError,OSError,subprocess.TimeoutExpired):sys.stdout.write(result.stdout);sys.stderr.write(result.stderr)
        return result.returncode
    code=subprocess.call(command,cwd=ROOT)
    if action=='test':
        subprocess.run(['wsl','-d','ExodusFeasibility','-u','genesis','--','python3',data['checkout']+'/scripts/feasibility/science/export_results.py','--windows-root',linuxpath(ROOT),'--checkout',data['checkout']],check=False)
    return code
if __name__=='__main__':
    try:raise SystemExit(main())
    except (OSError,subprocess.SubprocessError,RuntimeError) as e:print(json.dumps({'status':'BLOCKED','reason':str(e)}));raise SystemExit(2)
