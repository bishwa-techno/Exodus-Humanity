"""Registered PREP suites: unit/reference never launch HTTP; integration is isolated."""
import datetime,json,signal,sys,time,traceback,unittest,uuid
from pathlib import Path
from runtime import ProbeError,Unavailable,clean_text,write_json
from suite_registry import select_suites,outcome
from snapshot import source_lock,verify

def run_suites(c,selection,profile):
    with source_lock(c.root):
        verify(c.root,c.manifest)
        if hasattr(c,'assert_snapshot'):c.assert_snapshot()
        return _run_suites(c,selection,profile)

def _run_suites(c,selection,profile):
    c.profile(profile)
    plan,deferred=select_suites(c.manifest,selection,profile,HANDLERS);names=[name for name,_,_ in plan]
    run='prep-'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')+'-'+uuid.uuid4().hex[:6];out=c.local/'evidence'/run;out.mkdir(parents=True);checks=[];commands=[];before_instances={str(p):p.read_bytes() for p in (c.state/'instances').glob('*/state.json')}
    def check(name,ok,observed,expected,status=None):
        checks.append({'id':name,'status':status or ('PASS' if ok else 'FAIL'),'expected':expected,'observed':observed});print(name,checks[-1]['status'],flush=True)
    def command(name,args,cwd=c.root,timeout=180):
        rec=c.execute([str(x) for x in args],cwd,out/(name+'.log'),timeout);commands.append(rec);check(name,rec['exit_code']==0,rec,'exit0')
    class Result(unittest.TextTestResult):
        def startTest(self,test):self.begin=time.monotonic();super().startTest(test)
        def addSuccess(self,test):super().addSuccess(test);check(test.id(),True,{'elapsed_s':time.monotonic()-self.begin,'lifecycle_events':[event for controller in getattr(test,'controllers',[]) for event in controller.events]},'assertions and cleanup pass')
        def addFailure(self,test,err):super().addFailure(test,err);check(test.id(),False,clean_text(self._exc_info_to_string(err,test)[-5000:],c.root),'assertions and cleanup pass')
        def addError(self,test,err):super().addError(test,err);check(test.id(),False,clean_text(self._exc_info_to_string(err,test)[-5000:],c.root),'no exception')
        def addSkip(self,test,reason):super().addSkip(test,reason);check(test.id(),False,reason,'required assertion executed',status='SKIP')
        def addExpectedFailure(self,test,err):super().addExpectedFailure(test,err);check(test.id(),False,'expected failure','required assertion passed',status='EXPECTED_FAILURE')
        def addUnexpectedSuccess(self,test):super().addUnexpectedSuccess(test);check(test.id(),False,'unexpected success','test expectation satisfied',status='UNEXPECTED_SUCCESS')
    previous=signal.getsignal(signal.SIGALRM)
    previous_timer=signal.getitimer(signal.ITIMER_REAL)
    def timeout(*_):raise TimeoutError('PREP overall test deadline')
    signal.signal(signal.SIGALRM,timeout);signal.setitimer(signal.ITIMER_REAL,c.manifest['limits']['test_deadline_s']);begin=time.monotonic()
    try:
        c.builds([b for name in names for b in c.manifest['suites'][name]['builds']])
        science=c.root/'prototypes/platform-feasibility/science';host=c.root/'prototypes/platform-feasibility/host';python=science/'.venv/bin/python';cargo=c.values['cargo'];dotnet=c.values['dotnet']
        for name,entry,handler in plan:
            begin_suite=len(checks);started=time.monotonic()
            try:
                handler({'c':c,'name':name,'entry':entry,'handler':entry['handler'],'out':out,'command':command,'check':check,'Result':Result,'science':science,'host':host,'python':python,'cargo':cargo,'dotnet':dotnet})
            except Exception as e:check(name+'-handler-exception',False,clean_text(repr(e),c.root),'handler completed',status='ERROR')
            executed=checks[begin_suite:]
            for item in executed:
                item['required']=entry['required']
                if item['status']=='SKIP' and not entry['required']:item['justification']=entry.get('optional_skip_reason')
            suite_status=outcome(executed,entry['required'])
            if suite_status=='BLOCKED':check(name+'-incomplete',False,{'executed':len(executed)},'nonempty required checks all pass',status='BLOCKED')
            write_json(out/(name+'-result.json'),{'suite':name,'handler':entry['handler'],'status':suite_status,'checks':executed,'elapsed_s':time.monotonic()-started})
            if not (out/(name+'-result.json')).is_file():check(name+'-evidence-missing',False,{},'suite evidence exists',status='BLOCKED')
        if 'unit' in names and 'integration' not in names:check('unit-no-service-instance-created',before_instances=={str(p):p.read_bytes() for p in (c.state/'instances').glob('*/state.json')},{'before':len(before_instances),'after':len(list((c.state/'instances').glob('*/state.json')))},'no service started; any existing user instances unchanged')
    except Exception as e:check('suite-exception',False,clean_text(repr(e),c.root),'no runner exception')
    finally:
        signal.setitimer(signal.ITIMER_REAL,0);signal.signal(signal.SIGALRM,previous)
        if previous_timer[0]>0:signal.setitimer(signal.ITIMER_REAL,max(.001,previous_timer[0]-(time.monotonic()-begin)),previous_timer[1])
    counts={status:sum(x['status']==status for x in checks) for status in ['PASS','FAIL','ERROR','BLOCKED','SKIP','EXPECTED_FAILURE','UNEXPECTED_SUCCESS','NOT RUN']};result={'status':outcome(checks),'run_id':run,'selection':selection,'profile':profile,'counts':counts,'source':c.source,'duration_s':time.monotonic()-begin,'checks':checks,'commands':commands,'suite_results':{name:name+'-result.json' for name in names},'deferred':deferred,'container':'Separate explicit Docker profile; this native suite does not execute or claim container parity','results':str(out)};write_json(out/'summary.json',result);write_json(c.local/'latest-test.json',{'path':str(out),'run_id':run,'status':result['status']});return result

def legacy_handler(context):
    c=context['c'];name=context['handler'];out=context['out'];command=context['command'];Result=context['Result'];science=context['science'];host=context['host'];python=context['python'];cargo=context['cargo'];dotnet=context['dotnet']
    if name in ('unit','integration'):
        import test_controller
        klass=test_controller.UnitTests if name=='unit' else test_controller.IntegrationTests
        import test_remediation
        suite=unittest.defaultTestLoader.loadTestsFromTestCase(klass)
        if name=='unit':
            import test_evidence
            suite.addTests(unittest.defaultTestLoader.loadTestsFromTestCase(test_evidence.EvidenceTests))
            import test_visual_readiness
            suite.addTests(unittest.defaultTestLoader.loadTestsFromTestCase(test_visual_readiness.ReadinessTests))
        for added in ([test_remediation.SuiteTests,test_remediation.SnapshotTests,test_remediation.DoctorTests,test_remediation.KubernetesStaticTests] if name=='unit' else [test_remediation.LifecycleTests]):suite.addTests(unittest.defaultTestLoader.loadTestsFromTestCase(added))
        with (out/(name+'-tests.log')).open('w') as stream:unittest.TextTestRunner(stream=stream,verbosity=2,resultclass=Result).run(suite)
    if name=='unit':
        command('unit-rust-fmt',[cargo,'+1.91.1','fmt','--check'],science)
        command('unit-rust-clippy',[cargo,'+1.91.1','clippy','--offline','--locked','--all-targets','--','-D','warnings'],science)
        command('unit-rust-tests',[cargo,'+1.91.1','test','--offline','--locked'],science)
        command('unit-host-terminal-state',[dotnet,c.values['host_dll'],'--state-self-test'],host)
    if name=='reference':
        command('reference-pip-check',[python,'-m','pip','check'],science)
        command('reference-independent-pytest',[python,'-m','pytest','-q'],science)
        command('reference-orbit',[python,science/'reference.py','--worker',c.values['worker'],'--output',out/'reference.json'],science)
    if name=='regression':
        for suite in ['host','jobs']:
            target=out/('legacy-'+suite);command('regression-01b-'+suite,[sys.executable,c.root/'scripts/feasibility/linux_server.py','--suite',suite,'--output',target],timeout=150)

def synthetic_handler(context):
    mode=context['entry'].get('synthetic_result','pass')
    if mode=='zero':return
    if mode=='exception':raise RuntimeError('Synthetic handler exception')
    statuses={'pass':'PASS','fail':'FAIL','skip':'SKIP','blocked':'BLOCKED','unexpected-success':'UNEXPECTED_SUCCESS','expected-failure':'EXPECTED_FAILURE'}
    status=statuses.get(mode,'ERROR');context['check'](context['name']+'-synthetic',status=='PASS',{'synthetic':True,'mode':mode},'one executed synthetic assertion',status=status)

HANDLERS={name:legacy_handler for name in ['unit','reference','integration','regression']}
HANDLERS['synthetic-probe']=synthetic_handler

def foundation_handler(context):
    c=context['c'];name=context['name'];base=c.root/'prototypes/science-platform/foundation'
    if name=='contract':
        for label,args in [('rust-tests',['test','--offline','--locked']),('rust-fmt',['fmt','--check']),('rust-clippy',['clippy','--offline','--locked','--all-targets','--','-D','warnings'])]:
            context['command']('foundation-'+label,[context['cargo'],'+1.91.1',*args],base)
    target=context['out']/('r0-'+name+'.json')
    if name=='visual-fixture':
        # Lifecycle checks must share this process's re-entrant source lock.
        from r0 import run
        run(c.root,name,target)
    elif name=='hardening':context['command']('r0r-hardening',[sys.executable,c.root/'scripts/feasibility/science/hardening.py','--root',c.root,'--output',target],timeout=180)
    else:context['command']('r0-'+name,[sys.executable,c.root/'scripts/feasibility/science/r0.py',name,'--root',c.root,'--output',target],timeout=180)
    if target.exists():
        result=json.loads(target.read_text())
        for row in result['checks']:context['check'](row['id'],row['status']=='PASS',row['observed'],row['expected'])

for _name in ['contract','foundation-reference','visual-fixture','hardening']:HANDLERS[_name]=foundation_handler
