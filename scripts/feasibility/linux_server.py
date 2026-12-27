"""Bounded Linux-only 01B runner. No installs, rendering, cloud, or permanent services."""
import argparse,concurrent.futures,contextlib,datetime,hashlib,http.client,json,math,os,platform,signal,socket,statistics,subprocess,sys,threading,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
SCIENCE=ROOT/'prototypes/platform-feasibility/science'
HOST=ROOT/'prototypes/platform-feasibility/host'
LOCAL=ROOT/'.local/01b'
TERMINAL={'Completed','Failed','TimedOut','Cancelled'}
BODY=b'{"steps":4096,"seed":42}'

def redact(s):
    return str(s).replace(str(ROOT),'<repo>').replace(str(Path.home()),'<user>').replace('/mnt/d/Exodus/Exodus-Humanity','<windows-repo>')
def write(path,data):path.parent.mkdir(parents=True,exist_ok=True);path.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
def proc(pid):
    try:
        fields=Path(f'/proc/{pid}/stat').read_text().rsplit(')',1)[1].split()
        return {'pid':int(pid),'state':fields[0],'ppid':int(fields[1]),'group':int(fields[2]),'session':int(fields[3]),'cpu_s':(int(fields[11])+int(fields[12]))/os.sysconf('SC_CLK_TCK'),'start':fields[19],'rss_bytes':int(fields[21])*os.sysconf('SC_PAGE_SIZE')}
    except (FileNotFoundError,ProcessLookupError,PermissionError):return None

def members(session):return [r for p in Path('/proc').iterdir() if p.name.isdigit() and (r:=proc(p.name)) and r['session']==session]

def owned_stop(state):
    pid=state['pid'];now=proc(pid)
    if not now:return
    if now['start']!=state['start']:raise RuntimeError('PID ownership changed; refusing stop')
    os.kill(pid,signal.SIGTERM)
    deadline=time.monotonic()+6
    while proc(pid) and time.monotonic()<deadline:time.sleep(.02)
    now=proc(pid)
    if now and now['state']!='Z':raise RuntimeError('Graceful host stop exceeded6s; inspect recorded ownership, no global kill')

class Suite:
    def __init__(self,out):
        self.out=out;out.mkdir(parents=True,exist_ok=False);self.checks=[];self.commands=[];self.env=os.environ.copy()
        self.env.update({'PATH':str(Path.home()/'.cargo/bin')+':'+str(Path.home()/'.local/dotnet')+':'+self.env.get('PATH',''),'RUSTUP_TOOLCHAIN':'1.91.1','CARGO_TARGET_DIR':str(ROOT/'.local/target-science'),'DOTNET_CLI_TELEMETRY_OPTOUT':'1','DOTNET_SKIP_FIRST_TIME_EXPERIENCE':'1','DOTNET_NOLOGO':'1','DOTNET_ROOT':str(Path.home()/'.local/dotnet')})
        self.worker=ROOT/'.local/target-science/release/genesis-science-smoke'
    def check(self,name,ok,observed,expected='assertion satisfied',status=None):
        self.checks.append({'id':name,'status':status or ('PASS' if ok else 'FAIL'),'expected':expected,'observed':observed});print(name,self.checks[-1]['status'],flush=True)
    def command(self,name,args,cwd=ROOT,timeout=180):
        start=time.monotonic();p=subprocess.Popen(list(map(str,args)),cwd=cwd,env=self.env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,start_new_session=True)
        try:output,_=p.communicate(timeout=timeout);code=p.returncode
        except subprocess.TimeoutExpired:os.killpg(p.pid,signal.SIGKILL);output,_=p.communicate();code=-9
        except BaseException:
            if p.poll() is None:os.killpg(p.pid,signal.SIGKILL)
            p.communicate();raise
        rec={'id':name,'command':[redact(x) for x in args],'cwd':redact(cwd),'exit_code':code,'duration_s':time.monotonic()-start,'output':redact(output)};self.commands.append(rec);write(self.out/'commands.json',self.commands);self.check(name,code==0,{'exit_code':code,'duration_s':rec['duration_s']},'exit0');return code==0
    def environment(self):
        cmds=[('os',['cat','/etc/os-release']),('kernel',['uname','-rm']),('cpus',['nproc']),('memory',['head','-5','/proc/meminfo']),('disk',['df','-h','.']),('identity',['id','-u']),('git',['git','--version']),('rustup',['rustup','show']),('rustc',['rustc','-Vv']),('cargo',['cargo','-V']),('python',['python3','--version']),('dotnet',['dotnet','--info']),('gcc',['gcc','--version']),('cgroup',['stat','-fc','%T','/sys/fs/cgroup']),('limits',['bash','-c','ulimit -a']),('systemd',['cat','/proc/1/comm']),('cpu-model',['bash','-c',"lscpu | head -20"])]
        for name,args in cmds:self.command('environment-'+name,args)
        self.command('cgroup-write-check',['python3','-c',"import os; print('root_writable',os.access('/sys/fs/cgroup',os.W_OK)); print(open('/proc/self/cgroup').read())"])
        cpu_code="import resource; resource.setrlimit(resource.RLIMIT_CPU,(1,2)); x=0\nfor i in range(250000000): x+=i"
        parent="import subprocess,sys,signal; p=subprocess.run([sys.executable,'-c',"+repr(cpu_code)+"],timeout=4); print('child_returncode',p.returncode); assert p.returncode==-signal.SIGXCPU"
        self.command('isolation-per-child-cpu-rlimit',['python3','-c',parent],timeout=6)
        memory_code="import resource; resource.setrlimit(resource.RLIMIT_AS,(64*1024*1024,64*1024*1024))\ntry: b=bytearray(128*1024*1024)\nexcept MemoryError: print('MemoryError at64MiB address-space cap')\nelse: raise SystemExit('limit not enforced')"
        self.command('isolation-per-child-address-space-rlimit',['python3','-c',memory_code],timeout=5)
        tracked=subprocess.check_output(['git','ls-files'],cwd=ROOT,text=True).splitlines();new=subprocess.check_output(['git','ls-files','--others','--exclude-standard'],cwd=ROOT,text=True).splitlines()
        hashes={name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in sorted(set(tracked+new)) if (ROOT/name).is_file() and (name.startswith('prototypes/platform-feasibility/science/') or name.startswith('prototypes/platform-feasibility/host/') or name=='scripts/feasibility/linux_server.py')}
        write(self.out/'source.json',{'commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),'dirty':subprocess.check_output(['git','status','--porcelain'],cwd=ROOT,text=True),'source_hashes':hashes,'filesystem':'Linux native filesystem; not /mnt/d','clean_os':False})
    def build(self):
        for name,args in [('fmt',['fmt','--check']),('clippy',['clippy','--locked','--all-targets','--','-D','warnings']),('test',['test','--locked']),('release',['build','--release','--locked'])]:self.command('S3-science-'+name,['cargo','+1.91.1',*args],SCIENCE)
        self.command('S3-pip-check',[SCIENCE/'.venv/bin/python','-m','pip','check'],SCIENCE)
        self.command('S3-pytest',[SCIENCE/'.venv/bin/python','-m','pytest','-q'],SCIENCE)
        self.command('S3-host-build',['dotnet','build','-c','Release','-p:RestoreLockedMode=true','--nologo'],HOST)
        self.command('S3-terminal-publication-selftest',['dotnet',HOST/'bin/Release/net10.0/HostSmoke.dll','--state-self-test'],HOST)
    def science(self):
        self.command('S4-reference',[SCIENCE/'.venv/bin/python',SCIENCE/'reference.py','--worker',self.worker,'--output',self.out/'numerical.json'])
        samples=[]
        for steps in [4096,8192]:
            for repeat in range(5):
                start=time.monotonic();p=subprocess.run([self.worker],input=json.dumps({'steps':steps,'seed':42}),text=True,capture_output=True,timeout=5);data=json.loads(p.stdout);samples.append({'steps':steps,'repeat':repeat,'roundtrip_ms':(time.monotonic()-start)*1000,**data})
        write(self.out/'numerical-samples.json',samples)
        for name,body in [('above-bound',b'{"steps":1000001,"seed":42}'),('negative',b'{"steps":-1,"seed":42}'),('unknown',b'{"steps":4096,"seed":42,"x":0}'),('oversize',b'x'*4097)]:
            p=subprocess.run([self.worker],input=body,capture_output=True,timeout=5);self.check('S4-'+name,p.returncode==2,{'exit':p.returncode},'exit2')
    @contextlib.contextmanager
    def host(self,concurrency=2,queue=8,deadline=2000,queuewait=3000):
        with socket.socket() as s:s.bind(('127.0.0.1',0));port=s.getsockname()[1]
        ledger=self.out/f'pids-{port}.jsonl';env=self.env|{'GENESIS_PORT':str(port),'GENESIS_CONCURRENCY':str(concurrency),'GENESIS_QUEUE_CAP':str(queue),'GENESIS_DEADLINE_MS':str(deadline),'GENESIS_QUEUE_WAIT_MS':str(queuewait),'GENESIS_RETENTION':'16','GENESIS_SMOKE_WORKER':str(self.worker),'GENESIS_FEASIBILITY_FIXTURES':'1','GENESIS_TEST_PYTHON':sys.executable,'GENESIS_TEST_FIXTURE':str(HOST/'fixture_worker.py'),'GENESIS_PID_LEDGER':str(ledger)}
        log=(self.out/f'host-{port}.log').open('w');begin=time.monotonic();p=subprocess.Popen(['dotnet',str(HOST/'bin/Release/net10.0/HostSmoke.dll')],env=env,cwd=HOST,stdout=log,stderr=log,start_new_session=True)
        self.port=port;self.hostpid=p.pid;self.ledger=ledger
        LOCAL.mkdir(parents=True,exist_ok=True);state={'pid':p.pid,'start':proc(p.pid)['start'],'port':port};write(LOCAL/'active-host.json',state)
        try:
            for _ in range(160):
                if p.poll() is not None:raise RuntimeError('Host exited: '+redact((self.out/f'host-{port}.log').read_text()))
                try:
                    if self.request('/health')[0]==200:break
                except OSError:pass
                time.sleep(.025)
            else:raise RuntimeError('Host startup deadline')
            self.startup_ms=(time.monotonic()-begin)*1000
            yield p
        finally:
            if p.poll() is None:p.send_signal(signal.SIGTERM)
            try:p.wait(timeout=7)
            except subprocess.TimeoutExpired:raise RuntimeError('Host did not shut down; owned state retained for inspection')
            log.close();(LOCAL/'active-host.json').unlink(missing_ok=True)
    def request(self,path,body=None,chunked=False):
        c=http.client.HTTPConnection('127.0.0.1',self.port,timeout=6)
        try:
            c.request('POST' if body is not None else 'GET',path,body=[body] if chunked else body,headers={'Content-Type':'application/json'},encode_chunked=chunked)
            r=c.getresponse();raw=r.read();return r.status,json.loads(raw) if raw and r.getheader('content-type','').startswith('application/json') else raw.decode(errors='replace')
        finally:c.close()
    def submit(self,fixture=None,body=BODY):return self.request('/jobs'+('?fixture='+fixture if fixture else ''),body)
    def waitjob(self,id,states=TERMINAL,seconds=6):
        end=time.monotonic()+seconds
        while time.monotonic()<end:
            status,d=self.request('/jobs/'+id)
            if status==200 and d['state'] in states:return d
            time.sleep(.01)
        raise RuntimeError('job did not reach '+str(states))
    def cancel(self,id):return self.request('/jobs/'+id+'/cancel',b'')
    def host_tests(self):
        with self.host() as host:
            for name,path,body,expected in [('health','/health',None,200),('valid','/run',BODY,200),('malformed','/run',b'{broken',400),('invalid','/run',b'{"steps":0,"seed":42}',400),('oversized','/run',b'x'*4097,413),('timeout','/run?timeoutFixture=1',BODY,504),('after-timeout-health','/health',None,200)]:
                code,data=self.request(path,body);ok=code==expected and (name!='valid' or data.get('state',{}).get('steps')==4096);self.check('S5-original-'+name,ok,{'http':code},expected)
            s=socket.create_connection(('127.0.0.1',self.port));s.sendall(b'POST /run?timeoutFixture=1 HTTP/1.1\r\nHost: localhost\r\nContent-Length: '+str(len(BODY)).encode()+b'\r\n\r\n'+BODY);time.sleep(.15);s.close();time.sleep(.4)
            workers=self.request('/diagnostics')[1]['workers'];self.check('S5-original-disconnect-cleanup',workers['active']==0,workers,'0 owned workers')
            for name,payload,chunked,expected in [('exact-byte-limit',BODY+b' '*(4096-len(BODY)),False,200),('chunked-at-limit',BODY+b' '*(4096-len(BODY)),True,200),('chunked-over',b'x'*4097,True,413),('multibyte-over',b'{"steps":4096,"seed":42,"x":"'+bytes([195,169])*2100+b'"}',True,413),('multibyte-under',b'{"steps":4096,"seed":42,"x":"'+bytes([195,169])+b'"}',True,400)]:
                before=self.request('/diagnostics')[1]['workers']['started'];code,_=self.request('/run',payload,chunked);after=self.request('/diagnostics')[1]['workers']['started'];self.check('S5-'+name,code==expected and (expected==200 or before==after),{'http':code,'workers_started':after-before},str(expected)+'; rejected requests launch0')
            for mode,expected in [('stdout',502),('stderr',502),('crash',502),('malformed',502),('nonfinite',502),('slowstdin',504)]:
                code,data=self.request('/run?fixture='+mode,BODY);reason={'stdout':'OutputQuota','stderr':'OutputQuota','crash':'WorkerExit','malformed':'InvalidResult','nonfinite':'InvalidResult','slowstdin':'TimedOut'}[mode];self.check('S5-fixture-'+mode,code==expected and data.get('error')==reason,{'http':code,'result':data},str(expected)+' '+reason);code,_=self.request('/run',BODY);self.check('S5-recovery-'+mode,code==200,code,200)
            for action in ['timeout','disconnect']:
                with concurrent.futures.ThreadPoolExecutor(1) as pool:
                    if action=='timeout':future=pool.submit(self.request,'/run?fixture=tree',BODY)
                    else:
                        sock=socket.create_connection(('127.0.0.1',self.port));sock.sendall(b'POST /run?fixture=tree HTTP/1.1\r\nHost: localhost\r\nContent-Length: '+str(len(BODY)).encode()+b'\r\n\r\n'+BODY)
                    time.sleep(.3);entries=[json.loads(x) for x in self.ledger.read_text().splitlines()];group=entries[-1]['group'];observed=members(group)
                    if action=='timeout':future.result(timeout=6)
                    else:sock.close();time.sleep(.5)
                    survivors=members(group);self.check('S5-tree-'+action,len(observed)>=3 and not survivors,{'observed':observed,'survivors':survivors},'leader/child/grandchild observed; no survivors incl zombies')
            # Request body deadline, incomplete chunked body, no worker starts.
            with socket.create_connection(('127.0.0.1',self.port),timeout=4) as sock:
                sock.sendall(b'POST /run HTTP/1.1\r\nHost: localhost\r\nTransfer-Encoding: chunked\r\n\r\n1\r\n{\r\n');response=sock.recv(4096);self.check('S5-request-deadline',b'408' in response.split(b'\r\n')[0],response.split(b'\r\n')[0].decode(),'HTTP408')
            self.check('S5-final-cleanup',self.request('/diagnostics')[1]['workers']['cleanupFailures']==0,self.request('/diagnostics')[1]['workers'])
    def job_tests(self):
        with self.host(concurrency=1,queue=2,queuewait=500):
            _,running=self.submit('tree');id=running['id'];self.waitjob(id,{'Running'});time.sleep(.2)
            _,queued=self.submit();qid=queued['id'];self.cancel(qid);self.cancel(qid);q=self.waitjob(qid);self.check('S6-queued-duplicate-cancel',q['state']=='Cancelled',q,'Cancelled')
            # Fill remaining queue while one worker is held.
            submissions=[self.submit('sleep') for _ in range(3)];statuses=[x[0] for x in submissions];self.check('S6-overload',429 in statuses,statuses,'explicit429 at capacity')
            time.sleep(.6)
            expired=[self.waitjob(d['id']) for code,d in submissions if code==202]
            self.check('S6-queue-deadline',all(j['state']=='TimedOut' and j['outcome'] is None for j in expired),expired,'queued jobs expire without worker launch')
            self.cancel(id);r=self.waitjob(id);self.check('S6-running-cancel',r['state']=='Cancelled' and r['outcome']['cleaned'],r,'Cancelled after cleanup')
            time.sleep(.6)
            # Allow queued jobs to time out their queue deadline.
            time.sleep(2.1);diag=self.request('/diagnostics')[1];self.check('S6-caps',diag['workers']['maximum']<=1 and diag['jobs']['queued']<=2,diag)
        with self.host(concurrency=2):
            for mode,target in [('crash','Failed'),('sleep','TimedOut'),(None,'Completed')]:
                _,j=self.submit(mode);r=self.waitjob(j['id']);self.check('S6-terminal-'+target,r['state']==target,r,target);before=r['state'];self.cancel(j['id']);self.check('S6-terminal-immutable-'+target,self.waitjob(j['id'])['state']==before,before)
            # Bounded cancellation/normal-exit races; accepted cancellation must never become Completed.
            races=[]
            for delay in [0,.03,.07,.25]:
                _,j=self.submit('near-exit');time.sleep(delay);_,reply=self.cancel(j['id']);r=self.waitjob(j['id']);races.append({'delay_s':delay,'cancel_reply':reply['state'],'terminal':r['state']})
            self.check('S6-cancel-terminal-race',all(x['terminal']=='Cancelled' if x['cancel_reply'] in ('CancellationRequested','Cancelled') else x['terminal']==x['cancel_reply'] for x in races) and {x['terminal'] for x in races}=={'Cancelled','Completed'},races)
            with concurrent.futures.ThreadPoolExecutor(1) as pool:
                held=[self.submit('tree')[1] for _ in range(2)]
                for j in held:self.waitjob(j['id'],{'Running'})
                request=pool.submit(self.request,'/run',BODY);time.sleep(.1)
                for j in held:self.cancel(j['id'])
                code,_=request.result(timeout=6)
                for j in held:self.waitjob(j['id'])
                diag=self.request('/diagnostics')[1]
                self.check('S6-mixed-route-global-cap',code==200 and diag['workers']['maximum']<=2 and diag['workers']['active']==0,diag,'shared synchronous/asynchronous process cap2')
            ids=[]
            for _ in range(22):
                _,j=self.submit();ids.append(j['id']);self.waitjob(j['id'])
            d=self.request('/diagnostics')[1];code,_=self.request('/jobs/'+ids[0]);self.check('S6-retention',d['jobs']['terminal']<=16 and code==404,{'diagnostics':d,'oldest_http':code},'<=16 terminal records; oldest404')
            _,j=self.submit('tree');self.waitjob(j['id'],{'Running'});time.sleep(.25);entries=[json.loads(x) for x in self.ledger.read_text().splitlines()];group=entries[-1]['group'];seen=members(group)
        self.check('S7-shutdown-tree-cleanup',len(seen)>=3 and not members(group),{'observed':seen,'survivors':members(group)},'owned subtree exits during graceful host shutdown')
        with self.host():code,_=self.request('/run',BODY);self.check('S7-new-host-recovery',code==200,code,200)
    def benchmark(self):
        batches=[];supported=[c for c in [1,2,4,8] if c<=os.cpu_count()]
        for c in [1,2,4,8]:
            if c not in supported:self.check('S8-concurrency-'+str(c),False,{'logical_cpus':os.cpu_count()},'safe capacity',status='NOT RUN')
        for c in supported:
            with self.host(concurrency=c,queue=8) as host:
                idle=proc(host.pid);idle_start=time.monotonic();time.sleep(.25);idle_end=proc(host.pid);idle_record={'sample_s':time.monotonic()-idle_start,'rss_bytes':idle_end['rss_bytes'],'cpu_s':idle_end['cpu_s']-idle['cpu_s'],'startup_to_health_ms':self.startup_ms}
                # Warmup is retained separately.
                _,j=self.submit(body=b'{"steps":1000000,"seed":42}');warm=self.waitjob(j['id'])
                for repeat in range(3):
                    if int(next(x.split()[1] for x in Path('/proc/meminfo').read_text().splitlines() if x.startswith('MemAvailable:')))<512*1024:raise RuntimeError('Resource floor reached')
                    observations=[];stop=threading.Event();session=host.pid
                    def monitor():
                        while not stop.wait(.01):
                            rows=members(session)
                            # workers use separate owned sessions; include recursive PPID closure.
                            allrows=[r for p in Path('/proc').iterdir() if p.name.isdigit() and (r:=proc(p.name))];owned={host.pid}
                            for _ in range(4):owned.update(r['pid'] for r in allrows if r['ppid'] in owned)
                            observations.append({'t':time.monotonic(),'rss_bytes':sum(r['rss_bytes'] for r in allrows if r['pid'] in owned),'processes':len(owned)})
                    thread=threading.Thread(target=monitor);thread.start();begin=time.monotonic();hstart=proc(host.pid)['cpu_s']
                    def one(_):
                        submitted=time.monotonic();code,j=self.submit(body=b'{"steps":1000000,"seed":42}')
                        if code!=202:return {'submission_http':code}
                        result=self.waitjob(j['id']);result['client_end_to_end_ms']=(time.monotonic()-submitted)*1000;return result
                    with concurrent.futures.ThreadPoolExecutor(c) as pool:results=list(pool.map(one,range(16)))
                    elapsed=time.monotonic()-begin;stop.set();thread.join();hend=proc(host.pid)['cpu_s'];ok=all(r.get('state')=='Completed' for r in results);completed=[r for r in results if r.get('state')=='Completed'];latencies=sorted(r['client_end_to_end_ms'] for r in completed)
                    batch={'concurrency':c,'repeat':repeat,'total_jobs':16,'steps':1000000,'seed':42,'elapsed_s':elapsed,'completed':len(completed),'throughput_jobs_s':len(completed)/elapsed,'client_p50_ms':statistics.median(latencies) if latencies else None,'client_p95_ms':latencies[math.ceil(.95*len(latencies))-1] if latencies else None,'percentiles':'exploratory;16 samples/batch; client polling included','host_cpu_s':hend-hstart,'worker_cpu_s':sum(r['outcome']['cpuMs'] for r in completed)/1000 if all(r['outcome']['cpuMs'] is not None for r in completed) else None,'sampled_aggregate_rss_bytes':max((r['rss_bytes'] for r in observations),default=None),'worker_cpu_source':'GNU time user+system for executable/subtree,0.01s printed resolution; null when missing','rss_sampling_ms':10,'memory_scope':'sampled sum RSS host plus observed descendants; shared pages double-counted; not peakPSS/VM total','idle':idle_record,'warmup':warm,'jobs':results,'resource_samples':observations};batches.append(batch);write(self.out/'benchmarks.json',batches);self.check(f'S8-batch-c{c}-r{repeat}',ok,{'completed':len(completed),'elapsed_s':elapsed,'throughput_jobs_s':batch['throughput_jobs_s']},'16 completed; no failed/cancelled')
                diag=self.request('/diagnostics')[1];self.check('S8-global-cap-'+str(c),diag['workers']['maximum']<=c and diag['workers']['active']==0 and diag['workers']['cleanupFailures']==0,diag)

def main():
    p=argparse.ArgumentParser();p.add_argument('--suite',choices=['all','environment','build','science','host','jobs','benchmark'],default='all');p.add_argument('--output',type=Path);p.add_argument('--stop',action='store_true');a=p.parse_args()
    if sys.platform!='linux':raise SystemExit('Run linux-server.bat from Windows, or this script within WSL Linux.')
    if a.stop:
        state=LOCAL/'active-host.json'
        if state.exists():owned_stop(json.loads(state.read_text()));print('Owned host graceful stop requested.')
        else:print('No recorded owned host.')
        return 0
    def deadline_handler(_signal,_frame):raise TimeoutError('Overall600s deadline')
    signal.signal(signal.SIGALRM,deadline_handler);signal.alarm(600)
    out=a.output or LOCAL/('run-'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ'));suite=Suite(out);begin=time.monotonic()
    try:
        for name in ['environment','build','science','host','jobs','benchmark'] if a.suite=='all' else [a.suite]:
            if time.monotonic()-begin>600:raise RuntimeError('Overall600s deadline')
            if name=='benchmark' and any(c['status']=='FAIL' for c in suite.checks):
                suite.check('S8-prerequisite',False,'prior failures','all isolation/lifecycle checks pass',status='BLOCKED');continue
            getattr(suite,{'host':'host_tests','jobs':'job_tests'}.get(name,name))()
    except Exception as e:suite.check('runner-exception',False,redact(repr(e)))
    signal.alarm(0)
    counts={s:sum(x['status']==s for x in suite.checks) for s in ['PASS','FAIL','BLOCKED','NOT RUN']};write(out/'summary.json',{'suite':a.suite,'counts':counts,'checks':suite.checks,'duration_s':time.monotonic()-begin});print(json.dumps({'results':redact(out),'counts':counts}),flush=True);return 1 if counts['FAIL'] or counts['BLOCKED'] else 0
if __name__=='__main__':raise SystemExit(main())
