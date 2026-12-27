"""Apply only hash-reviewed experiment source files, refusing unrelated Linux edits."""
import argparse,hashlib,json,os,subprocess,sys,tarfile
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--archive',type=Path,required=True);p.add_argument('--metadata',type=Path,required=True);p.add_argument('--suite',required=True);p.add_argument('--sync-only',action='store_true');a=p.parse_args()
root=Path.home()/'projects/Exodus-Humanity';meta=json.loads(a.metadata.read_text());assert (root/'.git').is_dir(),'First clone the reviewed Git bundle as documented'
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=root,text=True).strip()==meta['commit'],'Different source commits; review/reconcile before sync'
state=root/'.local/01b/last-source.json';prior=json.loads(state.read_text()) if state.exists() else {'files':{}}
with tarfile.open(a.archive) as tar:
    members=tar.getmembers();assert set(m.name for m in members)==set(meta['files'])
    for m in members:
        name=m.name;assert m.isfile() and not Path(name).is_absolute() and '..' not in Path(name).parts
        assert name.startswith(('prototypes/platform-feasibility/host/','prototypes/platform-feasibility/science/')) or name=='scripts/feasibility/linux_server.py'
        target=root/name;assert not target.is_symlink();data=tar.extractfile(m).read();assert hashlib.sha256(data).hexdigest()==meta['files'][name]
        if target.exists():
            actual=hashlib.sha256(target.read_bytes()).hexdigest()
            baseline=prior['files'].get(name)
            if baseline is None:
                old=subprocess.run(['git','show',meta['commit']+':'+name],cwd=root,capture_output=True)
                baseline=hashlib.sha256(old.stdout).hexdigest() if old.returncode==0 else None
            assert actual in (baseline,meta['files'][name]),'Unrelated Linux edits: '+name
    for m in members:
        target=root/m.name;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(tar.extractfile(m).read())
state.parent.mkdir(parents=True,exist_ok=True);state.write_text(json.dumps(meta,indent=2))
print('Applied explicit source snapshot; Linux build outputs remain on native filesystem.',flush=True)
if not a.sync_only:
    env=os.environ.copy();env['PATH']=str(Path.home()/'.cargo/bin')+':'+str(Path.home()/'.local/dotnet')+':'+env.get('PATH','');env['DOTNET_ROOT']=str(Path.home()/'.local/dotnet')
    raise SystemExit(subprocess.call([sys.executable,str(root/'scripts/feasibility/linux_server.py'),'--suite',a.suite],cwd=root,env=env))
