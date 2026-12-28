"""Transport-only adapter: run unchanged independent reference against container worker."""
import importlib.util,json,subprocess,sys
from pathlib import Path
from unittest.mock import patch
from docker_backend import ROOT,CONTEXT
spec=importlib.util.spec_from_file_location('legacy_reference',ROOT/'prototypes/platform-feasibility/science/reference.py')
reference=importlib.util.module_from_spec(spec);spec.loader.exec_module(reference)
original=subprocess.run
def transport(command,**kwargs):
    if command==['container-worker']:
        command=['docker','--context',CONTEXT,'exec','-i',sys.argv[1],'/opt/genesis/worker']
    return original(command,**kwargs)
with patch.object(reference.subprocess,'run',transport):result=reference.compare(Path('container-worker'))
Path(sys.argv[2]).write_text(json.dumps(result,indent=2));print(json.dumps({'status':result['status'],'adapter':'transport only; original reference thresholds unchanged'}))
raise SystemExit(0 if result['status']=='PASS' else 1)
