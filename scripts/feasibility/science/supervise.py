"""Owned detached supervisor: stable exec identity, bounded logs, unconditional cleanup."""
import ctypes,json,os,selectors,signal,subprocess,sys,time,traceback
from pathlib import Path
from runtime import identity,capture_identity,same_process,signal_owned,write_json,BoundedLog,ProbeError

def main():
    spec=json.loads(Path(sys.argv[1]).read_text());directory=Path(sys.argv[1]).parent;logger=BoundedLog(directory,spec['log_bytes'])
    if ctypes.CDLL(None,use_errno=True).prctl(36,1,0,0,0)!=0:raise RuntimeError('subreaper unavailable')
    stopping=False
    def stop(*_):
        nonlocal stopping
        stopping=True
    signal.signal(signal.SIGTERM,stop);signal.signal(signal.SIGINT,stop)
    p=None;child_fd=None;selector=None;owned={};error=None
    supervisor=capture_identity(os.getpid(),[sys.executable,str(Path(__file__).resolve()),str(Path(sys.argv[1]).resolve())])
    write_json(directory/'bootstrap.json',{'supervisor':supervisor,'operation':spec.get('operation')})
    def descendants():
        for key in list(owned):
            if not same_process(owned[key]):del owned[key]
        rows=[]
        for d in Path('/proc').iterdir():
            if d.name.isdigit() and (r:=identity(int(d.name))):rows.append(r)
        wanted={os.getpid()}
        for _ in range(16):wanted.update(r['pid'] for r in rows if r['ppid'] in wanted)
        for r in rows:
            if r['pid'] in wanted and r['pid']!=os.getpid():owned[(r['pid'],r['start'])]=r
    def send(sig,all_children=False):
        descendants()
        for record in list(owned.values()):
            if (all_children or p is not None and record['pid']==p.pid) and same_process(record):
                try:signal_owned(record,sig)
                except (ProcessLookupError,ProbeError):pass
    try:
        end=time.monotonic()+5
        while not (directory/'authorize.json').exists():
            if stopping or time.monotonic()>end:return
            time.sleep(.02)
        if json.loads((directory/'authorize.json').read_text())['operation']!=spec.get('operation'):raise ProbeError('Start authorization mismatch')
        p=subprocess.Popen(spec['command'],cwd=spec['cwd'],env=spec['environment'],stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,start_new_session=True)
        child_fd=os.pidfd_open(p.pid) # Direct unreaped child cannot have its PID reused.
        write_json(directory/'birth.json',{'supervisor':supervisor,'child':identity(p.pid),'operation':spec.get('operation')})
        selector=selectors.DefaultSelector();selector.register(p.stdout,selectors.EVENT_READ)
        child=capture_identity(p.pid,spec['command']);write_json(directory/'process.json',{'supervisor':supervisor,'child':child})
        deadline=None
        while True:
            descendants()
            if stopping and deadline is None:send(signal.SIGTERM);deadline=time.monotonic()+6
            for key,_ in selector.select(.05):
                data=os.read(key.fileobj.fileno(),8192)
                if data:logger.append(data)
                else:selector.unregister(key.fileobj)
            if p.poll() is not None:break
            if deadline and time.monotonic()>deadline:send(signal.SIGKILL,True);break
    except BaseException as e:
        error=type(e).__name__;logger.append(traceback.format_exc()[-8192:].encode())
    finally:
        # Never let a timeout skip descendant cleanup or the exit evidence.
        if p is not None and p.poll() is None:
            if child_fd is not None:signal.pidfd_send_signal(child_fd,signal.SIGTERM)
            send(signal.SIGTERM)
            try:p.wait(timeout=6)
            except subprocess.TimeoutExpired:send(signal.SIGKILL,True)
        send(signal.SIGKILL,True)
        if p is not None:
            if p.poll() is None and child_fd is not None:signal.pidfd_send_signal(child_fd,signal.SIGKILL)
            try:p.wait(timeout=1)
            except subprocess.TimeoutExpired:error=error or 'DirectChildWaitTimeout'
        end=time.monotonic()+1
        while time.monotonic()<end:
            send(signal.SIGKILL,True)
            try:
                while os.waitpid(-1,os.WNOHANG)[0]>0:pass
            except ChildProcessError:break
            time.sleep(.01)
        descendants();survivors=[r for r in owned.values() if same_process(r)]
        write_json(directory/'exit.json',{'child_exit':p.returncode if p is not None else None,'owned_survivors':survivors,'stopped':stopping,'supervisor_error':error})
        if selector is not None:selector.close()
        if p is not None and p.stdout is not None:p.stdout.close()
        if child_fd is not None:os.close(child_fd)
if __name__=='__main__':main()
