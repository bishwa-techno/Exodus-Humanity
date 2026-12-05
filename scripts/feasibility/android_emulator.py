"""Explicitly approved local emulator setup/start; no Windows/driver changes.

No performance claims. All AVD data remains under repo .local, not user AVDs.
"""
import argparse
import datetime
import json
import os
from pathlib import Path
import subprocess
import time
from run import ROOT,sanitize

NAME='Genesis_01A_API36'

def main(output,install,start):
    if (ROOT/'.local/01a-security-hold.json').exists():raise SystemExit('BLOCKED: Android execution hold')
    output.mkdir(parents=True,exist_ok=True);local=ROOT/'.local';sdk=local/'android-sdk'
    env=os.environ.copy();env.update({'ANDROID_HOME':str(sdk),'ANDROID_SDK_ROOT':str(sdk),'ANDROID_AVD_HOME':str(local/'avd'),'ANDROID_EMULATOR_HOME':str(local/'emulator-home'),'ANDROID_USER_HOME':str(local/'android-user'),'JAVA_TOOL_OPTIONS':'-Djavax.net.ssl.trustStoreType=Windows-ROOT -Djavax.net.ssl.trustStore=NONE'})
    rows=[]
    for folder in ['emulator-home','android-user','avd']:(local/folder).mkdir(parents=True,exist_ok=True)
    def save():
        (output/'emulator-setup.json').write_text(json.dumps({'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'User-approved emulator functional testing only; <=3GB extra downloads, <=12GB disk; no driver/Windows-feature/AV changes','commands':rows},indent=2)+'\n')
    def command(name,args,timeout=1200):
        print(name,flush=True);p=subprocess.run(list(map(str,args)),env=env,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=timeout)
        rows.append({'id':name,'command':sanitize(subprocess.list2cmdline(list(map(str,args)))),'exit_code':p.returncode,'output':sanitize(p.stdout+p.stderr)});save();return p
    if install:
        manager=sdk/'cmdline-tools/24.0/bin/android.exe'
        p=command('emulator-packages',[manager,'--no-metrics','--sdk='+str(sdk),'sdk','install','emulator','system-images/android-36/google_apis/x86_64'])
        if p.returncode:return 1
        p=command('rust-x86_64-target',['rustup','target','add','x86_64-linux-android','--toolchain','stable'])
        if p.returncode:return 1
    emulator=sdk/'emulator/emulator.exe';image=sdk/'system-images/android-36/google_apis/x86_64'
    if not emulator.exists() or not (image/'system.img').exists():print('BLOCKED: emulator/image not installed');return 2
    avd=local/'avd'/(NAME+'.avd');avd.mkdir(parents=True,exist_ok=True)
    config={'AvdId':NAME,'avd.ini.encoding':'UTF-8','avd.ini.displayname':'Genesis 01A functional only','abi.type':'x86_64','hw.cpu.arch':'x86_64','hw.cpu.ncore':'2','hw.ramSize':'2048','hw.gpu.enabled':'yes','hw.gpu.mode':'host','hw.lcd.width':'1080','hw.lcd.height':'1920','hw.lcd.density':'420','hw.keyboard':'yes','image.sysdir.1':image.as_posix()+'/','tag.id':'google_apis','tag.display':'Google APIs','disk.dataPartition.size':'2G','fastboot.forceColdBoot':'yes','showDeviceFrame':'no','PlayStore.enabled':'false'}
    if not (avd/'config.ini').exists():(avd/'config.ini').write_text(''.join(f'{k}={v}\n' for k,v in config.items()))
    (local/'avd'/(NAME+'.ini')).write_text('avd.ini.encoding=UTF-8\npath='+avd.as_posix()+'\ntarget=android-36\n')
    acceleration=command('acceleration-check',[emulator,'-accel-check'],timeout=30)
    if acceleration.returncode:
        print('BLOCKED: acceleration unavailable; no driver or Windows feature changed');return 2
    if start:
        adb=sdk/'platform-tools/adb.exe'
        def test_devices():
            devices=subprocess.run([str(adb),'devices'],capture_output=True,text=True,timeout=10)
            selected=[]
            for line in devices.stdout.splitlines():
                fields=line.split()
                if len(fields)!=2 or not fields[0].startswith('emulator-') or fields[1]!='device':continue
                identity=subprocess.run([str(adb),'-s',fields[0],'emu','avd','name'],capture_output=True,text=True,timeout=10)
                if identity.stdout.splitlines() and identity.stdout.splitlines()[0].strip()==NAME:selected.append(fields[0])
            return selected
        existing=test_devices()
        if existing:
            boot=subprocess.run([str(adb),'-s',existing[0],'shell','getprop','sys.boot_completed'],capture_output=True,text=True,timeout=10)
            if len(existing)==1 and boot.stdout.strip()=='1':
                rows.append({'id':'reuse-running-avd','status':'PASS','avd':NAME,'performance_evidence':False});save();print('Test emulator already running; reused without launching another instance',flush=True);return 0
            print('BLOCKED: test emulator is already starting or ambiguous');return 2
        log=(local/'01a-emulator.log').open('wb')
        args=[str(emulator),'-avd',NAME,'-gpu','host','-no-snapshot','-no-audio','-no-boot-anim','-camera-back','none','-camera-front','none']
        process=subprocess.Popen(args,env=env,stdout=log,stderr=subprocess.STDOUT,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
        (local/'01a-emulator-process.json').write_text(json.dumps({'pid':process.pid,'avd':NAME}))
        rows.append({'id':'emulator-launch','command':sanitize(subprocess.list2cmdline(args)),'status':'STARTED','note':'Interactive emulator window requested by user; no no-sandbox or security-disabling flags.'});save()
        adb=sdk/'platform-tools/adb.exe';begin=time.monotonic();reported=0
        while time.monotonic()-begin<300:
            if process.poll() is not None:print('Emulator exited; inspect .local/01a-emulator.log');return 1
            ready=test_devices()
            if len(ready)==1:
                p=subprocess.run([str(adb),'-s',ready[0],'shell','getprop','sys.boot_completed'],capture_output=True,text=True,timeout=10)
                if p.stdout.strip()=='1':
                    rows.append({'id':'boot','status':'PASS','elapsed_s':time.monotonic()-begin,'performance_evidence':False});save();print('Emulator booted; functional tests may run',flush=True);return 0
            elapsed=int(time.monotonic()-begin)
            if elapsed//30>reported:reported=elapsed//30;print('Emulator boot wait',elapsed,'s',flush=True)
            time.sleep(2)
        rows.append({'id':'boot','status':'FAIL','reason':'timeout 300s'});save();return 1
    return 0

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--install',action='store_true');p.add_argument('--start',action='store_true');p.add_argument('--evidence-dir',type=Path,required=True);a=p.parse_args()
    if not a.install and not a.start:print('Dry run: emulator/API36 x86_64 image, Rust target, local AVD; explicit --install / --start required')
    else:raise SystemExit(main(a.evidence_dir.resolve(),a.install,a.start))
