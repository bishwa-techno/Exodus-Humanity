"""Read-only sanitized environment inventory; no implicit Rust installs."""
import json
import os
import platform
from pathlib import Path
import subprocess
import sys
from run import ROOT,EVIDENCE,sanitize

def capture(args,cwd=ROOT):
    try:
        p=subprocess.run(args,cwd=cwd,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=20)
        return {'command':sanitize(subprocess.list2cmdline(args)),'exit_code':p.returncode,'output':sanitize(p.stdout+p.stderr)}
    except (OSError,subprocess.TimeoutExpired) as e:return {'command':sanitize(str(args)),'exit_code':None,'status':'BLOCKED','output':sanitize(str(e))}

def main():
    commands=[['git','--version'],['rustc','+stable','-Vv'],['cargo','+stable','--version'],['rustup','target','list','--installed','--toolchain','stable'],['rustup','component','list','--installed','--toolchain','stable'],['wasm-pack','--version'],['node','--version'],['npm.cmd' if os.name=='nt' else 'npm','--version'],[sys.executable,'--version'],['dotnet','--list-sdks'],['java','-version'],['adb','version'],['sdkmanager','--list_installed']]
    report={'baseline_date':'2026-12-02','mode':'read-only inventory; local runtime, not a cloud benchmark','os':platform.system(),'architecture':platform.machine(),'tools':[capture(c) for c in commands],
            'initial_git':{'branch':'main','commit':'e2b7b4a6b0ec109f5bf3d594a5dc68c4237a5ac4','origin':'https://github.com/bishwa-techno/Exodus-Humanity.git','untracked':['docs/genesis/architecture/Genesis_Architecture_Baseline.md','docs/genesis/development-plan/handoffs/','docs/genesis/development-plan/prompts/','docs/genesis/technical-research/evidence/','prototypes/platform-feasibility/','scripts/']},
            'original_host_observations_not_refreshed':{'os':'Windows 11 Home Single Language 25H2','build':'10.0.26200','ram_gib':15.8,'free_disk_gib_at_start':31.6,'gpu':'NVIDIA GeForce RTX 3050 Laptop GPU','driver':'32.0.15.9597','hypervisor_present':True,'chrome':'158.0.8127.37','edge':'158.0.4370.45'},'hardware_source':'2026-12-02 approved Get-CimInstance Win32_OperatingSystem / Win32_ComputerSystem / Win32_VideoController; Get-PSDrive D; executable version metadata. Historical baseline only, not automatically refreshed. Identifiers omitted.'}
    EVIDENCE.mkdir(parents=True,exist_ok=True)
    (EVIDENCE/'environment.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8');print('Sanitized inventory written')
if __name__=='__main__':main()
