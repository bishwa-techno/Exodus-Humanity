"""Single manifest-driven Linux lifecycle controller for staged science feasibility."""
import argparse,datetime,json,os,platform,selectors,signal,subprocess,sys,time,urllib.error,urllib.request,uuid
from pathlib import Path
from runtime import *
from snapshot import source_lock,verify,inventory
ROOT=Path(__file__).resolve().parents[3]
DEFAULT_MANIFEST='prototypes/science-platform/manifest.json'

class Controller:
    def __init__(self,root=ROOT,manifest=None,workspace=None):
        if sys.platform!='linux':raise ProbeError('Use the thin Windows launcher or run within WSL')
        self.root=Path(root).resolve()
        if str(self.root).startswith('/mnt/'):raise ProbeError('Native controller requires Linux-filesystem checkout')
        self.manifest_path=(self.root/(manifest or DEFAULT_MANIFEST)).resolve();self.manifest=load_manifest(self.manifest_path,self.root)
        config=self.root/'.local/science/applied-source.json'
        workspace=workspace or (read_json(config).get('workspace') if config.exists() else None) or 'exodus-humanity'
        self.events=[];self.workspace=safe_name(workspace);self.state=Path.home()/'.local/state/genesis-science'/self.workspace
        self.local=self.root/'.local/science';self.source=source_identity(self.root,self.manifest)
        self.values={'root':str(self.root),'python':sys.executable,'cargo':str(Path.home()/'.cargo/bin/cargo'),'dotnet':str(Path.home()/'.local/dotnet/dotnet'),'worker':str(self.root/'.local/target-science/release/genesis-science-smoke'),'host_dll':str(self.root/'prototypes/platform-feasibility/host/bin/Release/net10.0/HostSmoke.dll')}
        self.environment={'PATH':str(Path.home()/'.cargo/bin')+':'+str(Path.home()/'.local/dotnet')+':/usr/bin:/bin','HOME':str(Path.home()),'LANG':'C.UTF-8','DOTNET_ROOT':str(Path.home()/'.local/dotnet'),'DOTNET_CLI_TELEMETRY_OPTOUT':'1','DOTNET_SKIP_FIRST_TIME_EXPERIENCE':'1','DOTNET_NOLOGO':'1','RUSTUP_TOOLCHAIN':'1.91.1','CARGO_TARGET_DIR':str(self.root/'.local/target-science'),'PYTHONDONTWRITEBYTECODE':'1'}
    def expand(self,value,extra=None):
        try:return value.format_map(self.values|dict(extra or {}))
        except KeyError as e:raise ProbeError('Unknown manifest variable '+str(e))
    def profile(self,name):
        if name not in self.manifest['profiles']:raise ProbeError('Unknown profile: '+name)
        profile=self.manifest['profiles'][name]
        if not profile.get('available'):raise Unavailable(profile.get('reason','Profile unavailable'))
        if profile.get('backend','native')!='native':raise Unavailable('Profile uses the registered Docker backend; invoke the common CLI with --profile container. No native fallback.')
        return profile
    def location(self,instance):return self.state/'instances'/safe_name(instance)
    def assert_snapshot(self):
        verify(self.root,self.manifest)
        if source_identity(self.root,self.manifest)['id']!=self.source['id']:raise ProbeError('Source changed since controller construction; retry from a verified snapshot')
    def http(self,port,path,body=None):
        req=urllib.request.Request(f'http://127.0.0.1:{port}'+path,data=body,headers={'Content-Type':'application/json'})
        try:
            with urllib.request.urlopen(req,timeout=.7) as r:return r.status,json.loads(r.read(65537))
        except urllib.error.HTTPError as e:return e.code,{}
    def inspect(self,record,health=True):
        if not same_process(record['supervisor']) or not same_process(record['child']):return 'STALE_IDENTITY'
        child_now=identity(record['child']['pid'])
        if child_now is None or child_now['state']=='Z':return 'STALE_IDENTITY'
        if child_now['ppid']!=record['supervisor']['pid']:return 'PARENT_MISMATCH'
        if not owns_listener(record['child']['pid'],record['port']):return 'LISTENER_MISMATCH'
        if not health:return 'RUNNING'
        try:
            code,data=self.http(record['port'],record['identity_path'])
            if code!=200 or data!={'instance':record['run_id'],'source':record['source_id'],'config':record['config_id'],'component':record['id'],**({'stage':'PREP','maturity':'legacy-fixture'} if record['id']=='legacy-orbit-host' else {})}:return 'IDENTITY_MISMATCH'
            code,data=self.http(record['port'],record['health_path'])
            return 'RUNNING' if code==200 and data.get('status')=='ok' else 'UNHEALTHY'
        except (OSError,ValueError):return 'UNHEALTHY'
    def status(self,instance='user'):
        directory=self.location(instance);path=directory/'state.json'
        if (directory/'pending.json').exists():return {'status':'ATTENTION','instance':instance,'reason':'Incomplete start transaction; run stop to reconcile owned resources','pending':read_json(directory/'pending.json')}
        if not path.exists():return {'status':'STOPPED','instance':instance,'components':[],'stage':self.manifest['stage']}
        state=read_json(path);components=[]
        for record in state['components']:
            status=self.inspect(record)
            if status=='RUNNING' and record['source_id']!=self.source['id']:status='OUTDATED_SOURCE'
            components.append({'id':record['id'],'status':status,'port':record['port'],'endpoint':f"http://127.0.0.1:{record['port']}",'pid':record['child']['pid'],'maturity':record['maturity'],'log_directory':record['directory'],'source_id':record['source_id'],'build_id':record['build_id']})
        return {'status':'RUNNING' if components and all(c['status']=='RUNNING' for c in components) else 'ATTENTION','instance':instance,'components':components,'stage':self.manifest['stage'],'manifest':str(self.manifest_path.relative_to(self.root))}
    def execute(self,args,cwd,output,timeout=180):
        output.parent.mkdir(parents=True,exist_ok=True);begin=time.monotonic();p=subprocess.Popen(args,cwd=cwd,env=self.environment,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,start_new_session=True)
        read=selectors.DefaultSelector();read.register(p.stdout,selectors.EVENT_READ);data=bytearray();failure=None
        try:
            while read.get_map():
                if time.monotonic()-begin>timeout:raise ProbeError('Command deadline exceeded')
                for key,_ in read.select(.1):
                    chunk=os.read(key.fileobj.fileno(),8192)
                    if chunk:
                        data.extend(chunk)
                        if len(data)>1048576:raise ProbeError('Command log quota exceeded')
                    else:read.unregister(key.fileobj)
            p.wait(timeout=2)
        except BaseException as e:
            failure=e
            if p.poll() is None:os.killpg(p.pid,signal.SIGTERM)
            try:p.wait(timeout=5)
            except subprocess.TimeoutExpired:os.killpg(p.pid,signal.SIGKILL);p.wait(timeout=2)
        finally:read.close();p.stdout.close()
        text=clean_text(data.decode(errors='replace'),self.root);output.write_text(text)
        record={'command':[clean_text(a,self.root) for a in args],'cwd':clean_text(cwd,self.root),'exit_code':p.returncode,'elapsed_s':time.monotonic()-begin,'output':output.name}
        if failure:raise failure
        return record
    def builds(self,ids,rebuild=False):
        with source_lock(self.root):return self._builds(ids,rebuild)
    def _builds(self,ids,rebuild=False):
        self.assert_snapshot()
        if ids:
            active_rust=subprocess.check_output([str(Path.home()/'.cargo/bin/rustc'),'+'+self.manifest['pins']['rust'],'--version'],env=self.environment,text=True).strip()
            active_dotnet=subprocess.check_output([self.values['dotnet'],'--version'],cwd=self.root/'prototypes/platform-feasibility/host',env=self.environment,text=True).strip()
            if not active_rust.startswith('rustc '+self.manifest['pins']['rust']+' ') or active_dotnet!=self.manifest['pins']['dotnet']:raise ProbeError('Active toolchain differs from pins')
        receipts=self.local/'builds.json';old=read_json(receipts) if receipts.exists() else {};done=[]
        for name in dict.fromkeys(ids):
            task=self.manifest['builds'][name];inputs={str(p.relative_to(self.root)):digest(p.read_bytes()) for pattern in task['inputs'] for p in self.root.glob(pattern) if p.is_file()};signature=fingerprint({'task':task,'inputs':inputs,'pins':self.manifest['pins'],'complete_source':self.source['id'],'active_tools':{'rust':active_rust,'dotnet':active_dotnet}});outputs=[Path(self.expand(x)) for x in task['outputs']]
            cached=old.get(name,{})
            if not rebuild and cached.get('input')==signature and all(p.exists() and cached.get('outputs',{}).get(str(p))==digest(p.read_bytes()) for p in outputs):done.append({'task':name,'status':'CACHED'});continue
            for tool,version in [('rust',self.manifest['pins']['rust']),('dotnet',self.manifest['pins']['dotnet'])]:
                if not Path(self.values['cargo' if tool=='rust' else 'dotnet']).exists():raise ProbeError('Missing pinned '+tool+'; run documented setup, launcher does not install')
            installed=subprocess.check_output([str(Path.home()/'.cargo/bin/rustup'),'toolchain','list'],text=True,env=self.environment)
            if not any(line.startswith(self.manifest['pins']['rust']+'-') for line in installed.splitlines()):raise ProbeError('Pinned Rust not installed; no automatic rustup install')
            if subprocess.check_output([self.values['dotnet'],'--version'],cwd=self.root/'prototypes/platform-feasibility/host',text=True,env=self.environment).strip()!=self.manifest['pins']['dotnet']:raise ProbeError('SDK pin mismatch')
            rec=self.execute([self.expand(x) for x in task['command']],self.root/task['cwd'],self.local/'build-logs'/(name+'-'+uuid.uuid4().hex[:8]+'.log'))
            if rec['exit_code']!=0:raise ProbeError('Build failed: '+name+'; see '+str(self.local/'build-logs'))
            if not all(p.exists() for p in outputs):raise ProbeError('Build did not produce declared outputs')
            old[name]={'input':signature,'outputs':{str(p):digest(p.read_bytes()) for p in outputs},'command':rec};write_json(receipts,old);done.append({'task':name,'status':'BUILT'})
        return done
    def start(self,instance='user',profile='wsl',port=None,rebuild=False,component_ids=None):
        profile_data=self.profile(profile);directory=self.location(instance)
        with source_lock(self.root),instance_lock(directory):
            self.assert_snapshot()
            if (directory/'pending.json').exists():raise ProbeError('Pending start must be reconciled with stop before restart')
            state_path=directory/'state.json'
            if state_path.exists():
                state=read_json(state_path);current=self.status(instance)
                if current['status']=='RUNNING' and state['profile']==profile and state['manifest_id']==fingerprint(self.manifest) and set(component_ids or profile_data['default_components'])<=set(c['id'] for c in state['components']) and (port in (None,0) or state['components'][0]['port']==port) and not rebuild:return current|{'reused':True}
                if any(same_process(c['supervisor']) or same_process(c['child']) for c in state['components']):
                    if not rebuild:raise ProbeError('Existing instance needs attention or a rebuild. Inspect status; stop it or use --rebuild for owned components.')
                    self._stop(directory,state)
                else:
                    # Only archive our metadata; never signal a reused/foreign PID.
                    self._stop(directory,state)
            components=ordered_components(self.manifest,component_ids or profile_data['default_components']);builds=self.builds([name for c in components for name in c.get('builds',[])],rebuild)
            records=[];run_id=uuid.uuid4().hex;state={'profile':profile,'manifest_id':fingerprint(self.manifest),'source':self.source,'run_id':run_id,'components':records}
            pending={'operation':run_id,'profile':profile,'instance':instance,'components':[],'phase':'PLANNED'};write_json(directory/'pending.json',pending)
            try:
                for number,c in enumerate(components):
                    owned_supervisor=None;record=None
                    chosen=free_port(port if port is not None and number==0 else c.get('default_port',0));config=fingerprint({'component':c,'profile':profile,'port':chosen,'instance':instance});extra={'port':str(chosen),'run_id':run_id,'source_id':self.source['id'],'config_id':config}
                    command=[self.expand(x,extra) for x in c['command']];environment=self.environment|{k:self.expand(v,extra) for k,v in c.get('environment',{}).items()};component_dir=directory/run_id/c['id'];component_dir.mkdir(parents=True,mode=0o700)
                    spec={'command':command,'cwd':str(self.root/c['cwd']),'environment':environment,'log_bytes':self.manifest['limits']['log_bytes'],'operation':run_id};write_json(component_dir/'spec.json',spec)
                    supervisor_command=[sys.executable,str(Path(__file__).with_name('supervise.py')),str(component_dir/'spec.json')]
                    deadline=time.monotonic()+self.manifest['limits']['readiness_s']
                    pending['components'].append({'directory':str(component_dir),'command':supervisor_command});pending['phase']='CREATING';write_json(directory/'pending.json',pending)
                    spawned=subprocess.run([sys.executable,str(Path(__file__).with_name('spawn_detached.py')),*supervisor_command[1:]],cwd=self.root,env=self.environment,capture_output=True,text=True,timeout=3,check=True)
                    supervisor_pid=int(spawned.stdout.strip())
                    owned_supervisor=capture_identity(supervisor_pid,supervisor_command)
                    write_json(component_dir/'authorize.json',{'operation':run_id})
                    while time.monotonic()<deadline:
                        if not same_process(owned_supervisor):raise ProbeError('Startup failed for '+c['id'])
                        if (component_dir/'process.json').exists():
                            process=read_json(component_dir/'process.json');record={'id':c['id'],'maturity':c['maturity'],'supervisor':process['supervisor'],'child':process['child'],'port':chosen,'run_id':run_id,'source_id':self.source['id'],'config_id':config,'health_path':c['health'],'identity_path':c['identity'],'directory':str(component_dir),'build_id':fingerprint({b:read_json(self.local/'builds.json')[b]['outputs'] for b in c.get('builds',[])})}
                            if self.inspect(record)=='RUNNING':break
                        time.sleep(.05)
                    else:raise ProbeError('Readiness deadline for '+c['id'])
                    records.append(record);write_json(state_path,state)
            except BaseException:
                self._recover_pending(directory)
                state_path.unlink(missing_ok=True)
                self.events.append({'action':'startup-rollback','instance':instance,'new_supervisor_survives':False})
                raise
            pending['phase']='COMMITTED';write_json(directory/('start-'+run_id+'.json'),pending);(directory/'pending.json').unlink()
            self.events.append({'action':'start','instance':instance,'components':[{'id':r['id'],'pid':r['child']['pid'],'supervisor_pid':r['supervisor']['pid'],'child_start':r['child']['start'],'port':r['port'],'source_id':r['source_id'],'config_id':r['config_id']} for r in records]})
            return self.status(instance)|{'reused':False,'builds':builds,'stop_command':'scripts\\feasibility\\science\\science-stop.bat --instance '+instance,'linux_stop_command':'python3 scripts/feasibility/science/controller.py stop --instance '+instance}
    def _recover_pending(self,directory):
        path=directory/'pending.json'
        if not path.exists():return
        pending=read_json(path)
        for planned in reversed(pending['components']):
            component=Path(planned['directory'])
            if not component.resolve().is_relative_to(directory.resolve()):raise ProbeError('Pending namespace mismatch')
            boot=component/'bootstrap.json';exited=component/'exit.json';end=time.monotonic()+2
            while not boot.exists() and not exited.exists() and time.monotonic()<end:time.sleep(.02)
            if boot.exists():
                value=read_json(boot);record=value['supervisor']
                if value['operation']!=pending['operation']:raise ProbeError('Pending operation identity mismatch')
                expected=digest(b'\0'.join(x.encode() for x in planned['command'])+b'\0')
                if record['command']!=expected:raise ProbeError('Pending command identity mismatch')
                if same_process(record):
                    signal_owned(record,signal.SIGTERM);end=time.monotonic()+8
                    while same_process(record) and time.monotonic()<end:time.sleep(.02)
                if same_process(record):raise ProbeError('Pending supervisor still alive; journal retained')
            if not exited.exists() or read_json(exited)['owned_survivors']:raise ProbeError('Pending cleanup cannot be proved; journal retained for review')
        write_json(directory/('recovered-'+pending['operation']+'.json'),pending);path.unlink()

    def _stop(self,directory,state):
        for record in reversed(state['components']):
            if not same_process(record['supervisor']):
                if same_process(record['child']):raise ProbeError('Supervisor identity stale but child alive; inspect before cleanup')
                for key in ['supervisor','child']:
                    now=identity(record[key]['pid'])
                    if now and any(now[field]!=record[key][field] for field in (['pid','start','uid','boot']+(['command'] if now['state']!='Z' else []))):raise ProbeError('Recorded PID was reused/changed; refusing signal')
                proof=Path(record['directory'])/'exit.json'
                if not proof.exists() or read_json(proof)['owned_survivors']:raise ProbeError('Supervisor missing and descendant cleanup proof unavailable; inspect retained records')
                continue
            child_now=identity(record['child']['pid'])
            if child_now and any(child_now[field]!=record['child'][field] for field in (['pid','start','uid','boot']+(['command'] if child_now['state']!='Z' else []))):raise ProbeError('Child identity mismatch; refusing stop')
            if same_process(record['child']) and identity(record['child']['pid'])['ppid']!=record['supervisor']['pid']:raise ProbeError('Child is not owned by recorded supervisor; refusing stop')
            args=Path('/proc')/str(record['supervisor']['pid'])/'cmdline'
            argv=[x.decode() for x in args.read_bytes().split(b'\0') if x]
            if len(argv)!=3 or Path(argv[1]).name!='supervise.py' or Path(argv[2]).resolve()!=Path(record['directory']).resolve()/'spec.json' or not Path(record['directory']).resolve().is_relative_to(directory.resolve()):raise ProbeError('Supervisor command/namespace mismatch; refusing stop')
            signal_owned(record['supervisor'],signal.SIGTERM);end=time.monotonic()+self.manifest['limits']['stop_s']
            while same_process(record['supervisor']) and time.monotonic()<end:time.sleep(.05)
            if same_process(record['supervisor']) or same_process(record['child']):raise ProbeError('Owned cleanup deadline; records retained')
            result=Path(record['directory'])/'exit.json'
            if not result.exists() or read_json(result)['owned_survivors']:raise ProbeError('Supervisor cleanup result unavailable or survivors recorded')
        self.events.append({'action':'stop','instance':directory.name,'survivors':[r['id'] for r in state['components'] if same_process(r['child']) or same_process(r['supervisor'])]})
        write_json(directory/('stopped-'+state['run_id']+'.json'),state);(directory/'state.json').unlink(missing_ok=True)
    def stop(self,instance='user',profile='wsl',expected_run=None):
        self.profile(profile)
        directory=self.location(instance)
        with instance_lock(directory):
            if expected_run:
                pending=directory/'pending.json';state=directory/'state.json'
                if pending.exists() and read_json(pending)['operation']!=expected_run:raise ProbeError('Different start transaction; refusing cleanup')
                if state.exists() and read_json(state)['run_id']!=expected_run:raise ProbeError('Different start transaction; refusing cleanup')
            self._recover_pending(directory)
            path=directory/'state.json'
            if not path.exists():return {'status':'STOPPED','instance':instance,'already_stopped':True}
            self._stop(directory,read_json(path));return {'status':'STOPPED','instance':instance,'already_stopped':False}
    def visual(self,instance='user',profile='wsl',source='fixture'):
        visual=self.manifest['visual']
        if not visual.get('available'):raise Unavailable(visual['reason'])
        if source!=visual.get('source'):raise Unavailable('This registered visual supports only '+visual.get('source','fixture'))
        if profile not in visual.get('profiles',['wsl']):raise Unavailable('R0 inspector UI is WSL only; Docker headless codecs are separate')
        result=self.start(instance,profile,component_ids=[visual['component']]);component=next(c for c in result['components'] if c['id']==visual['component']);descriptor=next(c for c in self.manifest['components'] if c['id']==visual['component']);identity_path=descriptor['identity'];return result|{'url':component['endpoint']+visual['route'],'identity_url':component['endpoint']+identity_path,'identity':self.http(component['port'],identity_path)[1],'source':source,'description':visual.get('description','')}
    def logs(self,instance='user',component=None):
        directory=self.location(instance);path=directory/'state.json'
        if not path.exists():return {'status':'STOPPED','log_root':str(directory)}
        state=read_json(path);result=[]
        for c in state['components']:
            if component and component!=c['id']:continue
            log=Path(c['directory'])/'service.log';result.append({'component':c['id'],'path':str(log),'tail':clean_text(log.read_bytes()[-8192:].decode(errors='replace'),self.root) if log.exists() else ''})
        return {'status':'OK','logs':result}
    def doctor(self,profile='wsl'):
        rows={};commands={'rust':[str(Path.home()/'.cargo/bin/rustc'),'+1.91.1','--version'],'dotnet':[self.values['dotnet'],'--version'],'python':[sys.executable,'--version'],'node':['node','--version'],'container':['docker','version','--format','{{json .Server}}']}
        for name,cmd in commands.items():
            if name=='rust':
                try:installed=subprocess.check_output([str(Path.home()/'.cargo/bin/rustup'),'toolchain','list'],env=self.environment,text=True,timeout=3)
                except (OSError,subprocess.SubprocessError):installed=''
                if not any(line.startswith('1.91.1-') for line in installed.splitlines()):rows[name]={'status':'UNAVAILABLE','reason':'Pinned toolchain absent; doctor will not install it'};continue
            try:p=subprocess.run(cmd,cwd=self.root/'prototypes/platform-feasibility/host',env=self.environment,capture_output=True,text=True,timeout=5);rows[name]={'exit':p.returncode,'output':clean_text((p.stdout+p.stderr)[:1500],self.root)}
            except (OSError,subprocess.TimeoutExpired) as e:rows[name]={'status':'UNAVAILABLE','reason':type(e).__name__}
        ports=[]
        for component in self.manifest['components']:
            port=component.get('default_port',0)
            if port==0:ports.append({'component':component['id'],'port':'auto','status':'allocated at start'});continue
            try:free_port(port);available=True
            except ProbeError:available=False
            ports.append({'component':component['id'],'default_port':port,'available_now':available,'note':'read-only observation; startup rechecks ownership/collision'})
        release=platform.freedesktop_os_release();environment={'os':release.get('PRETTY_NAME'),'version':release.get('VERSION_ID'),'kernel':platform.release(),'architecture':platform.machine(),'logical_cpus':os.cpu_count(),'memory_total_kib':int(next(line.split()[1] for line in Path('/proc/meminfo').read_text().splitlines() if line.startswith('MemTotal:'))),'filesystem':'Linux native checkout'}
        blockers=[]
        if rows['rust'].get('exit')!=0 or not rows['rust'].get('output','').startswith('rustc '+self.manifest['pins']['rust']+' '):blockers.append('Rust active version mismatch/unavailable')
        if rows['dotnet'].get('exit')!=0 or rows['dotnet'].get('output','').strip()!=self.manifest['pins']['dotnet']:blockers.append('.NET active SDK mismatch/unavailable')
        if tuple(map(int,platform.python_version_tuple()[:2]))<tuple(map(int,self.manifest['pins']['python_min'].split('.'))):blockers.append('Python below minimum')
        science_python=self.root/'prototypes/platform-feasibility/science/.venv/bin/python'
        dependency={'status':'BLOCKED'}
        try:
            probe=subprocess.run([str(science_python),'-B','-c',"import importlib.metadata,json,sys; print(json.dumps({'python':sys.version.split()[0],'versions':{n:importlib.metadata.version(n) for n in ['numpy','scipy','pytest','iniconfig','packaging','pluggy','Pygments']}}))"],env=self.environment,capture_output=True,text=True,timeout=8,check=True)
            dependency=json.loads(probe.stdout)
            expected={line.split('==')[0]:line.split('==')[1] for line in (self.root/'prototypes/platform-feasibility/science/requirements-lock.txt').read_text().splitlines() if '==' in line and ';' not in line}
            dependency['status']='READY' if dependency['versions']==expected else 'BLOCKED'
            if tuple(map(int,dependency['python'].split('.')[:2]))<tuple(map(int,self.manifest['pins']['python_min'].split('.'))):blockers.append('Scientific venv Python below minimum')
            if dependency['status']!='READY':blockers.append('Scientific venv dependency pins differ')
            checked=subprocess.run([str(science_python),'-m','pip','check'],env=self.environment,capture_output=True,text=True,timeout=8);dependency['pip_check_exit']=checked.returncode
            if checked.returncode:blockers.append('Scientific venv pip check failed')
        except (OSError,ValueError,subprocess.SubprocessError):blockers.append('Scientific venv unavailable or invalid')
        try:verify(self.root,self.manifest)
        except ProbeError as e:blockers.append(str(e))
        return {'status':'READY' if profile=='wsl' and not blockers else 'BLOCKED','blockers':blockers,'stage':self.manifest['stage'],'tools':rows,'scientific_venv':dependency,'environment':environment,'paths':self.values,'ports':ports,'source':self.source,'profiles':self.manifest['profiles'],'components':self.manifest['components'],'suites':self.manifest['suites'],'visual':self.manifest['visual'],'checkout':str(self.root),'science_python_ready':dependency.get('status')=='READY','mutation':'none','warnings':['Linux Node absent; R0 adapter explicitly uses existing Windows Node'] if rows['node'].get('exit')!=0 else []}


def fresh_controller(c):
    """Clean build without deleting any checkout/output or changing the user's Git branch."""
    manifest_relative=str(c.manifest_path.relative_to(c.root))
    if manifest_relative not in c.source['files']:raise ProbeError('Clean rebuild requires a reviewed manifest in the source snapshot')
    target=Path.home()/'projects'/('Exodus-Humanity-science-clean-'+c.source['commit'][:12]+'-'+uuid.uuid4().hex[:8])
    subprocess.run(['git','clone','--no-hardlinks','--no-checkout',str(c.root),str(target)],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
    subprocess.run(['git','checkout','--detach',c.source['commit']],cwd=target,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
    for name in set(inventory(target,c.manifest))-set(c.source['files']):
        (target/name).unlink() # Fresh isolated clone only; no user files or previous outputs.
    for name,expected in c.source['files'].items():
        data=(c.root/name).read_bytes()
        if digest(data)!=expected:raise ProbeError('Source changed while preparing clean rebuild')
        path=target/name;path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(data)
    venv=target/'prototypes/platform-feasibility/science/.venv';venv.symlink_to((c.root/'prototypes/platform-feasibility/science/.venv').resolve(),target_is_directory=True)
    write_json(target/'.local/science/applied-source.json',{'workspace':c.workspace,'commit':c.source['commit'],'files':c.source['files']})
    result=Controller(target,manifest_relative,c.workspace)
    if result.source['id']!=c.source['id']:raise ProbeError('Clean source snapshot identity differs')
    return result

def main():
    p=argparse.ArgumentParser();p.add_argument('action',choices=['doctor','start','status','stop','test','visual','run','logs','cluster-create','cluster-delete']);p.add_argument('--profile',default='wsl');p.add_argument('--instance',default='user');p.add_argument('--workspace');p.add_argument('--manifest');p.add_argument('--port',type=int);p.add_argument('--rebuild',action='store_true');p.add_argument('--clean-rebuild',action='store_true');p.add_argument('--suite',default='all');p.add_argument('--source',default='fixture');p.add_argument('--component');p.add_argument('--expected-run');a=p.parse_args()
    try:
        if a.profile in ('container','kubernetes'):
            config=read_json(ROOT/'.local/science/windows-bridge.json')
            python=config['python'].replace('\\','/');executable='/mnt/'+python[0].lower()+python[2:]
            return subprocess.call([executable,config['bridge'],a.action,*sys.argv[2:]])
        c=Controller(manifest=a.manifest,workspace=a.workspace)
        if a.clean_rebuild:
            if a.action not in ('start','run'):raise ProbeError('--clean-rebuild applies only to start/run')
            c.profile(a.profile)
            prepared=fresh_controller(c)
            c.stop(a.instance,a.profile);c=prepared;a.rebuild=True
        if a.action=='doctor':result=c.doctor(a.profile)|{'current_instance':c.status(a.instance)}
        elif a.action=='status':c.profile(a.profile);result=c.status(a.instance)
        elif a.action=='stop':result=c.stop(a.instance,a.profile,a.expected_run)
        elif a.action=='start':result=c.start(a.instance,a.profile,a.port,a.rebuild)
        elif a.action=='visual':result=c.visual(a.instance,a.profile,a.source)
        elif a.action=='logs':c.profile(a.profile);result=c.logs(a.instance,a.component)
        elif a.action=='run':
            visual_component=[c.manifest['visual']['component']] if c.manifest['visual'].get('available') else []
            result=c.start(a.instance,a.profile,a.port,a.rebuild,component_ids=list(dict.fromkeys(c.profile(a.profile)['default_components']+visual_component)))
            if c.manifest['visual'].get('available'):result=c.visual(a.instance,a.profile,a.source)
            else:result|={'mode':'HEADLESS','visual':'NOT AVAILABLE until R1','message':'Current implemented legacy service set started; no bench yet.'}
        else:
            from suites import run_suites
            result=run_suites(c,a.suite,a.profile)
        display=dict(result)
        if isinstance(display.get('source'),dict):display['source']={k:v for k,v in display['source'].items() if k!='files'}
        if a.action=='test':display={k:v for k,v in display.items() if k not in ('checks','commands')}
        print(json.dumps(display,indent=2));return 1 if result.get('status')=='FAIL' else 2 if result.get('status') in ('BLOCKED','ATTENTION') else 0
    except Unavailable as e:print(json.dumps({'status':'NOT AVAILABLE','reason':str(e)}));return 3
    except (ProbeError,OSError,ValueError,subprocess.SubprocessError) as e:print(json.dumps({'status':'BLOCKED','reason':str(e)}));return 2
if __name__=='__main__':raise SystemExit(main())
