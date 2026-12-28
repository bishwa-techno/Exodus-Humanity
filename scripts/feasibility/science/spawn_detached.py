"""Short reaped launcher; supervisor becomes a daemon owned by its transaction.

The supervisor cannot create a worker until the controller authorizes its
recorded identity. This helper has no long-lived Popen handle to abandon.
"""
import os,sys
pid=os.fork()
if pid:
    print(pid,flush=True)
else:
    os.setsid()
    fd=os.open(os.devnull,os.O_RDWR)
    for target in (0,1,2):os.dup2(fd,target)
    if fd>2:os.close(fd)
    os.execv(sys.executable,[sys.executable,sys.argv[1],sys.argv[2]])
