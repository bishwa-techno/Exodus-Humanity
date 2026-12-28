"""Reviewed complete source transport; never reset an existing checkout."""
import argparse,json,subprocess
from pathlib import Path
from snapshot import apply_snapshot
from runtime import ProbeError,write_json,instance_lock

def main():
 p=argparse.ArgumentParser();p.add_argument('--archive',type=Path,required=True);p.add_argument('--metadata',type=Path,required=True);p.add_argument('--bundle',type=Path,required=True);a=p.parse_args();meta=json.loads(a.metadata.read_text());root=Path.home()/'projects'/('Exodus-Humanity-science-'+meta['commit'][:12])
 # Serialize clone creation too, without modifying previous per-commit checkouts.
 with instance_lock(Path.home()/'.local/state/genesis-science-sync'/meta['workspace']):
  if not (root/'.git').exists():
   if root.exists():raise ProbeError('Destination exists without Git; refusing overwrite')
   subprocess.run(['git','clone','--no-hardlinks','--single-branch','--branch',meta['branch'],str(a.bundle),str(root)],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
  if subprocess.check_output(['git','rev-parse','HEAD'],cwd=root,text=True).strip()!=meta['commit']:raise ProbeError('Source commit mismatch')
  result=apply_snapshot(root,meta,a.archive)
  venv=root/'prototypes/platform-feasibility/science/.venv';existing=Path.home()/'projects/Exodus-Humanity/prototypes/platform-feasibility/science/.venv'
  if not venv.exists():
   if not (existing/'bin/python').exists():raise ProbeError('Approved scientific venv absent; setup required')
   venv.symlink_to(existing,target_is_directory=True)
 print(json.dumps({'checkout':str(root),'workspace':meta['workspace'],'commit':meta['commit'],'sync':result}))
if __name__=='__main__':main()
