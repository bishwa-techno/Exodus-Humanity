"""Export bounded sanitized evidence only; never copy runtime specs, keys or caches."""
import argparse,hashlib,json
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--windows-root',type=Path,required=True);p.add_argument('--checkout',type=Path,required=True);p.add_argument('--all',action='store_true');p.add_argument('--run-id');p.add_argument('--expected-source');a=p.parse_args();root=a.checkout;local=root/'.local/science';pointer=local/'latest-test.json'
if not a.run_id and not pointer.exists():raise SystemExit('Required evidence pointer absent; no export claimed')
if a.run_id and (Path(a.run_id).name!=a.run_id or not a.run_id.startswith('prep-')):raise SystemExit('Unsafe evidence run ID')
folders=sorted((local/'evidence').glob('prep-*')) if a.all else [local/'evidence'/a.run_id] if a.run_id else [Path(json.loads(pointer.read_text())['path'])]
for folder in folders:
 if not (folder/'summary.json').exists():raise SystemExit('Required summary missing: '+str(folder))
 assert folder.resolve().is_relative_to((local/'evidence').resolve())
 summary=json.loads((folder/'summary.json').read_text())
 if a.expected_source and summary.get('source',{}).get('id')!=a.expected_source:raise SystemExit('Evidence source differs from requested snapshot')
 if summary.get('status')=='PASS' and not sum(summary.get('counts',{}).values()):raise SystemExit('PASS evidence contains zero executed checks')
 for name in [*summary.get('suite_results',{}).values(),*[command['output'] for command in summary.get('commands',[])]]:
  evidence=folder/name
  if not evidence.resolve().is_relative_to(folder.resolve()) or evidence.is_symlink() or not evidence.is_file():raise SystemExit('Required command/suite evidence absent: '+name)

 target=a.windows_root/'docs/genesis/technical-research/evidence/runs'/folder.name;target.mkdir(parents=True,exist_ok=True);records=[];total=0
 for source in sorted(folder.rglob('*')):
  if not source.is_file() or source.is_symlink() or source.suffix not in ['.json','.jsonl','.log','.txt','.csv']:continue
  original=source.read_bytes();total+=len(original)
  if len(original)>1048576 or total>8388608:raise SystemExit('Evidence quota exceeded; review before export')
  text=original.decode('utf-8',errors='replace').replace(str(root),'<repo>').replace(str(Path.home()),'<user>');data=text.encode();dest=target/source.relative_to(folder);dest.parent.mkdir(parents=True,exist_ok=True)
  if dest.exists():assert dest.read_bytes()==data,'Existing evidence differs; refusing overwrite: '+str(dest)
  else:dest.write_bytes(data)
  records.append({'file':str(source.relative_to(folder)),'original_sha256':hashlib.sha256(original).hexdigest(),'sanitized_sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data)})
 record={'sanitization':'native repo and experimental home paths replaced; original logs retained in ignored Linux .local','files':records};dest=target/'export.json';data=(json.dumps(record,indent=2)+'\n').encode()
 if dest.exists():assert dest.read_bytes()==data,'Export manifest differs'
 else:dest.write_bytes(data)
 print('Evidence: docs/genesis/technical-research/evidence/runs/'+folder.name,flush=True)
