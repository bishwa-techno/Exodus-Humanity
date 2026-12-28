"""Stage only prepared Linux host/worker artifacts, never SDKs, venvs, keys or source."""
import argparse,json,hashlib
from pathlib import Path
from controller import Controller
p=argparse.ArgumentParser();p.add_argument('--destination',type=Path,required=True);a=p.parse_args();c=Controller();c.builds(['science-release','host-release']);dest=a.destination;dest.mkdir(parents=True,exist_ok=True);records=[]
files=[(Path(c.values['worker']),'worker')]+[(p,'host/'+p.name) for p in Path(c.values['host_dll']).parent.iterdir() if p.suffix in ['.dll','.json']]
for source,name in files:
 target=dest/name;target.parent.mkdir(parents=True,exist_ok=True);data=source.read_bytes();target.write_bytes(data);records.append({'file':name,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
(dest/'artifacts.json').write_text(json.dumps({'source':c.source,'artifacts':records},indent=2));print(json.dumps({'status':'PASS','source_id':c.source['id'],'files':len(files),'bytes':sum(r['bytes'] for r in records)}))
