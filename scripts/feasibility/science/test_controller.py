"""PREP tests; synthetic registrations never count as scientific correctness."""
import copy,json,os,signal,socket,sys,tempfile,time,unittest,uuid
from pathlib import Path
from controller import Controller,ROOT
from runtime import *

class UnitTests(unittest.TestCase):
    def test_failed_visual_cleanup_cannot_stop_newer_transaction(self):
        c=Controller(workspace='unit-visual-cleanup')
        with tempfile.TemporaryDirectory() as d:
            c.state=Path(d);path=c.location('isolated')/'state.json';write_json(path,{'run_id':'newer','components':[]});before=path.read_bytes()
            with self.assertRaisesRegex(ProbeError,'Different start transaction'):c.stop('isolated',expected_run='older')
            self.assertEqual(path.read_bytes(),before)
    def setUp(self):self.m=load_manifest(ROOT/'prototypes/science-platform/manifest.json',ROOT)
    def test_names_reject_path_escape(self):
        for name in ['../other','/tmp/x','UPPER','a/b','a'*49]:
            with self.assertRaises(ProbeError):safe_name(name)
    def test_invalid_ports_rejected_without_binding(self):
        for port in [-1,80,65536]:
            with self.assertRaises(ProbeError):free_port(port)
    def test_command_shell_string_rejected(self):
        self.m['components'][0]['command']='sh -c unsafe'
        with self.assertRaises(ProbeError):validate_manifest(self.m)
    def test_duplicate_component_rejected(self):
        self.m['components']*=2
        with self.assertRaises(ProbeError):validate_manifest(self.m)
    def test_dependency_cycle_rejected(self):
        self.m['components'][0]['depends_on']=['legacy-orbit-host']
        with self.assertRaises(ProbeError):validate_manifest(self.m)
    def test_missing_dependency_rejected(self):
        self.m['components'][0]['depends_on']=['missing']
        with self.assertRaises(ProbeError):validate_manifest(self.m)
    def test_missing_build_rejected(self):
        self.m['components'][0]['builds']=['missing']
        with self.assertRaises(ProbeError):validate_manifest(self.m)
    def test_foreign_manifest_rejected(self):
        with self.assertRaises(ProbeError):load_manifest(Path('/tmp/not-allowed.json'),ROOT)
    def test_inheritance_registers_synthetic_without_wrappers(self):
        m=load_manifest(ROOT/'prototypes/science-platform/fixtures/registration.json',ROOT)
        self.assertEqual(m['profiles']['wsl']['default_components'],['synthetic-registration']);self.assertEqual(m['components'][0]['maturity'],'synthetic-test-only');self.assertTrue(m['visual']['available'])
    def test_fingerprint_order_independent(self):self.assertEqual(fingerprint({'a':1,'b':2}),fingerprint({'b':2,'a':1}))
    def test_pid_reuse_guard_no_signal(self):
        record=identity(os.getpid());record['start']='0'
        with self.assertRaises(ProbeError):signal_owned(record,signal.SIGTERM)
        self.assertTrue(same_process(identity(os.getpid())))
    def test_transient_empty_exec_command_is_not_frozen(self):
        from unittest.mock import patch
        base=identity(os.getpid());command=['synthetic'];good=dict(base,command=digest(b'synthetic\\0'));empty=dict(base,command=digest(b''))
        # Use an actual NUL in the expected argv digest, not an escaped text sequence.
        good['command']=digest(b'synthetic'+bytes([0]))
        with patch('runtime.identity',side_effect=[empty,good,good]):captured=capture_identity(os.getpid(),command)
        self.assertEqual(captured['command'],good['command']);self.assertNotEqual(captured['command'],empty['command'])
    def test_boot_identity_guard(self):
        record=identity(os.getpid());record['boot']='different';self.assertFalse(same_process(record))
    def test_command_identity_guard(self):
        record=identity(os.getpid());record['command']='different';self.assertFalse(same_process(record))
    def test_bounded_log_rotation(self):
        with tempfile.TemporaryDirectory() as d:
            log=BoundedLog(Path(d),1024)
            for _ in range(8):log.append(b'x'*800)
            self.assertLessEqual(sum(p.stat().st_size for p in Path(d).iterdir()),3072);self.assertLessEqual(len(list(Path(d).iterdir())),3)
    def test_unsupported_visual_never_starts(self):
        c=Controller(workspace='unit-check');c.start=lambda *a,**k:(_ for _ in ()).throw(AssertionError('service unexpectedly launched'))
        with self.assertRaises(Unavailable):c.visual(source='live')
    def test_doctor_has_no_runtime_or_source_mutation(self):
        c=Controller(workspace='prep-doctor-unit');before=c.source['id'];existed=c.state.exists();result=c.doctor();self.assertEqual(result['mutation'],'none');self.assertEqual(c.state.exists(),existed);self.assertEqual(source_identity(ROOT,c.manifest)['id'],before);self.assertIn('kernel',result['environment']);self.assertIn('ports',result)
    def test_unavailable_profile_no_fallback(self):
        c=Controller(workspace='unit-check')
        with self.assertRaises(Unavailable):c.profile('container')
        with self.assertRaises(ProbeError):c.profile('unknown')

class IntegrationTests(unittest.TestCase):
    def setUp(self):
        self.workspace='prep-test-'+uuid.uuid4().hex[:10];self.c=Controller(workspace=self.workspace);self.controllers=[self.c]
    def synthetic(self,mutate=None):
        manifest='prototypes/science-platform/fixtures/registration.json'
        if mutate:
            m=load_manifest(ROOT/manifest,ROOT);mutate(m);p=ROOT/'.local/science/test-manifests'/(uuid.uuid4().hex+'.json');write_json(p,m);manifest=str(p.relative_to(ROOT))
        c=Controller(manifest=manifest,workspace=self.workspace);self.controllers.append(c);return c
    def tearDown(self):
        errors=[]
        for c in reversed(self.controllers):
            directory=c.state/'instances'
            if directory.exists():
                for instance in directory.iterdir():
                    if (instance/'state.json').exists():
                        try:c.stop(instance.name)
                        except Exception as e:errors.append(str(e))
        self.assertFalse(errors,errors)
    def test_real_health_calculation_identity_and_clean_stop(self):
        r=self.c.start(port=0);port=r['components'][0]['port'];self.assertEqual(self.c.http(port,'/health')[0],200);code,data=self.c.http(port,'/run',b'{"steps":4096,"seed":42}');self.assertEqual(code,200);self.assertEqual(data['state']['steps'],4096);self.assertEqual(self.c.stop()['status'],'STOPPED');self.assertEqual(self.c.status()['status'],'STOPPED')
    def test_repeat_start_reuses_pid_and_build(self):
        one=self.c.start(port=0);pid=one['components'][0]['pid'];two=self.c.start(port=0);self.assertTrue(two['reused']);self.assertEqual(two['components'][0]['pid'],pid);self.assertEqual(two['components'][0]['build_id'],one['components'][0]['build_id'])
    def test_repeat_stop_idempotent(self):
        self.c.start(port=0);self.assertFalse(self.c.stop()['already_stopped']);self.assertTrue(self.c.stop()['already_stopped'])
    def test_occupied_port_preserves_foreign_listener(self):
        with socket.socket() as foreign:
            foreign.bind(('127.0.0.1',0));foreign.listen();port=foreign.getsockname()[1]
            with self.assertRaises(ProbeError):self.c.start(port=port)
            self.assertEqual(foreign.getsockname()[1],port);self.assertEqual(self.c.status()['status'],'STOPPED')
    def test_stale_start_identity_no_kill(self):
        running=self.c.start(port=0);path=self.c.location('user')/'state.json';original=read_json(path);bad=copy.deepcopy(original);bad['components'][0]['supervisor']['start']='0';write_json(path,bad)
        try:
            self.assertEqual(self.c.status()['status'],'ATTENTION')
            with self.assertRaises(ProbeError):self.c.stop()
            self.assertTrue(same_process(original['components'][0]['child']))
        finally:write_json(path,original)
    def test_forged_child_parent_rejected(self):
        self.c.start(port=0);path=self.c.location('user')/'state.json';original=read_json(path);bad=copy.deepcopy(original);bad['components'][0]['child']=identity(os.getpid());write_json(path,bad)
        try:
            with self.assertRaises(ProbeError):self.c.stop()
            self.assertTrue(same_process(identity(os.getpid())))
        finally:write_json(path,original)
    def test_failed_start_rolls_back_only_new_service(self):
        c=self.synthetic(lambda m:m['components'][0]['command'].append('--fail-start'))
        with self.assertRaises(ProbeError):c.start(instance='failed',port=0)
        self.assertEqual(c.status('failed')['status'],'STOPPED')
    def test_readiness_timeout_rolls_back(self):
        def change(m):m['components'][0]['identity']='/missing';m['limits']['readiness_s']=.5
        c=self.synthetic(change)
        with self.assertRaises(ProbeError):c.start(instance='timeout',port=0)
        self.assertEqual(c.status('timeout')['status'],'STOPPED')
    def test_failure_rollback_preserves_other_instance(self):
        user=self.c.start(instance='kept',port=0);pid=user['components'][0]['pid'];c=self.synthetic(lambda m:m['components'][0]['command'].append('--fail-start'))
        with self.assertRaises(ProbeError):c.start(instance='fail',port=0)
        self.assertEqual(self.c.status('kept')['components'][0]['pid'],pid);self.assertEqual(self.c.status('kept')['status'],'RUNNING')
    def test_isolated_integration_keeps_user_instance(self):
        user=self.c.start(instance='kept',port=0);test=self.c.start(instance='isolated',port=0);self.assertNotEqual(user['components'][0]['port'],test['components'][0]['port']);self.c.stop('isolated');self.assertEqual(self.c.status('kept')['status'],'RUNNING')
    def test_synthetic_capability_and_ui_route_registration(self):
        c=self.synthetic();r=c.visual(instance='synthetic');port=r['components'][0]['port'];self.assertEqual(r['source'],'fixture');self.assertEqual(c.status('synthetic')['status'],'RUNNING')
        import urllib.request
        with urllib.request.urlopen(r['url']) as response:body=response.read().decode()
        self.assertIn('synthetic registration fixture',body);self.assertIn('Not scientific data',body)
    def test_source_mismatch_not_silent_reuse(self):
        self.c.start(port=0);original=self.c.source['id'];self.c.source['id']='different'
        try:
            self.assertEqual(self.c.status()['status'],'ATTENTION')
            with self.assertRaises(ProbeError):self.c.start(port=0)
        finally:self.c.source['id']=original
    def test_output_logs_bounded_and_locatable(self):
        self.c.start(port=0);r=self.c.logs(component='legacy-orbit-host');self.assertEqual(len(r['logs']),1);self.assertLessEqual(len(r['logs'][0]['tail']),8192)
    def test_profiles_fail_explicitly(self):
        with self.assertRaises(Unavailable):self.c.start(profile='container')
        with self.assertRaises(ProbeError):self.c.start(profile='missing')
        self.c.start(port=0)
        with self.assertRaises(Unavailable):self.c.stop(profile='container')
        self.assertEqual(self.c.status()['status'],'RUNNING')

    def test_dead_service_record_can_stop_and_restart_safely(self):
        c=self.synthetic();c.start(instance='crash',port=0);path=c.location('crash')/'state.json';record=read_json(path)['components'][0];signal_owned(record['child'],signal.SIGTERM);end=time.monotonic()+3
        while same_process(record['supervisor']) and time.monotonic()<end:time.sleep(.05)
        self.assertFalse(same_process(record['child']));self.assertFalse(same_process(record['supervisor']));self.assertEqual(c.stop('crash')['status'],'STOPPED');self.assertEqual(c.start(instance='crash',port=0)['status'],'RUNNING')

    def test_stop_cleans_active_legacy_worker_subtree(self):
        import concurrent.futures
        r=self.c.start(port=0);port=r['components'][0]['port'];state=read_json(self.c.location('user')/'state.json');root_pid=state['components'][0]['child']['pid']
        with concurrent.futures.ThreadPoolExecutor(1) as pool:
            future=pool.submit(self.c.http,port,'/run?timeoutFixture=1',b'{"steps":4096,"seed":42}');time.sleep(.15)
            rows=[r for p in Path('/proc').iterdir() if p.name.isdigit() and (r:=identity(int(p.name)))];owned={root_pid}
            for _ in range(8):owned.update(r['pid'] for r in rows if r['ppid'] in owned)
            workers=[r for r in rows if r['pid'] in owned and r['pid']!=root_pid];self.assertGreaterEqual(len(workers),2)
            self.c.events.append({'action':'active-worker-stop','worker_pids':[r['pid'] for r in workers]});self.c.stop()
            try:code,_=future.result(timeout=3);self.assertNotEqual(code,200)
            except OSError:pass
            self.assertFalse(any(same_process(r) for r in workers))
