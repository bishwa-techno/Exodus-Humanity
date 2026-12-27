"""Windows entry point: reviewed source snapshot -> dedicated WSL clone -> headless suite."""
import argparse,hashlib,json,os,subprocess,sys,tarfile,uuid
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def linuxpath(p):
    p=str(p.resolve()).replace('\\','/');return '/mnt/'+p[0].lower()+p[2:]
def main():
    p=argparse.ArgumentParser();p.add_argument('--suite',default='all',choices=['all','environment','build','science','host','jobs','benchmark']);p.add_argument('--distro',default='ExodusFeasibility');p.add_argument('--stop',action='store_true');p.add_argument('--sync-only',action='store_true');a=p.parse_args()
    if os.name!='nt':raise SystemExit('Use linux_server.py within Linux.')
    local=ROOT/'.local/01b';local.mkdir(parents=True,exist_ok=True)
    if a.stop:return subprocess.call(['wsl','-d',a.distro,'-u','genesis','--','python3','/home/genesis/projects/Exodus-Humanity/scripts/feasibility/linux_server.py','--stop'])
    commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    names=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard'],cwd=ROOT,text=True).splitlines()
    allowed=lambda n:n.startswith('prototypes/platform-feasibility/host/') or n.startswith('prototypes/platform-feasibility/science/') or n in ['scripts/feasibility/linux_server.py']
    names=sorted(set(n for n in names if allowed(n)));tag=uuid.uuid4().hex[:10];archive=local/f'source-{tag}.tar'
    manifest={'commit':commit,'files':{n:hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in names}}
    with tarfile.open(archive,'w') as tar:
        for n in names:tar.add(ROOT/n,arcname=n,recursive=False)
    metadata=local/f'source-{tag}.json';metadata.write_text(json.dumps(manifest))
    result=subprocess.call(['wsl','-d',a.distro,'-u','genesis','--','python3',linuxpath(ROOT/'scripts/feasibility/wsl_sync.py'),'--archive',linuxpath(archive),'--metadata',linuxpath(metadata),'--suite',a.suite,*(['--sync-only'] if a.sync_only else [])])
    return result
if __name__=='__main__':raise SystemExit(main())
