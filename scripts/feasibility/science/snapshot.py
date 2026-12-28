"""Complete raw-byte source snapshots and recoverable, serialized managed sync."""
import contextlib,io,json,os,subprocess,tarfile,uuid
from pathlib import Path,PurePosixPath
from runtime import ProbeError,digest,fingerprint,read_json,write_json,instance_lock

def checked_path(root,name):
    p=PurePosixPath(name)
    if not name or p.as_posix()!=name.rstrip('/') or '\\' in name or p.is_absolute() or '..' in p.parts or ':' in name:raise ProbeError('Unsafe managed path: '+name)
    target=root/name
    if not target.resolve().is_relative_to(root.resolve()):raise ProbeError('Managed path escapes root: '+name)
    for parent in [target,*target.parents]:
        if parent==root.parent:break
        if parent.is_symlink():raise ProbeError('Symlink in managed path: '+name)
    return target

def inventory(root,policy):
    for prefix in policy['source_roots']:
        checked_path(root,prefix)
        if not prefix.startswith(('scripts/feasibility/','prototypes/')):raise ProbeError('Unapproved source root')
    names=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard'],cwd=root,text=True).splitlines()
    result={}
    for name in sorted(set(names)):
        if not any(name==r or name.startswith(r if r.endswith('/') else r+'/') for r in policy['source_roots']):continue
        if Path(name).suffix not in policy['source_extensions'] and Path(name).name not in policy.get('source_filenames',[]):continue
        p=checked_path(root,name)
        if p.exists():
            if not p.is_file():raise ProbeError('Non-file source: '+name)
            result[name]=digest(p.read_bytes())
    return result

@contextlib.contextmanager
def source_lock(root):
    # Same lock covers sync and native build/launch/test transactions. Re-entrant
    # only within this process; another process must wait/retry explicitly.
    key=str(root.resolve())
    if key in _held:
        yield;return
    with instance_lock(root/'.local/science/source-lock'):
        _held.add(key)
        try:yield
        finally:_held.remove(key)
_held=set()

def verify(root,policy):
    state=root/'.local/science/applied-source.json'
    if (root/'.local/science/sync-pending.json').exists():raise ProbeError('Incomplete source transaction; inspect sync-pending.json and backups before recovery')
    actual=inventory(root,policy)
    if state.exists() and actual!=read_json(state)['files']:raise ProbeError('Complete managed source inventory differs from approved snapshot')
    return actual

def apply_snapshot(root,meta,archive):
    root=Path(root).resolve()
    with source_lock(root):
        pending=root/'.local/science/sync-pending.json'
        if pending.exists():raise ProbeError('Prior sync incomplete; recover from retained transaction before retry')
        policy={k:meta[k] for k in ['source_roots','source_extensions','source_filenames']}
        contents={}
        with tarfile.open(archive) as tar:
            for member in tar.getmembers():
                checked_path(root,member.name)
                if member.name in contents or not member.isfile() or member.size>2097152:raise ProbeError('Unexpected/duplicate/non-file archive entry')
                contents[member.name]=tar.extractfile(member).read()
        if set(contents)!=set(meta['files']) or sum(map(len,contents.values()))>16777216:raise ProbeError('Incomplete or excessive source archive')
        if any(digest(data)!=meta['files'][name] for name,data in contents.items()):raise ProbeError('Tampered source archive')
        manifest=json.loads(contents['prototypes/science-platform/manifest.json'])
        if any(manifest.get(k,[])!=policy[k] for k in policy):raise ProbeError('Manifest/source policy mismatch')
        def allowed(name):return any(name==r or name.startswith(r if r.endswith('/') else r+'/') for r in policy['source_roots']) and (Path(name).suffix in policy['source_extensions'] or Path(name).name in policy['source_filenames'])
        if not all(allowed(n) for n in contents):raise ProbeError('Archive contains undeclared source')
        state=root/'.local/science/applied-source.json'
        actual=inventory(root,policy)
        prior_metadata=read_json(state) if state.exists() else None
        if state.exists():prior=prior_metadata['files']
        else:
            prior={}
            for name in actual:
                p=subprocess.run(['git','show',meta['commit']+':'+name],cwd=root,capture_output=True)
                if p.returncode==0:prior[name]=digest(p.stdout)
        # Include previously managed paths even if the reviewed source policy
        # removes their root/extension. Otherwise a policy change could hide edits.
        for name in prior:
            path=checked_path(root,name)
            if path.exists():
                if not path.is_file():raise ProbeError('Managed non-file conflict: '+name)
                actual[name]=digest(path.read_bytes())
        # Unknown extras and changed/missing previously managed files are conflicts,
        # including paths scheduled for removal. Never delete a native user edit.
        conflicts=[n for n in set(actual)|set(prior) if actual.get(n)!=prior.get(n) and actual.get(n)!=meta['files'].get(n)]
        for name in contents:
            path=checked_path(root,name)
            if path.exists() and name not in actual and name not in prior and digest(path.read_bytes())!=meta['files'][name]:conflicts.append(name)
        if conflicts:raise ProbeError('Native source conflict: '+', '.join(sorted(conflicts)))
        tx=root/'.local/science/sync-transactions'/uuid.uuid4().hex;tx.mkdir(parents=True)
        removed=sorted(set(prior)-set(contents));changes=[]
        for name in sorted(set(prior)|set(contents)):
            path=checked_path(root,name)
            if path.exists():
                backup=tx/'before'/name;backup.parent.mkdir(parents=True,exist_ok=True);backup.write_bytes(path.read_bytes())
            if name in contents:
                staged=tx/'incoming'/name;staged.parent.mkdir(parents=True,exist_ok=True);staged.write_bytes(contents[name])
            changes.append({'path':name,'before':actual.get(name),'after':meta['files'].get(name)})
        journal={'status':'APPLYING','transaction':str(tx),'changes':changes,'removed':removed,'metadata':meta,'prior_metadata':prior_metadata}
        write_json(pending,journal)
        # On interruption the pending marker blocks builds; original bytes and full
        # operation plan remain recoverable. Do not advertise a mixed tree as ready.
        for change in changes:
            path=checked_path(root,change['path'])
            if change['after'] is None:path.unlink(missing_ok=True)
            else:
                path.parent.mkdir(parents=True,exist_ok=True);os.replace(tx/'incoming'/change['path'],path)
        if inventory(root,policy)!=meta['files']:raise ProbeError('Post-sync complete inventory mismatch; transaction retained')
        write_json(state,meta);write_json(root/'.local/science/windows-bridge.json',meta.get('windows_bridge',{}))
        journal['status']='COMMITTED';write_json(tx/'audit.json',journal);pending.unlink()
        return {'status':'APPLIED','removed':removed,'files':len(contents),'audit':str(tx/'audit.json')}

def recover_snapshot(root):
    """Explicit rollback, only when every current byte matches the journal plan."""
    root=Path(root).resolve()
    with source_lock(root):
        pending=root/'.local/science/sync-pending.json'
        if not pending.exists():return {'status':'UNCHANGED','reason':'No incomplete transaction'}
        journal=read_json(pending);tx=Path(journal['transaction']).resolve()
        if not tx.is_relative_to((root/'.local/science/sync-transactions').resolve()) or not tx.is_dir():raise ProbeError('Recovery transaction path mismatch')
        for item in journal['changes']:
            path=checked_path(root,item['path']);current=digest(path.read_bytes()) if path.exists() else None
            if current not in (item['before'],item['after']):raise ProbeError('User edit conflicts with rollback: '+item['path'])
            if item['before'] is not None:
                backup=checked_path(tx/'before',item['path'])
                if not backup.is_file() or digest(backup.read_bytes())!=item['before']:raise ProbeError('Rollback backup missing/tampered')
        for item in journal['changes']:
            path=checked_path(root,item['path'])
            if item['before'] is None:path.unlink(missing_ok=True)
            else:
                data=(tx/'before'/item['path']).read_bytes();temp=path.with_name(path.name+'.rollback-'+uuid.uuid4().hex[:8]);temp.write_bytes(data);os.replace(temp,path)
        state=root/'.local/science/applied-source.json';bridge=root/'.local/science/windows-bridge.json'
        if journal.get('prior_metadata') is None:state.unlink(missing_ok=True);bridge.unlink(missing_ok=True)
        else:write_json(state,journal['prior_metadata']);write_json(bridge,journal['prior_metadata'].get('windows_bridge',{}))
        journal['status']='ROLLED_BACK';write_json(tx/'rollback.json',journal);pending.unlink()
        return {'status':'ROLLED_BACK','audit':str(tx/'rollback.json')}
