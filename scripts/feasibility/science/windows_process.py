"""Owned Windows forwarding processes, using kernel handles and creation time.

No Popen object/pipe is abandoned for the intentional background process.
Creation failures terminate through the returned process handle before closing it.
"""
import ctypes,os,subprocess
from ctypes import wintypes
from runtime import ProbeError,write_json

def _kernel():
    k=ctypes.WinDLL('kernel32',use_last_error=True)
    k.OpenProcess.argtypes=[wintypes.DWORD,wintypes.BOOL,wintypes.DWORD];k.OpenProcess.restype=wintypes.HANDLE
    k.CloseHandle.argtypes=[wintypes.HANDLE]
    k.GetProcessTimes.argtypes=[wintypes.HANDLE,*([ctypes.POINTER(wintypes.FILETIME)]*4)]
    k.QueryFullProcessImageNameW.argtypes=[wintypes.HANDLE,wintypes.DWORD,wintypes.LPWSTR,ctypes.POINTER(wintypes.DWORD)]
    k.GetExitCodeProcess.argtypes=[wintypes.HANDLE,ctypes.POINTER(wintypes.DWORD)]
    k.TerminateProcess.argtypes=[wintypes.HANDLE,wintypes.UINT]
    k.WaitForSingleObject.argtypes=[wintypes.HANDLE,wintypes.DWORD]
    return k

def _identity(k,handle,pid):
    times=[wintypes.FILETIME() for _ in range(4)];code=wintypes.DWORD();size=wintypes.DWORD(32768);buf=ctypes.create_unicode_buffer(size.value)
    if not k.GetProcessTimes(handle,*[ctypes.byref(t) for t in times]) or not k.QueryFullProcessImageNameW(handle,0,buf,ctypes.byref(size)) or not k.GetExitCodeProcess(handle,ctypes.byref(code)):raise ProbeError('Cannot verify Windows process handle')
    return {'pid':pid,'created':(times[0].dwHighDateTime<<32)|times[0].dwLowDateTime,'executable':os.path.normcase(buf.value),'active':code.value==259}

def identity(pid):
    k=_kernel();handle=k.OpenProcess(0x1000|0x100000,False,pid)
    if not handle:return None
    try:return _identity(k,handle,pid)
    finally:k.CloseHandle(handle)

def matches(record):
    now=identity(record['pid'])
    return now is not None and now['active'] and all(now[key]==record[key] for key in ['pid','created','executable'])

def start(command,record_path):
    import _winapi
    info=subprocess.STARTUPINFO();flags=subprocess.CREATE_NO_WINDOW|subprocess.CREATE_NEW_PROCESS_GROUP
    process,thread,pid,_=_winapi.CreateProcess(command[0],subprocess.list2cmdline(command),None,None,False,flags,None,None,info)
    try:
        value=_identity(_kernel(),process,pid);value['command']=command;write_json(record_path,value);return value
    except BaseException:
        _winapi.TerminateProcess(process,1);_winapi.WaitForSingleObject(process,5000);raise
    finally:_winapi.CloseHandle(thread);_winapi.CloseHandle(process)

def stop(record):
    k=_kernel();handle=k.OpenProcess(0x1000|0x100000|1,False,record['pid'])
    if not handle:return {'status':'STOPPED','already_exited':True}
    try:
        now=_identity(k,handle,record['pid'])
        if not all(now[key]==record[key] for key in ['pid','created','executable']):raise ProbeError('Forwarder identity mismatch; refusing termination')
        if now['active']:
            if not k.TerminateProcess(handle,0) or k.WaitForSingleObject(handle,5000)!=0:raise ProbeError('Forwarder termination not proved')
        return {'status':'STOPPED','identity':{k:v for k,v in record.items() if k!='command'}}
    finally:k.CloseHandle(handle)
