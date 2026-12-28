"""Reviewable snapshot sync to new per-commit Linux clone; preserve old dirty clones."""
import argparse,hashlib,json,os,subprocess,tarfile
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--archive',type=Path,required=True);p.add_argument('--metadata',type=Path,required=True);p.add_argument('--bundle',type=Path,required=True);a=p.parse_args();meta=json.loads(a.metadata.read_text());root=Path.home()/'projects'/('Exodus-Humanity-science-'+meta['commit'][:12])
if not (root/'.git').exists():
    if root.exists():raise SystemExit('Destination already exists without Git; refusing overwrite')
    subprocess.run(['git','clone','--no-hardlinks','--single-branch','--branch',meta['branch'],str(a.bundle),str(root)],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=root,text=True).strip()==meta['commit'],'Source commit mismatch'
for prefix in meta['source_roots']:
 assert not Path(prefix).is_absolute() and '..' not in Path(prefix).parts and prefix.startswith(('prototypes/','scripts/feasibility/')),'Invalid declared source root'
state=root/'.local/science/applied-source.json';prior=json.loads(state.read_text()) if state.exists() else {'files':{}}
with tarfile.open(a.archive) as tar:
    files=tar.getmembers();assert set(m.name for m in files)==set(meta['files'])
    for m in files:
        assert m.isfile() and not Path(m.name).is_absolute() and '..' not in Path(m.name).parts
        assert any(m.name==prefix or m.name.startswith(prefix) for prefix in meta['source_roots']),'Undeclared source path'
        target=root/m.name;assert not target.is_symlink();incoming=tar.extractfile(m).read();assert hashlib.sha256(incoming).hexdigest()==meta['files'][m.name]
        if target.exists():
            current=hashlib.sha256(target.read_bytes()).hexdigest();expected=prior['files'].get(m.name)
            if expected is None:
                old=subprocess.run(['git','show',meta['commit']+':'+m.name],cwd=root,capture_output=True);expected=hashlib.sha256(old.stdout).hexdigest() if old.returncode==0 else None
            assert current in [expected,meta['files'][m.name]],'Unrelated native edit: '+m.name
    for m in files:
        target=root/m.name;target.parent.mkdir(parents=True,exist_ok=True);data=tar.extractfile(m).read()
        if not target.exists() or target.read_bytes()!=data:target.write_bytes(data)
state.parent.mkdir(parents=True,exist_ok=True);state.write_text(json.dumps(meta,indent=2));(state.parent/'windows-bridge.json').write_text(json.dumps(meta.get('windows_bridge',{}),indent=2))
# Reuse the previously approved working science venv without reinstalling packages.
venv=root/'prototypes/platform-feasibility/science/.venv';existing=Path.home()/'projects/Exodus-Humanity/prototypes/platform-feasibility/science/.venv'
if not venv.exists():
    assert (existing/'bin/python').exists(),'Pinned science venv missing; use reviewed setup before running'
    venv.symlink_to(existing,target_is_directory=True)
print(json.dumps({'checkout':str(root),'workspace':meta['workspace'],'commit':meta['commit']}))
