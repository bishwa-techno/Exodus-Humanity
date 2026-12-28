"""Explicit local source rollback command; never overwrites a conflicting edit."""
import argparse,json
from pathlib import Path
from snapshot import recover_snapshot
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);a=p.parse_args()
print(json.dumps(recover_snapshot(a.root),indent=2))
