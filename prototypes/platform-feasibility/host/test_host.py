"""Start only a child loopback host; stop it and all test worker processes."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import time
import urllib.request
import urllib.error

def main(worker,output):
    env=os.environ.copy();env['GENESIS_SMOKE_WORKER']=str(worker.resolve())
    host=Path(__file__).parent/'bin/Release/net10.0/HostSmoke.dll'
    start=time.perf_counter();p=subprocess.Popen(['dotnet',str(host)],env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    results=[]
    def request(path,payload=None):
        req=urllib.request.Request('http://127.0.0.1:5087'+path,data=payload,headers={'Content-Type':'application/json'})
        begin=time.perf_counter()
        try:
            with urllib.request.urlopen(req,timeout=5) as response:
                return response.status,response.read().decode(),(time.perf_counter()-begin)*1000
        except urllib.error.HTTPError as e:
            return e.code,e.read().decode(),(time.perf_counter()-begin)*1000
    try:
        for _ in range(100):
            if p.poll() is not None:raise RuntimeError('host exited before health check')
            try:
                status,_,_=request('/health');break
            except urllib.error.URLError:time.sleep(.05)
        else:raise RuntimeError('host startup timed out')
        startup=(time.perf_counter()-start)*1000
        cases=[('health','/health',None,200),('valid','/run',b'{"steps":4096,"seed":42}',200),
               ('malformed','/run',b'{broken',400),('invalid','/run',b'{"steps":0,"seed":42}',400),
               ('oversized','/run',b'x'*4097,413),('timeout','/run?timeoutFixture=1',b'{"steps":4096,"seed":42}',504),
               ('after-timeout-health','/health',None,200)]
        for name,path,body,expected in cases:
            actual,text,elapsed=request(path,body)
            valid=actual==expected
            if name=='valid':valid=valid and json.loads(text)['state']['steps']==4096
            results.append({'id':name,'expected_http':expected,'observed_http':actual,'elapsed_ms':elapsed,'status':'PASS' if valid else 'FAIL'})
        # Disconnect a request while its deliberately delayed worker is running.
        import socket
        with socket.create_connection(('127.0.0.1',5087),timeout=2) as s:
            body=b'{"steps":4096,"seed":42}'
            s.sendall(b'POST /run?timeoutFixture=1 HTTP/1.1\r\nHost: localhost\r\nContent-Length: '+str(len(body)).encode()+b'\r\nContent-Type: application/json\r\n\r\n'+body)
            time.sleep(.15)
        time.sleep(.4)
        # Process-level cleanup evidence on Windows; no machine identifiers exported.
        if os.name=='nt':
            check=subprocess.run(['powershell','-NoProfile','-Command',"@(Get-Process -Name genesis-science-smoke -ErrorAction SilentlyContinue).Count"],capture_output=True,text=True,timeout=5)
            count=int(check.stdout.strip());results.append({'id':'cancellation-worker-cleanup','expected_workers':0,'observed_workers':count,'status':'PASS' if count==0 else 'FAIL'})
        else:results.append({'id':'cancellation-worker-cleanup','status':'NOT RUN','reason':'process-count check implemented only for Windows'})
        report={'status':'PASS' if all(x['status']=='PASS' for x in results) else 'FAIL','host':'ASP.NET Core net10.0','bind':'127.0.0.1:5087','startup_to_health_ms':startup,'checks':results,'limitations':'Local smoke; no network/service scalability inference. Cancellation is disconnect-to-worker-exit, not checkpoint publication.'}
        output.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8');print(report['status'])
        return 0 if report['status']=='PASS' else 1
    finally:
        p.terminate()
        try:p.wait(timeout=5)
        except subprocess.TimeoutExpired:p.kill();p.wait(timeout=5)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--worker',type=Path,required=True);parser.add_argument('--output',type=Path,required=True);args=parser.parse_args()
    raise SystemExit(main(args.worker,args.output))
