"""Build/check the isolated Android probe with installed pinned tools.

--bootstrap-locks explicitly writes initial Gradle dependency verification/lock data.
"""
import argparse
import datetime
import json
import os
from pathlib import Path
import shutil
import subprocess
import time
from run import ROOT,sanitize

def build(evidence,bootstrap,target,visual=False):
    android=ROOT/'prototypes/rendering/android';native=android/'native';local=ROOT/'.local'
    if (local/'01a-security-hold.json').exists():
        raise SystemExit('BLOCKED: unresolved user-reported antivirus alert; Android builds and device installation are on hold.')
    pins=json.loads((android/'toolchain.json').read_text());pins['target']=target;sdk=local/'android-sdk'
    ndk=sdk/'ndk'/pins['ndk']/'toolchains/llvm/prebuilt/windows-x86_64/bin'
    env=os.environ.copy();env.update({'ANDROID_HOME':str(sdk),'ANDROID_SDK_ROOT':str(sdk),'GRADLE_USER_HOME':str(local/'gradle-home'),'RUSTUP_TOOLCHAIN':'stable','CARGO_TARGET_DIR':str(local/'target-android'),'CARGO_TARGET_AARCH64_LINUX_ANDROID_LINKER':str(ndk/'aarch64-linux-android26-clang.cmd'),'CARGO_TARGET_AARCH64_LINUX_ANDROID_AR':str(ndk/'llvm-ar.exe'),'CARGO_TARGET_AARCH64_LINUX_ANDROID_RUSTFLAGS':'-C link-arg=-Wl,-z,max-page-size=16384','JAVA_TOOL_OPTIONS':'-Djavax.net.ssl.trustStoreType=Windows-ROOT -Djavax.net.ssl.trustStore=NONE'})
    env.update({'CARGO_TARGET_X86_64_LINUX_ANDROID_LINKER':str(ndk/'x86_64-linux-android26-clang.cmd'),'CARGO_TARGET_X86_64_LINUX_ANDROID_AR':str(ndk/'llvm-ar.exe'),'CARGO_TARGET_X86_64_LINUX_ANDROID_RUSTFLAGS':'-C link-arg=-Wl,-z,max-page-size=16384'})
    records=[];evidence.mkdir(parents=True,exist_ok=True)
    name='android-build-'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')+'.json'
    def cmd(test,args,cwd,timeout=600):
        start=time.monotonic()
        try:
            p=subprocess.run([str(x) for x in args],cwd=cwd,env=env,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=timeout)
            code=p.returncode;output=p.stdout+p.stderr;status='PASS' if code==0 else 'FAIL'
        except FileNotFoundError as e:code=None;output=str(e);status='BLOCKED'
        except subprocess.TimeoutExpired:code=None;output=f'timeout after {timeout}s';status='FAIL'
        records.append({'id':test,'command':sanitize(subprocess.list2cmdline([str(x) for x in args])),'status':status,'exit_code':code,'elapsed_s':time.monotonic()-start,'output':sanitize(output)})
        (evidence/name).write_text(json.dumps({'run_id':evidence.parent.name,'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'checks':records},indent=2)+'\n',encoding='utf-8');print(test,status,flush=True)
        return status=='PASS'
    missing=[p for p in [ndk/'clang.exe',ndk/'aarch64-linux-android26-clang.cmd',sdk/'platforms/android-36/android.jar',sdk/'build-tools/36.0.0/zipalign.exe',android/'gradlew.bat'] if not p.is_file()]
    if missing:
        (evidence/name).write_text(json.dumps({'run_id':evidence.parent.name,'checks':[{'id':'android-prerequisites','status':'BLOCKED','missing':[sanitize(str(p)) for p in missing]}]},indent=2)+'\n')
        print('Android prerequisites BLOCKED; inspect saved missing-file list');return 2
    if not visual and not cmd('android-fmt',['cargo','+stable','fmt','--check'],native):return 1
    passed=True
    label='arm64' if target=='aarch64-linux-android' else 'x86_64'
    for test,args in [('android-host-tests',['test','--locked']),('android-host-clippy',['clippy','--locked','--all-targets','--','-D','warnings']),('android-'+label+'-clippy',['clippy','--locked','--lib','--target',pins['target'],'--','-D','warnings']),('android-'+label+'-release',['build','--locked','--release','--lib','--target',pins['target']])]:
        if visual and test!='android-'+label+'-release':continue
        passed=cmd(test,['cargo','+stable',*args],native) and passed
    if not passed:return 1
    binary=local/'target-android'/pins['target']/'release/libgenesis_android_probe.so'
    abi='arm64-v8a' if target=='aarch64-linux-android' else 'x86_64'
    destination=android/'app/src/main/jniLibs'/abi/'libgenesis_android_probe.so';destination.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(binary,destination)
    key=local/'android-debug.keystore'
    if not key.exists():
        properties=subprocess.run(['java','-XshowSettings:properties','-version'],capture_output=True,text=True,env=env,timeout=20)
        java_home=next((line.split('=',1)[1].strip() for line in properties.stderr.splitlines() if line.strip().startswith('java.home =')),None)
        keytool=Path(java_home)/'bin/keytool.exe' if java_home else Path('keytool')
        if not cmd('local-debug-key',[keytool,'-genkeypair','-keystore',key,'-storepass','android','-keypass','android','-alias','androiddebugkey','-keyalg','RSA','-keysize','2048','-validity','3650','-dname','CN=Android Debug,O=Exodus,C=US'],android):return 1
    gradle=[android/'gradlew.bat','--no-daemon','--console=plain']
    if bootstrap:gradle+=['--write-locks','--write-verification-metadata','sha256']
    tasks=[':app:assembleDebug'] if visual else [':app:assembleDebug',':app:lintDebug']
    if not cmd('android-apk-build' if visual else 'android-apk-and-lint',[*gradle,*tasks],android,timeout=900):return 1
    apk=android/'app/build/outputs/apk/debug/app-debug.apk'
    checks=[('apk-zipalign16k',[sdk/'build-tools/36.0.0/zipalign.exe','-c','-P','16','4',apk]),('apk-signature',[sdk/'build-tools/36.0.0/apksigner.bat','verify','--verbose',apk]),('native-load-segments',[ndk/'llvm-readelf.exe','-l',binary]),('native-needed-libraries',[ndk/'llvm-readelf.exe','-d',binary])]
    for test,args in checks:passed=cmd(test,args,android) and passed
    return 0 if passed else 1

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--evidence-dir',type=Path,required=True);p.add_argument('--bootstrap-locks',action='store_true');p.add_argument('--visual-build',action='store_true',help='Build/package for interactive use; skip fmt, clippy, tests and lint');p.add_argument('--target',choices=['aarch64-linux-android','x86_64-linux-android'],default='aarch64-linux-android');a=p.parse_args();raise SystemExit(build(a.evidence_dir.resolve(),a.bootstrap_locks,a.target,a.visual_build))
