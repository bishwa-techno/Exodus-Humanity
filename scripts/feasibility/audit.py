"""Export dependency license metadata; metadata is not distribution clearance."""
import importlib.metadata
import json
import os
from pathlib import Path
import subprocess

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'docs/genesis/technical-research/evidence'
def main():
    result={'date':'2026-12-02','scope':'resolved packages, including target-specific Rust dependencies; no distribution approval','rust':{},'npm':[],'python':[]}
    for relative in ['prototypes/platform-feasibility/science','prototypes/rendering/core']:
        p=subprocess.run(['cargo','+stable','metadata','--format-version','1','--locked'],cwd=ROOT/relative,capture_output=True,text=True,check=True)
        metadata=json.loads(p.stdout)
        result['rust'][relative]=[{'name':x['name'],'version':x['version'],'license':x['license'],'repository':x.get('repository')} for x in metadata['packages'] if not x['manifest_path'].startswith(str(ROOT))]
    lock=json.loads((ROOT/'prototypes/rendering/web/package-lock.json').read_text())
    for name,package in lock['packages'].items():
        if name:result['npm'].append({'name':name.removeprefix('node_modules/'),'version':package.get('version'),'license':package.get('license'),'dev':package.get('dev',False)})
    for dist in importlib.metadata.distributions():
        name=dist.metadata['Name']
        if name.lower() in {'numpy','scipy','pytest','colorama','iniconfig','packaging','pluggy','pygments'}:
            result['python'].append({'name':name,'version':dist.version,'license_expression':dist.metadata.get('License-Expression'),'license_classifiers':[x for x in dist.metadata.get_all('Classifier',[]) if x.startswith('License')]})
    (OUT/'dependency-licenses.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print('Dependency metadata written; inspect missing/unusual expressions before distribution.')
if __name__=='__main__':main()
