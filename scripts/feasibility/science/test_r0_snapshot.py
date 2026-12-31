"""Real isolated immutable-serving/stale-source guard test; synthetic lifecycle only."""
import copy,json,shutil,subprocess,tempfile,urllib.request,uuid
from pathlib import Path
from controller import Controller
from runtime import ProbeError,read_json,write_json

def verify_immutable_view(root):
    meta=read_json(root/'.local/science/r0/meta.json')
    with tempfile.TemporaryDirectory(prefix='genesis-r0-owned-') as temp:
        scratch=Path(temp)/'repo';scratch.mkdir()
        def git(*args):return subprocess.check_output(['git',*args],cwd=scratch,stderr=subprocess.PIPE,text=True).strip()
        git('init');(scratch/'.gitignore').write_text('.local/\n')
        for name in meta['hashes']:
            p=scratch/name;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(root/name,p)
        name='scripts/feasibility/science/r0_server.py';p=scratch/name;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(root/name,p)
        for name in ['report.json','meta.json','hardening-report.json']:
            p=scratch/'.local/science/r0'/name;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(root/'.local/science/r0'/name,p)
        m=copy.deepcopy(read_json(root/'prototypes/science-platform/manifest.json'))
        component=next(c for c in m['components'] if c['id']=='foundation-inspector');component['builds']=[]
        m['components']=[component];m['profiles']['wsl']['default_components']=[component['id']]
        m['profiles']['container']['available']=False;m['profiles']['kubernetes']['available']=False
        p=scratch/'prototypes/science-platform/manifest.json';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(m))
        git('add','.');git('-c','user.name=Fixture','-c','user.email=fixture@invalid','commit','-m','isolated immutable-view guard fixture')
        c=Controller(scratch,workspace='r0-snapshot-'+uuid.uuid4().hex[:10]);meta['source_id']=c.source['id'];write_json(scratch/'.local/science/r0/meta.json',meta)
        instance='snapshot-guard';result=None
        try:
            result=c.visual(instance);port=result['components'][0]['port']
            target=scratch/'prototypes/science-platform/foundation/fixtures/s01-solar.json';original=target.read_bytes()
            target.write_bytes(original+b'\n') # Only the test-owned isolated copy.
            with urllib.request.urlopen(f'http://127.0.0.1:{port}/data/s01-solar.json',timeout=3) as response:assert response.read()==original,'old source served changed bytes'
            try:c.assert_snapshot()
            except ProbeError:pass
            else:raise AssertionError('changed source qualified under captured build/source')
            changed=Controller(scratch,workspace=c.workspace);assert changed.status(instance)['components'][0]['status']=='OUTDATED_SOURCE'
            c.stop(instance);assert c.status(instance)['status']=='STOPPED'
            try:c.visual(instance)
            except ProbeError:pass
            else:raise AssertionError('stale report/source started after fixture mutation')
            return {'immutable_http_bytes':True,'source_mutation_refused':True,'status':'OUTDATED_SOURCE','restart_refused':True,'owned_cleanup':True,'scope':'isolated copied fixture source guard, not canonical scientific evidence'}
        finally:
            if result:c.stop(instance)
