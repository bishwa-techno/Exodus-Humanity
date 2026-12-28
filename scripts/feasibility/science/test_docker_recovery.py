"""Real isolated container failure injection; no foreign container mutations."""
import copy,json,uuid
from unittest.mock import patch
import docker_backend as module
from runtime import ProbeError,read_json,write_json

def run_recovery(b):
    checks=[]
    for phase in ('create-return','inspect','state-write','interrupt'):
        name='recover-'+uuid.uuid4().hex[:8];original=module.docker;writer=module.write_json;fired=False
        def command(*args,**kwargs):
            nonlocal fired
            result=original(*args,**kwargs)
            trigger=args[0]=='create' and phase in ('create-return','interrupt') or args[0]=='inspect' and phase=='inspect'
            if trigger and not fired:
                fired=True
                if phase=='interrupt':raise KeyboardInterrupt('Injected interruption after container creation')
                raise ProbeError('Injected failure at '+phase)
            return result
        def write(path,value):
            nonlocal fired
            if phase=='state-write' and path.name=='state.json' and not fired:fired=True;raise OSError('Injected state publication failure')
            return writer(path,value)
        try:
            try:
                with patch('docker_backend.docker',side_effect=command),patch('docker_backend.write_json',side_effect=write):b.start(name,0)
                raise AssertionError('Fault did not interrupt startup')
            except (ProbeError,OSError,KeyboardInterrupt):pass
            status=b.status(name);assert fired and status['status']=='STOPPED',status
            assert list(b.directory(name).glob('recovered-*.json'))
            assert not original('ps','-a','--filter','label=org.exodus.instance='+name,'--format','{{.ID}}')
            checks.append({'name':phase,'status':'PASS','cleanup':'Pending transaction recovered; no owned container remains'})
        finally:b.stop(name)
    # The guard is exercised without changing the actual Docker context or touching
    # a remote endpoint: only the context-inspection response is injected.
    def foreign(*args,**kwargs):
        if args[0]=='context':return json.dumps([{'Endpoints':{'docker':{'Host':'tcp://remote.invalid:2376'}}}])
        raise AssertionError('Remote context must be refused before engine access')
    with patch('docker_backend.docker',side_effect=foreign):
        try:module.engine();raise AssertionError('Remote context accepted')
        except ProbeError:pass
    checks.append({'name':'remote-context-refused-before-engine','status':'PASS'})
    kept='guard-'+uuid.uuid4().hex[:8];guard='forged-'+uuid.uuid4().hex[:8]
    try:
        b.start(kept,0);record=read_json(b.directory(kept)/'state.json');run=uuid.uuid4().hex[:12];labels=dict(record['labels']);labels['org.exodus.run']=run
        pending={'name':record['name'],'run':run,'labels':labels,'image_id':record['Image'],'source_id':record['source_id'],'created_after':record['Created']}
        write_json(b.directory(guard)/'pending.json',pending)
        try:b.recover_pending(b.directory(guard));raise AssertionError('Forged run label accepted')
        except ProbeError:pass
        assert b.status(kept)['identity_verified'];(b.directory(guard)/'pending.json').rename(b.directory(guard)/'retained-forged-fixture.json')
        checks.append({'name':'forged-pending-label-refused-kept-container-survives','status':'PASS'})
        original=module.docker
        def changed_policy(*args,**kwargs):
            result=original(*args,**kwargs)
            if args==('inspect',record['id']):
                values=json.loads(result);values[0]['HostConfig']['Memory']=134217728;return json.dumps(values)
            return result
        with patch.object(module,'docker',side_effect=changed_policy):diagnostic=b.doctor(kept)
        assert diagnostic['status']=='BLOCKED' and 'Active container runtime policy mismatch' in diagnostic['blockers']
        assert b.status(kept)['identity_verified'];checks.append({'name':'doctor-active-runtime-policy-mismatch-blocked','status':'PASS'})
    finally:b.stop(kept)
    import tempfile
    from pathlib import Path
    with tempfile.TemporaryDirectory() as directory:
        temporary=Path(directory);receipt=read_json(module.LOCAL/'image.json');receipt['image_id']='sha256:'+'0'*64;write_json(temporary/'image.json',receipt);original=module.docker
        def missing(*args,**kwargs):
            if args[:2]==('image','inspect'):raise ProbeError('Injected missing actual image')
            return original(*args,**kwargs)
        with patch.object(module,'LOCAL',temporary),patch.object(module,'docker',side_effect=missing):result=b.doctor()
        assert result['status']=='BLOCKED' and 'Actual prepared image absent' in result['blockers']
        checks.append({'name':'doctor-missing-actual-image-blocked-despite-receipt','status':'PASS'})
    return {'status':'PASS','executed':len(checks),'checks':checks}
