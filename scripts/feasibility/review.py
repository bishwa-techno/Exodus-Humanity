"""Read-only final review of visible source, reference copies, links and evidence."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
from run import ROOT,EVIDENCE

def git(*args):
    p=subprocess.run(['git','-C',str(ROOT),'-c','safe.directory='+ROOT.as_posix(),*args],capture_output=True,text=True,check=True)
    return p.stdout

def main():
    visible=set(git('ls-files').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines())
    visible.add('docs/genesis/technical-research/evidence/repository-review.json')
    broken=[]
    for relative in sorted(visible):
        path=ROOT/relative
        if path.suffix.lower()!='.md' or not path.exists():continue
        for target in re.findall(r'\]\(([^)]+)\)',path.read_text(encoding='utf-8-sig')):
            if '://' in target or target.startswith('#'):continue
            destination=(path.parent/target.split('#')[0]).resolve()
            if not destination.exists():broken.append({'file':relative,'target':target})
    copies=[]
    for source,destination in [('01_Exodus_Master_Vision.md','docs/exodus/Master_Vision.md'),('02_Genesis_Mode_A_Baseline.md','docs/genesis/Product_Baseline.md'),('03_Genesis_Architecture_Kickoff.md','docs/genesis/Architecture_Kickoff.md')]:
        a=(ROOT.parent/source).read_bytes();b=(ROOT/destination).read_bytes()
        copies.append({'file':destination,'identical_to_supplied_original':a==b,'sha256':hashlib.sha256(b).hexdigest()})
    checks=[]
    for suite in ['science','native','web','host']:
        report=json.loads((EVIDENCE/f'{suite}-commands.json').read_text())
        checks.extend({'suite':suite,'id':x['id'],'status':x['status'],'exit_code':x['exit_code']} for x in report['checks'])
    out={'date':'2026-12-02','head':git('rev-parse','HEAD').strip(),'branch':git('branch','--show-current').strip(),
         'status_porcelain':git('status','--short').splitlines(),'tracked_diff_stat':git('diff','--stat').splitlines(),
         'visible_source_and_evidence_files':sorted(visible),'reference_copies':copies,'broken_local_markdown_links':broken,
         'final_command_checks':checks,'all_final_commands_pass':all(x['status']=='PASS' and x['exit_code']==0 for x in checks)}
    (EVIDENCE/'repository-review.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(f"{len(checks)} command checks; broken links: {len(broken)}; references identical: {all(x['identical_to_supplied_original'] for x in copies)}")
    return 0 if out['all_final_commands_pass'] and not broken and all(x['identical_to_supplied_original'] for x in copies) else 1

if __name__=='__main__':raise SystemExit(main())
