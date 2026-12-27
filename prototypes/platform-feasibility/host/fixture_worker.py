"""Finite controlled failure fixtures, enabled only by the test host's local configuration."""
import json,os,subprocess,sys,time
from pathlib import Path
mode=sys.argv[1]
if mode=='child':
    # Ordinary descendants remain in the owned session, deliberately no setsid escape.
    p=subprocess.Popen([sys.executable,__file__,'grandchild'])
    time.sleep(8);p.wait(timeout=2);raise SystemExit(0)
if mode=='grandchild':time.sleep(8);raise SystemExit(0)
if mode=='tree':
    p=subprocess.Popen([sys.executable,__file__,'child'])
    ledger=os.environ.get('GENESIS_PID_LEDGER')
    if ledger:
        with open(ledger,'a') as f:f.write(json.dumps({'leader':os.getpid(),'group':os.getsid(0),'child':p.pid})+'\n')
    time.sleep(8);p.wait(timeout=2);raise SystemExit(0)
if mode in ('sleep','slowstdin'):time.sleep(8)
q=json.loads(sys.stdin.buffer.read(4097))
if mode=='stdout':sys.stdout.buffer.write(b'x'*32768);sys.stdout.flush();time.sleep(.1);raise SystemExit(0)
if mode=='stderr':sys.stderr.buffer.write(b'x'*32768);sys.stderr.flush();time.sleep(.1);raise SystemExit(0)
if mode=='crash':raise SystemExit(7)
if mode=='malformed':print('{broken');raise SystemExit(0)
if mode=='near-exit':time.sleep(.06)
state={'steps':q['steps'],'seed':q['seed'],'period_s':1.,'position_m':[1.,0.],'velocity_m_s':[0.,1.],'position_error_relative':0.,'period_error_relative':0.,'max_energy_drift_relative':0.,'max_angular_momentum_drift_relative':0.}
if mode=='nonfinite':state['period_s']=float('nan')
print(json.dumps({'state':state,'runtime_ms':0.}))
