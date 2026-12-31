"""Atomic publication for bounded test evidence, separate from lifecycle state.

Windows replace-only retries: initial + five attempts, sleeping at most1.55s.
Never reruns a test, deletes a destination, or performs a partial in-place write.
"""
import hashlib,json,os,tempfile,time,uuid
from pathlib import Path
from runtime import ProbeError

IS_WINDOWS=os.name=='nt'
RETRY_DELAYS=(.05,.1,.2,.4,.8)
RETRYABLE_WINERRORS=frozenset((5,32,33))
AUDIT_CAP=65536

class PublicationError(ProbeError):
    def __init__(self,diagnostic):
        self.diagnostic=diagnostic
        super().__init__('EVIDENCE_PUBLICATION: '+json.dumps(diagnostic,sort_keys=True))

def _safe_parent(path):
    for item in [path,*path.parents]:
        if item.is_symlink() or item.exists() and getattr(item.lstat(),'st_file_attributes',0)&0x400:
            raise ProbeError('Evidence path contains a link/reparse point; refusing publication')
    if path.exists() and not path.is_file():raise ProbeError('Evidence target is not a regular file')

def _audit(parent,record):
    path=parent/'publication-retries.jsonl';_safe_parent(path)
    data=(json.dumps(record,sort_keys=True)+'\n').encode('utf-8')
    if path.exists() and path.stat().st_size+len(data)>AUDIT_CAP:raise OSError('Evidence retry audit quota exceeded')
    fd=os.open(path,os.O_CREAT|os.O_WRONLY|os.O_APPEND,0o600)
    try:
        if os.write(fd,data)!=len(data):raise OSError('Incomplete evidence audit write')
    finally:os.close(fd)

def publish_json(path,data):
    path=Path(path);_safe_parent(path);path.parent.mkdir(parents=True,exist_ok=True,mode=0o700)
    parent=path.parent.stat();parent_identity=(parent.st_dev,parent.st_ino)
    encoded=(json.dumps(data,indent=2)+'\n').encode('utf-8')
    fd,name=tempfile.mkstemp(prefix=path.name+'.evidence-',suffix='.tmp',dir=path.parent)
    temp=Path(name);started=time.monotonic();attempt=0;errors=[];complete=False;published=False;slept=0.0
    try:
        with os.fdopen(fd,'wb') as stream:stream.write(encoded);stream.flush();os.fsync(stream.fileno())
        complete=True
        for attempt in range(1,len(RETRY_DELAYS)+2):
            _safe_parent(path);current=path.parent.stat()
            if (current.st_dev,current.st_ino)!=parent_identity:raise OSError('Evidence parent identity changed')
            try:os.replace(temp,path);published=True;break
            except OSError as error:
                errors.append({'attempt':attempt,'exception':type(error).__name__,'errno':error.errno,'winerror':getattr(error,'winerror',None)})
                if not IS_WINDOWS or getattr(error,'winerror',None) not in RETRYABLE_WINERRORS or attempt>len(RETRY_DELAYS):raise
                delay=RETRY_DELAYS[attempt-1];time.sleep(delay);slept+=delay
        if errors:_audit(path.parent,{'event':'atomic-replace-retry','target':path.name,'attempts':attempt,'errors':errors,'elapsed_s':time.monotonic()-started,'sleep_s':slept,'published':True})
    except (OSError,ProbeError) as error:
        diagnostic={'target':path.name,'attempts':attempt,'errors':errors,'elapsed_s':time.monotonic()-started,'sleep_s':slept,'complete_temp':temp.name if complete and temp.exists() else None,'temp_sha256':hashlib.sha256(encoded).hexdigest() if complete else None,'target_exists':path.exists(),'publication_succeeded':published,'exception':type(error).__name__,'errno':getattr(error,'errno',None),'winerror':getattr(error,'winerror',None)}
        # Fresh, exclusive sidecar only; diagnostic failure never hides the original
        # failure or removes the complete temp. This does not call publish_json.
        sidecar=path.parent/(path.name+'.publication-failure-'+uuid.uuid4().hex[:12]+'.json')
        try:
            with sidecar.open('x',encoding='utf-8') as stream:json.dump(diagnostic,stream,indent=2)
            diagnostic['diagnostic_file']=sidecar.name
        except OSError:pass
        raise PublicationError(diagnostic) from error
