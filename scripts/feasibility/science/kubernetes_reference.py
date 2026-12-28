"""Transport-only adapter to the unchanged legacy SciPy reference."""
import importlib.util,json,subprocess,sys
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[3]
spec=importlib.util.spec_from_file_location('legacy_reference',ROOT/'prototypes/platform-feasibility/science/reference.py');reference=importlib.util.module_from_spec(spec);spec.loader.exec_module(reference)
original=subprocess.run
configuration=json.loads(Path(sys.argv[1]).read_text())
def transport(command,**kwargs):
    if command==['kubernetes-worker']:command=[configuration['kubectl'],'--kubeconfig',configuration['kubeconfig'],'--context',configuration['context'],'-n',configuration['namespace'],'exec','-i','deployment/legacy-orbit-host','--','/opt/genesis/worker']
    return original(command,**kwargs)
with patch.object(reference.subprocess,'run',transport):result=reference.compare(Path('kubernetes-worker'))
Path(sys.argv[2]).write_text(json.dumps(result,indent=2));print(json.dumps({'status':result['status'],'scope':'Only transport replaced; scientific reference unchanged'}));raise SystemExit(0 if result['status']=='PASS' else 1)
