"""Bounded reproducible probe checks. No installs, elevation, or cloud actions.

Use --suite science|web|native|host|all. Logs redact repo/user paths.
Existing stable Rust must be exactly 1.91.1 (avoids implicit rustup installs).
"""
import argparse
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import time

ROOT=Path(__file__).resolve().parents[2]
EVIDENCE=ROOT/'docs/genesis/technical-research/evidence'
SCIENCE=ROOT/'prototypes/platform-feasibility/science'
CORE=ROOT/'prototypes/rendering/core'
WEB=ROOT/'prototypes/rendering/web'
HOST=ROOT/'prototypes/platform-feasibility/host'
WIN=os.name=='nt'
VENV=SCIENCE/('.venv/Scripts/python.exe' if WIN else '.venv/bin/python')
EXE='.exe' if WIN else ''
WORKER=ROOT/f'.local/target-science/release/genesis-science-smoke{EXE}'

def sanitize(text):
    for value,replacement in [(str(ROOT),'<repo>'),(str(ROOT).replace('\\','/'),'<repo>'),(str(Path.home()),'<user>'),(str(Path.home()).replace('\\','/'),'<user>')]:
        text=text.replace(value,replacement)
    return text

def run(suite):
    if suite=='all':
        return max(run(part) for part in ('science','native','web','host'))
    if suite=='all':
        return max(run(part) for part in ('science','native','web','host'))
    EVIDENCE.mkdir(parents=True,exist_ok=True); records=[]
    env=os.environ.copy();env.update({'RUSTUP_TOOLCHAIN':'stable','NODE_OPTIONS':'--use-system-ca','DOTNET_CLI_TELEMETRY_OPTOUT':'1','DOTNET_SKIP_FIRST_TIME_EXPERIENCE':'1'})
    def command(test,args,cwd,timeout=180,extra=None):
        local=env.copy();local.update(extra or {});start=time.perf_counter()
        try:
            p=subprocess.run([str(x) for x in args],cwd=cwd,env=local,text=True,encoding='utf-8',errors='replace',capture_output=True,timeout=timeout)
            code=p.returncode;output=p.stdout+p.stderr;status='PASS' if code==0 else 'FAIL'
        except FileNotFoundError as e: code=None;output=str(e);status='BLOCKED'
        except subprocess.TimeoutExpired: code=None;output=f'Timed out after {timeout}s; subprocess terminated';status='FAIL'
        record={'id':test,'command':sanitize(subprocess.list2cmdline([str(x) for x in args])),
                'cwd':str(cwd.relative_to(ROOT)),'status':status,'exit_code':code,'elapsed_s':time.perf_counter()-start,
                'expected':'exit 0','observed':sanitize(output)}
        records.append(record);print(test,status,flush=True);return status=='PASS'
    if suite in ('science','native','all'):
        p=subprocess.run(['rustc','+stable','--version'],capture_output=True,text=True)
        if not p.stdout.startswith('rustc 1.91.1 '):
            raise SystemExit('BLOCKED: expected existing stable Rust 1.91.1; use explicit approved toolchain install, not automatic update')
    if suite in ('science','all'):
        e={'CARGO_TARGET_DIR':str(ROOT/'.local/target-science')}
        for name,args in [('fmt',['fmt','--check']),('clippy',['clippy','--locked','--all-targets','--','-D','warnings']),('test',['test','--locked']),('release',['build','--release','--locked'])]:
            command('S1-'+name,['cargo','+stable',*args],SCIENCE,extra=e)
        command('S1-pip-check',[VENV,'-m','pip','check'],SCIENCE)
        command('S1-pytest',[VENV,'-m','pytest','-q'],SCIENCE)
        command('S1-reference',[VENV,'reference.py','--worker',WORKER,'--output',EVIDENCE/'s1-results.json'],SCIENCE)
    if suite in ('web','all'):
        npm='npm.cmd' if WIN else 'npm'
        command('R1-locked-install',[npm,'ci','--ignore-scripts'],WEB)
        for name in ['typecheck','test','build','test:browser']:
            command('R1-'+name,[npm,'run',name],WEB)
    if suite in ('native','all'):
        e={'CARGO_TARGET_DIR':str(ROOT/'.local/target-rendering')}
        for name,args in [('fmt',['fmt','--check']),('clippy',['clippy','--locked','--all-targets','--','-D','warnings']),('test',['test','--locked']),('release',['build','--release','--locked'])]:
            command('R2-'+name,['cargo','+stable',*args],CORE,timeout=600,extra=e)
        command('R1-wasm-bindings',['wasm-pack','build','--mode','no-install','--target','web','--release','--no-opt','--out-dir','../web/src/wasm','--','--locked'],CORE,timeout=300,extra={'CARGO_TARGET_DIR':str(ROOT/'.local/target-wasm')})
        command('R2-desktop',['cargo','+stable','run','--release','--locked','--bin','desktop','--','--smoke'],CORE,timeout=60,extra=e)
    if suite in ('host','all'):
        command('S2-build',['dotnet','build','-c','Release','-p:RestoreLockedMode=true','--nologo'],HOST)
        command('S2-boundary',[sys.executable,HOST/'test_host.py','--worker',WORKER,'--output',EVIDENCE/'s2-results.json'],HOST,timeout=45)
    report={'date':'2026-12-02','environment':platform.system()+' '+platform.machine(),'suite':suite,'checks':records}
    (EVIDENCE/f'{suite}-commands.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    return 1 if any(r['status']!='PASS' for r in records) else 0

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--suite',choices=['science','web','native','host','all'],required=True)
    raise SystemExit(run(p.parse_args().suite))
