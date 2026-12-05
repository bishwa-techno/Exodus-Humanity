"""User-authorized POC install/smoke/lifecycle/benchmark. No drivers/AV changes.

Only one authorized adb device is selected. Serials remain private. Orientation
settings are restored in finally; screenshots/logcat are limited to the POC.
"""
import argparse
import datetime
import json
from pathlib import Path
import re
import subprocess
import time
import xml.etree.ElementTree as ET
from run import ROOT,sanitize

PACKAGE='org.exodus.genesisprobe'
ACTIVITY=PACKAGE+'/.MainActivity'

def run(output,install,lifecycle,repeats,emulator=False):
    if emulator and repeats:raise SystemExit('Emulator functional tests cannot be used for physical-device benchmarks')
    if (ROOT/'.local/01a-security-hold.json').exists():raise SystemExit('BLOCKED: Android execution hold is active')
    output.mkdir(parents=True,exist_ok=True);adb=ROOT/'.local/android-sdk/platform-tools/adb.exe'
    initial=subprocess.run([str(adb),'devices'],capture_output=True,text=True,timeout=20)
    rows=[x.split() for x in initial.stdout.splitlines()[1:] if x.strip()];ready=[x[0] for x in rows if len(x)>1 and x[1]=='device']
    if emulator:
        selected=[]
        for candidate in ready:
            if not candidate.startswith('emulator-'):continue
            avd=subprocess.run([str(adb),'-s',candidate,'emu','avd','name'],capture_output=True,text=True,timeout=10)
            if avd.stdout.splitlines() and avd.stdout.splitlines()[0].strip()=='Genesis_01A_API36':selected.append(candidate)
        ready=selected
    else:ready=[candidate for candidate in ready if not candidate.startswith('emulator-')]
    if len(ready)!=1:
        (output/'device-status.json').write_text(json.dumps({'status':'BLOCKED','authorized_device_count':len(ready),'device_states':[x[1] for x in rows if len(x)>1]},indent=2)+'\n');print('BLOCKED: exactly one authorized adb device required');return 2
    serial=ready[0];records=[]
    def safe(text):return sanitize(text).replace(serial,'<device>')
    def save():
        (output/'device-checks.json').write_text(json.dumps({'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'test_environment':'emulator functional only' if emulator else 'physical device','physical_performance_evidence':False if emulator else None,'checks':records},indent=2)+'\n')
    def command(args,binary=False,timeout=40):
        p=subprocess.run([str(adb),'-s',serial,*map(str,args)],capture_output=True,timeout=timeout)
        if p.returncode:raise RuntimeError(safe(p.stderr.decode('utf-8','replace')))
        return p.stdout if binary else p.stdout.decode('utf-8','replace').strip()
    def check(name,ok,details):
        records.append({'id':name,'status':'PASS' if ok else 'FAIL','observed':details});save();print(name,records[-1]['status'],flush=True)
        if not ok:raise RuntimeError(name+' failed')
    def click(label):
        temp='/data/local/tmp/genesis-01a-ui.xml'
        command(['shell','uiautomator','dump',temp]);xml=command(['shell','cat',temp]);tree=ET.fromstring(xml)
        for n in tree.iter('node'):
            if n.get('package')==PACKAGE and label.casefold() in [n.get('text','').casefold(),n.get('content-desc','').casefold()]:
                b=list(map(int,re.findall(r'\d+',n.get('bounds',''))));command(['shell','input','tap',(b[0]+b[2])//2,(b[1]+b[3])//2]);return
        raise RuntimeError('POC control not visible: '+label)
    def launch():command(['shell','am','start','-W','-n',ACTIVITY],timeout=60);time.sleep(2)
    def snapshot(name):
        previous=None
        try:previous=json.loads(command(['exec-out','run-as',PACKAGE,'cat','files/last-run.json'])).get('run_id')
        except (RuntimeError,json.JSONDecodeError):pass
        for attempt in range(3):
            time.sleep(1.1);click('Save JSON');time.sleep(.4)
            data=json.loads(command(['exec-out','run-as',PACKAGE,'cat','files/last-run.json']))
            if data.get('run_id') and data['run_id']!=previous:
                (output/(name+'.json')).write_text(json.dumps(data,indent=2)+'\n');return data
        raise RuntimeError('Save JSON did not produce a fresh export: '+name)
    def screenshot(name):
        focused=command(['shell','dumpsys','window','windows'])
        if PACKAGE not in focused:raise RuntimeError('POC not found in window state; screenshot not collected')
        (output/(name+'.png')).write_bytes(command(['exec-out','screencap','-p'],binary=True))
    def ready_sample(name):
        data=snapshot(name);check(name+'-submissions',data.get('frames',{}).get('submitted_frames',0)>0,{'frames':data.get('frames'),'status':data.get('status')});return data
    try:
        info={k:command(['shell','getprop',v]) for k,v in {'model':'ro.product.model','android_version':'ro.build.version.release','api':'ro.build.version.sdk','abi':'ro.product.cpu.abi','hardware':'ro.hardware'}.items()}
        (output/'device.json').write_text(json.dumps(info,indent=2)+'\n')
        if install:
            apk=ROOT/'prototypes/rendering/android/app/build/outputs/apk/debug/app-debug.apk'
            result=command(['install','-r',apk],timeout=120);check('apk-install','Success' in result,result)
        command(['shell','input','keyevent','KEYCODE_WAKEUP']);command(['shell','wm','dismiss-keyguard'])
        command(['shell','am','force-stop',PACKAGE]);launch();first=ready_sample('initial')
        check('vulkan-emulator-adapter' if emulator else 'vulkan-physical-adapter',first.get('adapter',{}).get('backend')=='Vulkan' and first.get('adapter',{}).get('device_type')!='Cpu' and bool(first.get('is_emulator_hint',True))==emulator,first.get('adapter'))
        screenshot('native-scene')
        resolution=first['resolution'];w,h=resolution
        command(['shell','input','swipe',int(w*.35),int(h*.7),int(w*.65),int(h*.72),400]);after=ready_sample('after-drag');check('drag-proxy',bool(after.get('input_to_next_native_callback_ms')),after.get('input_to_next_native_callback_ms'))
        click('Zero-size');time.sleep(1.5);zero=ready_sample('zero-size');check('zero-size-skipped',zero['frames']['zero_size_skips']>0,zero['frames'])
        click('Recreate');time.sleep(2);created=ready_sample('recreated');check('window-owner-count',created['lifecycle']['live_native_windows']==1,created['lifecycle'])
        baseline_failures=created['lifecycle']['failures']
        previous_submissions=created['frames']['submitted_frames']
        if lifecycle:
            original_auto=command(['shell','settings','get','system','accelerometer_rotation']);original_rotation=command(['shell','settings','get','system','user_rotation'])
            lifecycle_samples=[]
            try:
                command(['shell','settings','put','system','accelerometer_rotation','0'])
                for i in range(10):
                    command(['shell','input','keyevent','KEYCODE_HOME']);time.sleep(.8);launch()
                    command(['shell','settings','put','system','user_rotation','1']);time.sleep(1.1)
                    command(['shell','settings','put','system','user_rotation','0']);time.sleep(1.1)
                    data=ready_sample('cycle-'+str(i+1));lifecycle_samples.append({'cycle':i+1,'lifecycle':data['lifecycle'],'pss_peak_sampled_bytes':data.get('memory_peak_sampled_pss_bytes'),'pss_latest_bytes':data.get('system_samples',[{}])[-1].get('pss_bytes')})
                    check('lifecycle-'+str(i+1),data['lifecycle']['failures']==baseline_failures and data['lifecycle']['live_native_windows']==1 and data['frames']['submitted_frames']>previous_submissions,data['lifecycle'])
                    previous_submissions=data['frames']['submitted_frames']
            finally:
                for name,value in [('accelerometer_rotation',original_auto),('user_rotation',original_rotation)]:
                    command(['shell','settings','delete' if value=='null' else 'put','system',name,*([] if value=='null' else [value])])
            (output/'lifecycle-summary.json').write_text(json.dumps(lifecycle_samples,indent=2)+'\n')
        click('Device loss');time.sleep(1.5);lost=snapshot('device-loss');check('loss-visible',lost['lifecycle']['failures']>baseline_failures and lost['benchmark_status']=='INVALID_INTERRUPTED',lost['lifecycle'])
        click('Recreate');time.sleep(2);recovered=ready_sample('loss-recovered');check('loss-recovery',recovered['status']=='READY' and recovered['lifecycle']['live_native_windows']==1,recovered['lifecycle'])
        for repeat in range(repeats):
            click('Reset');time.sleep(.5)
            command(['shell','input','swipe',int(w*.35),int(h*.7),int(w*.65),int(h*.72),300])
            for elapsed in range(0,336,30):
                print('Benchmark',repeat+1,'elapsed',min(elapsed,335),'s / 335 s',flush=True)
                time.sleep(min(30,335-elapsed) if elapsed<335 else 0)
                if elapsed+30>=335:break
            measured=snapshot('benchmark-'+str(repeat+1))
            check('benchmark-'+str(repeat+1),measured['benchmark_status']=='RECORDED_REQUIRES_DEVICE_REVIEW',{'cadence':measured['cadence'],'memory_peak_sampled_pss_bytes':measured.get('memory_peak_sampled_pss_bytes'),'resolution':measured['resolution']})
        pid=command(['shell','pidof',PACKAGE]).split()[0]
        (output/'app-logcat.txt').write_text(safe(command(['logcat','-d','--pid='+pid,'-t','120'])),encoding='utf-8')
        return 0
    except Exception as error:
        records.append({'id':'device-error','status':'FAIL','error':safe(str(error))});save();print('Device test failed; see saved diagnostics',flush=True);return 1

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--evidence-dir',type=Path,required=True);p.add_argument('--install',action='store_true');p.add_argument('--lifecycle',action='store_true');p.add_argument('--emulator',action='store_true');p.add_argument('--benchmark-repeats',type=int,choices=[0,1,2,3],default=0);a=p.parse_args();raise SystemExit(run(a.evidence_dir.resolve(),a.install,a.lifecycle,a.benchmark_repeats,a.emulator))
