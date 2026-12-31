"""Evidence publication regressions, runnable on Windows and native Linux."""
import errno,json,os,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
import evidence
from evidence import PublicationError,publish_json

def denied(code=5):
    error=PermissionError(errno.EACCES,'Synthetic replace conflict');error.winerror=code;return error

class EvidenceTests(unittest.TestCase):
    def setUp(self):self.temporary=tempfile.TemporaryDirectory();self.root=Path(self.temporary.name);self.target=self.root/'checks.json'
    def tearDown(self):self.temporary.cleanup()
    def test_initial_and_repeat_complete_json(self):
        publish_json(self.target,{'rows':[1]});publish_json(self.target,{'rows':[1,2]})
        self.assertEqual(json.loads(self.target.read_text()),{'rows':[1,2]});self.assertFalse(list(self.root.glob('*.tmp')))
    def test_transient_replace_preserves_old_until_success(self):
        publish_json(self.target,{'version':0});original=os.replace;attempts=[]
        def replace(source,target):
            attempts.append(str(source))
            if len(attempts)<3:
                self.assertEqual(json.loads(self.target.read_text()),{'version':0});raise denied(32)
            return original(source,target)
        with patch.object(evidence,'IS_WINDOWS',True),patch.object(evidence.os,'replace',side_effect=replace),patch.object(evidence.time,'sleep') as sleep:publish_json(self.target,{'version':1})
        self.assertEqual(sleep.call_args_list,[unittest.mock.call(.05),unittest.mock.call(.1)]);self.assertEqual(len(set(attempts)),1)
        audit=json.loads((self.root/'publication-retries.jsonl').read_text());self.assertEqual(audit['attempts'],3);self.assertTrue(audit['published']);self.assertEqual(json.loads(self.target.read_text()),{'version':1})
    def test_persistent_retry_bounded_old_target_and_complete_temp_retained(self):
        publish_json(self.target,{'version':0});before=self.target.read_bytes()
        with patch.object(evidence,'IS_WINDOWS',True),patch.object(evidence.os,'replace',side_effect=denied()),patch.object(evidence.time,'sleep') as sleep:
            with self.assertRaises(PublicationError) as caught:publish_json(self.target,{'version':1})
        diagnostic=caught.exception.diagnostic;self.assertEqual(diagnostic['attempts'],6);self.assertAlmostEqual(sum(c.args[0] for c in sleep.call_args_list),1.55);self.assertEqual(self.target.read_bytes(),before)
        self.assertEqual(json.loads((self.root/diagnostic['complete_temp']).read_text()),{'version':1});self.assertFalse(diagnostic['publication_succeeded'])
    def test_nonretryable_and_nonwindows_fail_without_sleep(self):
        for windows,error in [(True,OSError(errno.ENOSPC,'Synthetic full disk')),(False,denied(5))]:
            with patch.object(evidence,'IS_WINDOWS',windows),patch.object(evidence.os,'replace',side_effect=error),patch.object(evidence.time,'sleep') as sleep:
                with self.assertRaises(PublicationError) as caught:publish_json(self.target,{'value':1})
            self.assertEqual(caught.exception.diagnostic['attempts'],1);sleep.assert_not_called()
    def test_independent_temps_do_not_collide_or_overwrite_unrelated_file(self):
        unrelated=self.root/'checks.json.tmp-other-owner';unrelated.write_text('do not change')
        names=[]
        with patch.object(evidence,'IS_WINDOWS',False),patch.object(evidence.os,'replace',side_effect=OSError(errno.EIO,'Synthetic I/O error')):
            for number in range(2):
                with self.assertRaises(PublicationError) as caught:publish_json(self.target,{'number':number})
                names.append(caught.exception.diagnostic['complete_temp'])
        self.assertNotEqual(names[0],names[1]);self.assertEqual(unrelated.read_text(),'do not change');self.assertEqual([json.loads((self.root/name).read_text())['number'] for name in names],[0,1])
    def test_target_symlink_guard_rejects_before_publication(self):
        with patch.object(Path,'is_symlink',return_value=True):
            with self.assertRaisesRegex(Exception,'link/reparse'):publish_json(self.target,{})
        self.assertFalse(self.target.exists())
    def fake_reference(self,fail_summary=False):
        import docker_tests
        from runtime import write_json,read_json
        root=self.root;stops=[]
        class Backend:
            source={'id':'synthetic-publication-test'}
            def directory(self,name):return root/'private'/name
            def start(self,name,*args):
                write_json(self.directory(name)/'state.json',{'id':'synthetic-container','port':12345});return {'identity_verified':True,'idempotent':True}
            def inspect(self,record):
                return {'Config':{'User':'10001:10001'},'Mounts':[],'Image':'synthetic-image','HostConfig':{'Memory':536870912,'MemorySwap':536870912,'NanoCpus':2000000000,'PidsLimit':64,'ReadonlyRootfs':True,'Init':True,'CapDrop':['ALL'],'SecurityOpt':['no-new-privileges:true'],'Tmpfs':{'/tmp':'rw,nosuid,noexec,size=64m'},'LogConfig':{'Type':'local','Config':{'max-size':'512k','max-file':'3'}},'PortBindings':{'5091/tcp':[{'HostIp':'127.0.0.1','HostPort':'12345'}]}}}
            def stop(self,name):stops.append(name);return {'status':'STOPPED'}
        original=docker_tests.write_json
        def fail(path,data):
            if path.name=='checks.json' and len(data)==6:raise PublicationError({'target':'checks.json','attempts':6,'winerror':5,'complete_temp':'synthetic-owned-complete.tmp'})
            if fail_summary and path.name=='summary.json':raise PublicationError({'target':'summary.json','attempts':6,'complete_temp':'synthetic-summary.tmp'})
            return original(path,data)
        local=root/'local';write_json(local/'latest-test.json',{'run_id':'older-run','status':'PASS'})
        with patch.object(docker_tests,'ROOT',root/'repo'),patch.object(docker_tests,'LOCAL',local),patch.object(docker_tests,'engine',return_value={'synthetic':True}),patch.object(docker_tests,'docker',side_effect=AssertionError('Science/reference must not run after publication failure')),patch.object(docker_tests,'write_json',side_effect=fail):
            if fail_summary:
                with self.assertRaises(PublicationError):docker_tests._run_legacy(Backend(),'reference')
                self.assertEqual(read_json(local/'latest-test.json')['run_id'],'older-run')
                result=None
            else:
                result=docker_tests._run_legacy(Backend(),'reference');self.assertEqual(read_json(local/'latest-test.json')['status'],'FAIL')
        self.assertEqual(len(stops),2)
        return result
    def test_reference_evidence_failure_preserves_executed_checks_and_not_run(self):
        result=self.fake_reference();self.assertEqual(result['status'],'FAIL');self.assertEqual(result['passed'],6)
        summary=json.loads(next((self.root/'repo/docs/genesis/technical-research/evidence/runs').glob('*/summary.json')).read_text())
        self.assertEqual(summary['reference_execution'],'NOT RUN');self.assertIn('unchanged-independent-reference',[row['name'] for row in summary['not_run']]);self.assertEqual(summary['checks'][-1]['category'],'EVIDENCE_PUBLICATION')
    def test_final_summary_failure_non_success_no_current_success_pointer(self):self.fake_reference(fail_summary=True)

if __name__=='__main__':unittest.main()
