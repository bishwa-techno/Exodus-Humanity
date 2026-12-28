"""PREP-R synthetic infrastructure regressions; no scientific contracts/models."""
import copy,io,json,os,signal,subprocess,sys,tarfile,tempfile,time,types,unittest,uuid
from pathlib import Path
from unittest.mock import patch
from runtime import *
from snapshot import apply_snapshot,inventory,verify,source_lock,recover_snapshot
from suite_registry import select_suites

class SuiteTests(unittest.TestCase):
    def setUp(self):
        from controller import ROOT
        self.base=load_manifest(ROOT/'prototypes/science-platform/manifest.json',ROOT)
    def run_stub(self,mode='pass',selection='stub'):
        from suites import run_suites
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);manifest=copy.deepcopy(self.base)
            manifest['suites']={'stub':{'available':True,'handler':'synthetic-probe','profiles':['wsl'],'builds':[],'include_all':True,'required':True,'order':0,'synthetic_result':mode}}
            c=types.SimpleNamespace(root=root,local=root/'.local',state=root/'state',source={'id':'synthetic-only'},manifest=manifest,profile=lambda name:None,builds=lambda ids:None,values={'cargo':'none','dotnet':'none','worker':'none','host_dll':'none'})
            with patch('suites.verify',return_value={}):result=run_suites(c,selection,'wsl')
            self.assertTrue((Path(result['results'])/'stub-result.json').is_file())
            return result
    def test_stub_direct_and_all_execute(self):
        for selection in ('stub','all'):
            result=self.run_stub(selection=selection);self.assertEqual(result['status'],'PASS');self.assertEqual(result['counts']['PASS'],1)
    def test_zero_assertions_cannot_pass(self):self.assertEqual(self.run_stub('zero')['status'],'BLOCKED')
    def test_failure_and_exception_cannot_pass(self):
        for mode in ('fail','exception','unexpected-success'):self.assertEqual(self.run_stub(mode)['status'],'FAIL')
    def test_required_skip_blocked_expected_failure_cannot_pass(self):
        for mode in ('skip','blocked','expected-failure'):self.assertEqual(self.run_stub(mode)['status'],'BLOCKED')
    def test_missing_handler_rejected(self):
        from suites import HANDLERS
        self.base['suites']['unit']['handler']='not-implemented'
        with self.assertRaisesRegex(ProbeError,'no registered handler'):select_suites(self.base,'all','wsl',HANDLERS)
    def test_future_suites_remain_unavailable(self):
        from suites import HANDLERS
        for name in ('contract','visual','scenario','agent'):
            with self.assertRaises(Unavailable):select_suites(self.base,name,'wsl',HANDLERS)
    def test_profile_selection_no_cross_profile_claim(self):
        from suites import HANDLERS
        self.base['suites']['unit']['profiles']=['wsl']
        selected,deferred=select_suites(self.base,'all','container',HANDLERS|{'docker-recovery':lambda entry:None})
        self.assertNotIn('unit',[n for n,_,_ in selected]);self.assertIn({'suite':'unit','status':'NOT APPLICABLE','profile':'container'},deferred)
    def test_optional_skip_requires_justification(self):
        from suite_registry import outcome
        self.assertEqual(outcome([{'status':'SKIP','required':False}]),'BLOCKED')
        self.assertEqual(outcome([{'status':'SKIP','required':False,'justification':'Optional unavailable local feature'}]),'PASS')
    def test_missing_export_pointer_is_non_success(self):
        from controller import ROOT
        with tempfile.TemporaryDirectory() as root:
            p=subprocess.run([sys.executable,str(ROOT/'scripts/feasibility/science/export_results.py'),'--windows-root',root,'--checkout',root],capture_output=True,text=True)
            self.assertNotEqual(p.returncode,0);self.assertIn('pointer absent',p.stderr)
    def test_bridge_export_failure_overrides_child_success(self):
        import bridge,contextlib
        output=io.StringIO()
        def child(command,**kwargs):
            if any(str(item).endswith('export_results.py') for item in command):return types.SimpleNamespace(returncode=1)
            return types.SimpleNamespace(returncode=0,stdout='{"status":"PASS","run_id":"prep-20261228T000000Z-abcdef"}\n',stderr='')
        with patch.object(bridge,'os',types.SimpleNamespace(name='nt')),patch.object(bridge,'prepare',return_value={'checkout':'/reviewed/native','workspace':'synthetic'}),patch.object(sys,'argv',['bridge.py','test','--suite','unit']),patch.object(bridge.subprocess,'run',side_effect=child),contextlib.redirect_stdout(output):
            code=bridge.main()
        self.assertEqual(code,2);self.assertIn('"evidence_export_exit": 1',output.getvalue())
    def test_successful_child_without_current_evidence_cannot_pass(self):
        import bridge,contextlib
        output=io.StringIO()
        with patch.object(bridge,'os',types.SimpleNamespace(name='nt')),patch.object(bridge,'prepare',return_value={'checkout':'/reviewed/native','workspace':'synthetic'}),patch.object(sys,'argv',['bridge.py','test','--suite','unit']),patch.object(bridge.subprocess,'run',return_value=types.SimpleNamespace(returncode=0,stdout='{"status":"PASS"}\n',stderr='')),contextlib.redirect_stdout(output):code=bridge.main()
        self.assertEqual(code,2);self.assertIn('no current-run evidence',output.getvalue())
    def test_missing_declared_result_or_log_blocks_export(self):
        from controller import ROOT
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);folder=root/'.local/science/evidence/prep-fixture';write_json(folder/'summary.json',{'status':'PASS','counts':{'PASS':1},'commands':[{'output':'missing.log'}]});write_json(root/'.local/science/latest-test.json',{'path':str(folder)})
            p=subprocess.run([sys.executable,str(ROOT/'scripts/feasibility/science/export_results.py'),'--windows-root',directory,'--checkout',directory],capture_output=True,text=True)
            self.assertNotEqual(p.returncode,0);self.assertIn('evidence absent',p.stderr)

class SnapshotTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.root=Path(self.temp.name)/'repo';self.root.mkdir()
        self.policy={'source_roots':['scripts/feasibility/science/','prototypes/science-platform/'],'source_extensions':['.py','.json','.yaml'],'source_filenames':['Dockerfile']}
        for name,data in {'prototypes/science-platform/manifest.json':json.dumps(self.policy),'scripts/feasibility/science/old.py':'original\n'}.items():self.put(name,data)
        self.git('init');self.git('add','.');self.git('-c','user.name=Fixture','-c','user.email=fixture@invalid','commit','-m','synthetic fixture')
        self.commit=self.git('rev-parse','HEAD').strip()
    def tearDown(self):self.temp.cleanup()
    def git(self,*args):return subprocess.check_output(['git',*args],cwd=self.root,text=True,stderr=subprocess.DEVNULL)
    def put(self,name,data):
        p=self.root/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(data)
    def metadata(self,files):return dict(self.policy,commit=self.commit,workspace='synthetic',files={n:digest(d) for n,d in files.items()})
    def contents(self):return {n:(self.root/n).read_bytes() for n in inventory(self.root,self.policy)}
    def apply(self,files,meta=None,extra=None):
        archive=Path(self.temp.name)/('transfer-'+uuid.uuid4().hex+'.tar')
        with tarfile.open(archive,'w') as tar:
            for name,data in dict(files,**(extra or {})).items():
                item=tarfile.TarInfo(name);item.size=len(data);tar.addfile(item,io.BytesIO(data))
        return apply_snapshot(self.root,meta or self.metadata(files),archive)
    def test_add_modify_delete_rename_and_untracked_removal(self):
        files=self.contents();self.apply(files)
        files['scripts/feasibility/science/new.py']=b'new\r\n';self.apply(files)
        self.assertEqual((self.root/'scripts/feasibility/science/new.py').read_bytes(),b'new\r\n')
        files['scripts/feasibility/science/renamed.py']=b'changed\n';del files['scripts/feasibility/science/old.py'];del files['scripts/feasibility/science/new.py'];self.apply(files)
        self.assertFalse((self.root/'scripts/feasibility/science/old.py').exists());self.assertFalse((self.root/'scripts/feasibility/science/new.py').exists());self.assertEqual(inventory(self.root,self.policy),self.metadata(files)['files'])
        self.apply(files);self.assertEqual(verify(self.root,self.policy),self.metadata(files)['files'])
    def test_native_conflict_and_unrelated_file_preserved(self):
        files=self.contents();self.apply(files);self.put('scripts/feasibility/science/old.py','native user edit');self.put('notes.txt','unrelated')
        del files['scripts/feasibility/science/old.py']
        with self.assertRaisesRegex(ProbeError,'conflict'):self.apply(files)
        self.assertEqual((self.root/'scripts/feasibility/science/old.py').read_text(),'native user edit');self.assertEqual((self.root/'notes.txt').read_text(),'unrelated')
    def test_symlink_parent_and_extra_entries_rejected(self):
        files=self.contents()
        with self.assertRaises(ProbeError):self.apply(files,extra={'scripts/feasibility/science/extra.py':b'x'})
        outside=Path(self.temp.name)/'outside';outside.mkdir();(self.root/'scripts/feasibility/science/link').symlink_to(outside,target_is_directory=True)
        files['scripts/feasibility/science/link/escape.py']=b'escape'
        with self.assertRaisesRegex(ProbeError,'escapes|Symlink'):self.apply(files)
        self.assertFalse((outside/'escape.py').exists())
    def test_tampered_and_partial_transfer_rejected(self):
        files=self.contents();meta=self.metadata(files);files['scripts/feasibility/science/old.py']=b'tampered'
        with self.assertRaisesRegex(ProbeError,'Tampered'):self.apply(files,meta)
        del files['scripts/feasibility/science/old.py']
        with self.assertRaisesRegex(ProbeError,'Incomplete'):self.apply(files,meta)
    def test_extra_managed_file_blocks_build_verification(self):
        files=self.contents();self.apply(files);self.put('scripts/feasibility/science/extra.py','unexpected')
        with self.assertRaises(ProbeError):verify(self.root,self.policy)
    def test_interrupted_apply_retains_backups_and_blocks(self):
        files=self.contents();self.apply(files);files['scripts/feasibility/science/old.py']=b'new version'
        original=os.replace
        def interrupted(source,target):
            if Path(target).name=='old.py':raise OSError('Injected source application interruption')
            return original(source,target)
        with patch('snapshot.os.replace',side_effect=interrupted):
            with self.assertRaises(OSError):self.apply(files)
        with self.assertRaisesRegex(ProbeError,'Incomplete source transaction'):verify(self.root,self.policy)
        # os.replace also implements atomic journal creation: if failure occurred
        # before journal publication no source mutation was possible.
        self.assertEqual((self.root/'scripts/feasibility/science/old.py').read_bytes(),b'original\n')
        self.assertEqual(recover_snapshot(self.root)['status'],'ROLLED_BACK');verify(self.root,self.policy)
    def test_policy_removed_root_cannot_hide_native_edit(self):
        files=self.contents();self.apply(files);self.put('scripts/feasibility/science/old.py','native edit')
        changed=dict(self.policy,source_roots=['prototypes/science-platform/'])
        files={'prototypes/science-platform/manifest.json':json.dumps(changed).encode()}
        metadata=dict(changed,commit=self.commit,workspace='synthetic',files={n:digest(d) for n,d in files.items()})
        with self.assertRaisesRegex(ProbeError,'conflict'):self.apply(files,metadata)
        self.assertEqual((self.root/'scripts/feasibility/science/old.py').read_text(),'native edit')
    def test_rollback_refuses_user_edit(self):
        files=self.contents();self.apply(files);files['scripts/feasibility/science/old.py']=b'new version';original=os.replace
        def interrupted(source,target):
            if Path(target).name=='old.py':raise OSError('Injected application failure')
            return original(source,target)
        with patch('snapshot.os.replace',side_effect=interrupted):
            with self.assertRaises(OSError):self.apply(files)
        self.put('scripts/feasibility/science/old.py','intervening user edit')
        with self.assertRaisesRegex(ProbeError,'User edit'):recover_snapshot(self.root)
    def test_concurrent_sync_lock_refuses_second_process(self):
        with source_lock(self.root):
            code="from pathlib import Path;from snapshot import source_lock;\nwith source_lock(Path("+repr(str(self.root))+")):pass"
            p=subprocess.run([sys.executable,'-c',code],env=os.environ|{'PYTHONPATH':str(Path(__file__).parent)},capture_output=True,text=True)
            self.assertNotEqual(p.returncode,0);self.assertIn('instance lock',p.stderr)
    def test_clean_rebuild_does_not_resurrect_baseline_deleted_source(self):
        from controller import ROOT,Controller,fresh_controller
        valid=load_manifest(ROOT/'prototypes/science-platform/manifest.json',ROOT);valid.update(self.policy,components=[],builds={},suites={},profiles={'wsl':{'available':True,'default_components':[]}})
        self.put('prototypes/science-platform/manifest.json',json.dumps(valid));self.put('prototypes/platform-feasibility/science/README.md','Synthetic clone directory fixture')
        self.git('add','.');self.git('-c','user.name=Fixture','-c','user.email=fixture@invalid','commit','-m','valid synthetic controller fixture')
        (self.root/'scripts/feasibility/science/old.py').unlink();c=Controller(root=self.root,workspace='synthetic-clean')
        home=Path(self.temp.name)/'home';(home/'projects').mkdir(parents=True)
        with patch('controller.Path.home',return_value=home):prepared=fresh_controller(c)
        self.assertFalse((prepared.root/'scripts/feasibility/science/old.py').exists());self.assertEqual(prepared.source['id'],c.source['id']);self.assertEqual(verify(prepared.root,prepared.manifest),c.source['files'])

class LifecycleTests(unittest.TestCase):
    def setUp(self):
        from controller import Controller
        self.c=Controller(manifest='prototypes/science-platform/fixtures/registration.json',workspace='prepr-fault-'+uuid.uuid4().hex[:8])
    def tearDown(self):
        if (self.c.location('user')/'pending.json').exists() or (self.c.location('user')/'state.json').exists():self.c.stop()
    def test_capture_failure_after_creation_rolls_back(self):
        with patch('controller.capture_identity',side_effect=ProbeError('Injected capture failure')):
            with self.assertRaises(ProbeError):self.c.start(port=0)
        self.assertEqual(self.c.status()['status'],'STOPPED');self.assertTrue(list(self.c.location('user').glob('recovered-*.json')))
    def test_ready_state_write_failure_rolls_back(self):
        import controller
        original=controller.write_json
        def fail_state(path,value):
            if path.name=='state.json':raise OSError('Injected ready-state publication failure')
            return original(path,value)
        with patch('controller.write_json',side_effect=fail_state):
            with self.assertRaises(OSError):self.c.start(port=0)
        self.assertEqual(self.c.status()['status'],'STOPPED')
    def test_pending_operation_visible_to_new_controller(self):
        from controller import Controller
        path=self.c.location('user')/'pending.json';write_json(path,{'operation':'synthetic-uncertain','components':[{'directory':str(path.parent/'missing'),'command':['unprovable']} ]})
        other=Controller(manifest='prototypes/science-platform/fixtures/registration.json',workspace=self.c.workspace)
        self.assertEqual(other.status()['status'],'ATTENTION')
        with self.assertRaisesRegex(ProbeError,'cannot be proved'):other.stop()
        path.rename(path.with_name('retained-uncertain.json')) # Test-only journal: no resource was created.
    def test_interrupt_before_authorization_rolls_back(self):
        with patch('controller.capture_identity',side_effect=KeyboardInterrupt('Injected mid-start interrupt')):
            with self.assertRaises(KeyboardInterrupt):self.c.start(port=0)
        self.assertEqual(self.c.status()['status'],'STOPPED')
    def test_second_component_failure_cleans_first(self):
        from controller import Controller,ROOT
        manifest=copy.deepcopy(self.c.manifest);second=copy.deepcopy(manifest['components'][0]);second['id']='synthetic-second';second['command'].append('--fail-start');manifest['components'].append(second);manifest['profiles']['wsl']['default_components'].append(second['id'])
        path=ROOT/'.local/science/test-manifests'/('multi-'+uuid.uuid4().hex+'.json');write_json(path,manifest);self.c=Controller(manifest=str(path.relative_to(ROOT)),workspace=self.c.workspace)
        with self.assertRaises(ProbeError):self.c.start(port=0)
        self.assertEqual(self.c.status()['status'],'STOPPED');self.assertEqual(len(read_json(next(self.c.location('user').glob('recovered-*.json')))['components']),2)
    def test_supervisor_death_refuses_unproven_cleanup(self):
        self.c.start(port=0);path=self.c.location('user')/'state.json';record=read_json(path)['components'][0];signal_owned(record['supervisor'],signal.SIGKILL)
        end=time.monotonic()+2
        while same_process(record['supervisor']) and time.monotonic()<end:time.sleep(.02)
        self.assertEqual(self.c.status()['status'],'ATTENTION')
        with self.assertRaises(ProbeError):self.c.stop()
        # Test owner knows this synthetic server creates no children. Terminate
        # its verified identity, but never fabricate the missing supervisor proof.
        if same_process(record['child']):signal_owned(record['child'],signal.SIGTERM)
        end=time.monotonic()+2
        while same_process(record['child']) and time.monotonic()<end:time.sleep(.02)
        self.assertFalse(same_process(record['child']));path.rename(path.with_name('retained-supervisor-death.json'))
    def test_start_stop_does_not_abandon_popen_handles(self):
        import gc,warnings
        with warnings.catch_warnings(record=True) as captured:
            warnings.simplefilter('always',ResourceWarning);self.c.start(port=0);self.c.stop();gc.collect()
        self.assertFalse([w for w in captured if issubclass(w.category,ResourceWarning)])

class DoctorTests(unittest.TestCase):
    def test_controller_rejects_changed_captured_source_before_build(self):
        from controller import Controller
        c=Controller(workspace='prepr-stale-constructor');c.source['id']='not-the-current-fingerprint'
        with self.assertRaisesRegex(ProbeError,'Source changed since'):c.builds([])
    def test_wrong_sdk_is_blocked(self):
        from controller import Controller
        c=Controller(workspace='prepr-doctor-unit');original=subprocess.run
        def wrong(command,*args,**kwargs):
            if command[0]==c.values['dotnet']:return subprocess.CompletedProcess(command,0,'99.0.0\n','')
            return original(command,*args,**kwargs)
        with patch('controller.subprocess.run',side_effect=wrong):result=c.doctor()
        self.assertEqual(result['status'],'BLOCKED');self.assertIn('.NET active SDK mismatch/unavailable',result['blockers'])
    def test_python_below_minimum_is_blocked(self):
        from controller import Controller
        with patch('controller.platform.python_version_tuple',return_value=('3','10','0')):result=Controller(workspace='prepr-doctor-unit').doctor()
        self.assertEqual(result['status'],'BLOCKED');self.assertIn('Python below minimum',result['blockers'])
    def test_missing_scientific_venv_is_blocked(self):
        from controller import Controller
        original=subprocess.run
        def missing(command,*args,**kwargs):
            if '.venv/bin/python' in str(command[0]):raise FileNotFoundError('Injected missing venv')
            return original(command,*args,**kwargs)
        with patch('controller.subprocess.run',side_effect=missing):result=Controller(workspace='prepr-doctor-unit').doctor()
        self.assertEqual(result['status'],'BLOCKED');self.assertIn('Scientific venv unavailable or invalid',result['blockers'])

class KubernetesStaticTests(unittest.TestCase):
    def test_template_preserves_single_replica_and_security(self):
        from kubernetes_backend import deployment
        record={'namespace':'synthetic-static-only','labels':{'org.exodus.run':'fixture'},'run':'fixture','tag':'fixture:synthetic','source_id':'a'*64,'identity':{'config':'b'*64}}
        generated=deployment(record);items=generated['items'];workload=next(i for i in items if i['kind']=='Deployment');spec=workload['spec']['template']['spec'];container=spec['containers'][0]
        self.assertEqual(workload['spec']['replicas'],1);self.assertFalse(spec['automountServiceAccountToken']);self.assertEqual(container['imagePullPolicy'],'Never');self.assertEqual(container['securityContext']['runAsUser'],10001);self.assertTrue(container['securityContext']['readOnlyRootFilesystem']);self.assertFalse(container['securityContext']['allowPrivilegeEscalation']);self.assertEqual(container['securityContext']['capabilities']['drop'],['ALL']);self.assertFalse(spec.get('hostNetwork',False));self.assertFalse(any('hostPath' in v for v in spec['volumes']))
        self.assertEqual(next(i for i in items if i['kind']=='Service')['spec']['type'],'ClusterIP')
    def test_kind_configuration_is_single_node_loopback(self):
        from controller import ROOT
        config=read_json(ROOT/'prototypes/science-platform/kubernetes/kind.json');self.assertEqual(len(config['nodes']),1);self.assertEqual(config['networking']['apiServerAddress'],'127.0.0.1');self.assertNotIn('extraPortMappings',config['nodes'][0])
    def test_blocked_profile_cannot_claim_runtime_suite(self):
        from controller import ROOT
        manifest=read_json(ROOT/'prototypes/science-platform/manifest.json');self.assertFalse(manifest['profiles']['kubernetes']['available']);self.assertFalse(manifest['suites']['kubernetes-runtime']['available'])

