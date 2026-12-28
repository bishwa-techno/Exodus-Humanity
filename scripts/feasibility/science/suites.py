"""Registered PREP suites: unit/reference never launch HTTP; integration is isolated."""
import datetime,json,signal,sys,time,traceback,unittest,uuid
from pathlib import Path
from runtime import ProbeError,Unavailable,clean_text,write_json

def run_suites(c,selection,profile):
    c.profile(profile)
    names=['unit','reference','integration','regression'] if selection=='all' else [selection]
    for name in names:
        if name not in c.manifest['suites']:raise Unavailable('Suite '+name+' is NOT AVAILABLE')
        if not c.manifest['suites'][name].get('available'):raise Unavailable(c.manifest['suites'][name].get('reason','Suite unavailable'))
    run='prep-'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')+'-'+uuid.uuid4().hex[:6];out=c.local/'evidence'/run;out.mkdir(parents=True);checks=[];commands=[];before_instances={str(p):p.read_bytes() for p in (c.state/'instances').glob('*/state.json')}
    def check(name,ok,observed,expected):
        checks.append({'id':name,'status':'PASS' if ok else 'FAIL','expected':expected,'observed':observed});print(name,checks[-1]['status'],flush=True)
    def command(name,args,cwd=c.root,timeout=180):
        rec=c.execute([str(x) for x in args],cwd,out/(name+'.log'),timeout);commands.append(rec);check(name,rec['exit_code']==0,rec,'exit0')
    class Result(unittest.TextTestResult):
        def startTest(self,test):self.begin=time.monotonic();super().startTest(test)
        def addSuccess(self,test):super().addSuccess(test);check(test.id(),True,{'elapsed_s':time.monotonic()-self.begin,'lifecycle_events':[event for controller in getattr(test,'controllers',[]) for event in controller.events]},'assertions and cleanup pass')
        def addFailure(self,test,err):super().addFailure(test,err);check(test.id(),False,clean_text(self._exc_info_to_string(err,test)[-5000:],c.root),'assertions and cleanup pass')
        def addError(self,test,err):super().addError(test,err);check(test.id(),False,clean_text(self._exc_info_to_string(err,test)[-5000:],c.root),'no exception')
    previous=signal.getsignal(signal.SIGALRM)
    def timeout(*_):raise TimeoutError('PREP overall test deadline')
    signal.signal(signal.SIGALRM,timeout);signal.alarm(c.manifest['limits']['test_deadline_s']);begin=time.monotonic()
    try:
        c.builds([b for name in names for b in c.manifest['suites'][name]['builds']])
        science=c.root/'prototypes/platform-feasibility/science';host=c.root/'prototypes/platform-feasibility/host';python=science/'.venv/bin/python';cargo=c.values['cargo'];dotnet=c.values['dotnet']
        for name in names:
            if name in ('unit','integration'):
                import test_controller
                klass=test_controller.UnitTests if name=='unit' else test_controller.IntegrationTests
                with (out/(name+'-tests.log')).open('w') as stream:unittest.TextTestRunner(stream=stream,verbosity=2,resultclass=Result).run(unittest.defaultTestLoader.loadTestsFromTestCase(klass))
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
        if 'unit' in names and 'integration' not in names:check('unit-no-service-instance-created',before_instances=={str(p):p.read_bytes() for p in (c.state/'instances').glob('*/state.json')},{'before':len(before_instances),'after':len(list((c.state/'instances').glob('*/state.json')))},'no service started; any existing user instances unchanged')
    except Exception as e:check('suite-exception',False,clean_text(repr(e),c.root),'no runner exception')
    finally:signal.alarm(0);signal.signal(signal.SIGALRM,previous)
    counts={status:sum(x['status']==status for x in checks) for status in ['PASS','FAIL','BLOCKED','NOT RUN']};result={'status':'FAIL' if counts['FAIL'] else 'PASS','run_id':run,'selection':selection,'profile':profile,'counts':counts,'source':c.source,'duration_s':time.monotonic()-begin,'checks':checks,'commands':commands,'unavailable':{k:v.get('reason') for k,v in c.manifest['suites'].items() if not v.get('available')},'container':'Separate explicit Docker profile; this native suite does not execute or claim container parity','results':str(out)};write_json(out/'summary.json',result);write_json(c.local/'latest-test.json',{'path':str(out),'run_id':run,'status':result['status']});return result
