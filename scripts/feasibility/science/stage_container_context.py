"""Stage only prepared Linux host/worker artifacts, never SDKs, venvs, keys or source."""
import argparse,json,hashlib
from pathlib import Path
from controller import Controller
from snapshot import source_lock,verify
p=argparse.ArgumentParser();p.add_argument('--destination',type=Path,required=True);a=p.parse_args();c=Controller();
with source_lock(c.root):
 c.builds(['science-release','host-release','foundation-release','foundation-codec','foundation-recorded']);dest=a.destination;dest.mkdir(parents=True,exist_ok=True);records=[]
 files=[(Path(c.values['worker']),'worker')]+[(Path(c.expand(value)),'host/'+Path(c.expand(value)).name) for value in c.manifest['builds']['host-release']['outputs']]
 files += [(c.root/'.local/target-science/release/genesis-foundation','foundation')]
 files += [(Path(c.expand(value)),'foundation-codec/'+Path(c.expand(value)).name) for value in c.manifest['builds']['foundation-codec']['outputs']]
 fixture_root=c.root/'prototypes/science-platform/foundation/fixtures'
 files += [(p,'fixtures/'+p.relative_to(fixture_root).as_posix()) for p in sorted(fixture_root.rglob('*.json'))]
 files += [(p,'corpus/'+p.name) for p in sorted((c.root/'prototypes/science-platform/foundation/corpus').glob('*.json'))]
 files += [(p,'schemas/'+p.name) for p in sorted((c.root/'prototypes/science-platform/foundation/schemas').glob('*.json'))]
 allowed={name for _,name in files}|{'artifacts.json','Dockerfile','.dockerignore','image-id.txt'}
 for item in dest.rglob('*'):
  if item.is_symlink() or item.is_file() and item.relative_to(dest).as_posix() not in allowed:raise RuntimeError('Unexpected artifact context content; refusing overwrite')
 for source,name in files:
  target=dest/name;target.parent.mkdir(parents=True,exist_ok=True);data=source.read_bytes();target.write_bytes(data);records.append({'file':name,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
 (dest/'artifacts.json').write_text(json.dumps({'source':c.source,'artifacts':records},indent=2));print(json.dumps({'status':'PASS','source_id':c.source['id'],'files':len(files),'bytes':sum(r['bytes'] for r in records)}))
