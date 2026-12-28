"""Shared local-only lifecycle primitives. No tool installs or shell commands."""
import contextlib,hashlib,json,os,signal,socket,subprocess,time
if os.name=="nt":
    import msvcrt
else:
    import fcntl
from pathlib import Path
class ProbeError(RuntimeError):pass
class Unavailable(ProbeError):pass

def digest(data):return hashlib.sha256(data).hexdigest()
def fingerprint(data):return digest(json.dumps(data,sort_keys=True,separators=(',',':')).encode())
def read_json(path):return json.loads(path.read_text())
def write_json(path,data):
    path.parent.mkdir(parents=True,exist_ok=True,mode=0o700)
    temp=path.with_name(path.name+'.tmp-'+str(os.getpid()));temp.write_text(json.dumps(data,indent=2)+'\n');temp.chmod(0o600);temp.replace(path)
def safe_name(name):
    import re
    if not re.fullmatch('[a-z][a-z0-9-]{0,47}',name):raise ProbeError('Invalid local instance/workspace name')
    return name

def identity(pid):
    try:
        base=Path('/proc')/str(pid);fields=(base/'stat').read_text().rsplit(')',1)[1].split()
        return {'pid':int(pid),'start':fields[19],'uid':base.stat().st_uid,'boot':Path('/proc/sys/kernel/random/boot_id').read_text().strip(),'command':digest((base/'cmdline').read_bytes()),'state':fields[0],'ppid':int(fields[1]),'group':int(fields[2])}
    except (FileNotFoundError,ProcessLookupError,PermissionError):return None

def same_process(record):
    now=identity(record['pid'])
    return now is not None and now['state']!='Z' and all(now[k]==record[k] for k in ['pid','start','uid','boot','command']) and now['uid']==os.getuid()

def signal_owned(record,sig):
    if not same_process(record):raise ProbeError('Process identity changed; refusing signal')
    fd=os.pidfd_open(record['pid'])
    try:
        if not same_process(record):raise ProbeError('PID changed before signal')
        signal.pidfd_send_signal(fd,sig)
    finally:os.close(fd)

def owns_listener(pid,port):
    try:
        inodes={os.readlink(p)[8:-1] for p in (Path('/proc')/str(pid)/'fd').iterdir() if os.readlink(p).startswith('socket:[')}
        for line in Path('/proc/net/tcp').read_text().splitlines()[1:]:
            f=line.split()
            if f[1]==f'0100007F:{port:04X}' and f[3]=='0A' and f[9] in inodes:return True
    except (FileNotFoundError,ProcessLookupError,PermissionError):pass
    return False

def source_files(root,manifest):
    names=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard'],cwd=root,text=True).splitlines()
    return sorted(set(n for n in names if any(n==p or n.startswith(p) for p in manifest['source_roots']) and (Path(n).suffix in manifest['source_extensions'] or Path(n).name in manifest.get('source_filenames',[])) and (root/n).is_file()))

def source_identity(root,manifest):
    hashes={n:digest((root/n).read_bytes()) for n in source_files(root,manifest)}
    sha=subprocess.check_output(['git','rev-parse','HEAD'],cwd=root,text=True).strip()
    return {'id':fingerprint({'commit':sha,'files':hashes}),'commit':sha,'files':hashes,'dirty':bool(subprocess.check_output(['git','status','--porcelain'],cwd=root,text=True).strip())}

def load_manifest(path,root,seen=None):
    path=path.resolve();seen=set() if seen is None else seen
    if path in seen:raise ProbeError('Manifest inheritance cycle')
    if not path.is_relative_to(root.resolve()):raise ProbeError('Manifest must be within this checkout')
    seen.add(path);data=read_json(path)
    if 'extends' in data:
        base=load_manifest(path.parent/data['extends'],root,seen)
        for key,value in data.items():
            if key=='extends':continue
            if key in ('builds','profiles','suites'):base[key].update(value)
            else:base[key]=value
        data=base
    validate_manifest(data)
    return data

def validate_manifest(m):
    if m.get('schema_version')!=1:raise ProbeError('Unsupported manifest version')
    components=m.get('components',[]);ids=[c['id'] for c in components]
    if len(set(ids))!=len(ids):raise ProbeError('Duplicate component ID')
    for c in components:
        safe_name(c['id'])
        if not isinstance(c.get('command'),list) or not all(isinstance(a,str) for a in c['command']):raise ProbeError('Commands must be argument arrays, never shell strings')
        if any(d not in ids for d in c.get('depends_on',[])):raise ProbeError('Unknown dependency')
        if any(b not in m.get('builds',{}) for b in c.get('builds',[])):raise ProbeError('Unknown build task')
        for key in ['health','identity']:
            if not c[key].startswith('/') or c[key].startswith('//'):raise ProbeError('Health/identity must be local paths')
    ordered_components(m,ids)
    for profile in m['profiles'].values():
        if profile.get('available') and any(c not in ids for c in profile.get('default_components',[])):raise ProbeError('Profile references missing component')

def ordered_components(m,wanted):
    lookup={c['id']:c for c in m['components']};result=[];visiting=set();done=set()
    def visit(name):
        if name in visiting:raise ProbeError('Component dependency cycle')
        if name in done:return
        if name not in lookup:raise ProbeError('Unknown component')
        visiting.add(name)
        for dep in lookup[name].get('depends_on',[]):visit(dep)
        visiting.remove(name);done.add(name);result.append(lookup[name])
    for name in wanted:visit(name)
    return result

@contextlib.contextmanager
def instance_lock(directory):
    directory.mkdir(parents=True,exist_ok=True,mode=0o700)
    with (directory/'instance.lock').open('a+b') as lock:
        if os.name=='nt':
            if lock.tell()==0:lock.write(b'0');lock.flush()
            lock.seek(0)
            try:msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1)
            except OSError:raise ProbeError('Another lifecycle command owns this instance lock')
            try:yield
            finally:lock.seek(0);msvcrt.locking(lock.fileno(),msvcrt.LK_UNLCK,1)
        else:
            try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
            except BlockingIOError:raise ProbeError('Another lifecycle command owns this instance lock')
            yield

def free_port(port):
    if not isinstance(port,int) or not (port==0 or 1024<=port<=65535):raise ProbeError('Port must be0(auto) or1024..65535')
    with socket.socket() as s:
        try:s.bind(('127.0.0.1',port))
        except OSError:raise ProbeError(f'Port {port} occupied; no process was terminated')
        return s.getsockname()[1]

def clean_text(text,root):return str(text).replace(str(root),'<repo>').replace(str(Path.home()),'<user>')

class BoundedLog:
    def __init__(self,directory,cap,rotations=2):self.directory=directory;self.cap=cap;self.rotations=rotations
    def append(self,data):
        log=self.directory/'service.log';self.directory.mkdir(parents=True,exist_ok=True)
        if log.exists() and log.stat().st_size+len(data)>self.cap:
            (self.directory/('service.log.'+str(self.rotations))).unlink(missing_ok=True)
            for n in range(self.rotations-1,0,-1):
                old=self.directory/('service.log.'+str(n))
                if old.exists():old.replace(self.directory/('service.log.'+str(n+1)))
            log.replace(self.directory/'service.log.1')
        with log.open('ab') as f:f.write(data[-self.cap:])

def capture_identity(pid,command,timeout=1):
    """/proc cmdline can be briefly empty during exec; never freeze that as identity."""
    expected=digest(b'\0'.join(x.encode() for x in command)+b'\0');end=time.monotonic()+timeout;previous=None
    while time.monotonic()<end:
        now=identity(pid)
        if now and now['state']=='Z':return now
        if now and now['command']==expected:
            marker=tuple(now[k] for k in ['pid','start','uid','boot','command'])
            if marker==previous:return now
            previous=marker
        else:previous=None
        time.sleep(.002)
    raise ProbeError('Stable expected process identity not available within startup budget')
