"""Pinned Windows Android tool setup. Dry-run unless --install --accept-sdk-licenses.

No elevation, drivers, emulator, Android Studio, global PATH or cloud changes.
"""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import time
import urllib.request
import zipfile
from run import ROOT, sanitize

ANDROID=ROOT/'prototypes/rendering/android'
LOCAL=ROOT/'.local'

def install(evidence):
    pins=json.loads((ANDROID/'toolchain.json').read_text())
    if (LOCAL/'01a-security-hold.json').exists():
        raise SystemExit('BLOCKED: unresolved user-reported antivirus alert; do not run Android setup until the flagged file/action is identified and the hold is explicitly resolved.')
    if os.name!='nt':raise SystemExit('BLOCKED: this installer pins Windows archives only')
    evidence.mkdir(parents=True,exist_ok=True)
    previous=evidence/'installation.json'
    records=json.loads(previous.read_text())['steps'] if previous.exists() else []
    sdk=LOCAL/'android-sdk';downloads=LOCAL/'downloads';downloads.mkdir(parents=True,exist_ok=True)
    env=os.environ.copy();env.update({'ANDROID_HOME':str(sdk),'ANDROID_SDK_ROOT':str(sdk),'GRADLE_USER_HOME':str(LOCAL/'gradle-home'),'RUSTUP_TOOLCHAIN':'stable'})
    env['JAVA_TOOL_OPTIONS']='-Djavax.net.ssl.trustStoreType=Windows-ROOT -Djavax.net.ssl.trustStore=NONE'
    initial_free=shutil.disk_usage(ROOT).free
    def save():
        (evidence/'installation.json').write_text(json.dumps({'date':'2026-12-05','permissions':'user approved <=3GB downloads / <=8GB disk, local tools and SDK licenses; device POC install/run and sanitized diagnostics also approved','pins':pins,'initial_free_bytes':initial_free,'current_free_bytes':shutil.disk_usage(ROOT).free,'steps':records},indent=2)+'\n',encoding='utf-8')
    def command(name,args,cwd=ROOT,input_text=None,timeout=900):
        start=time.monotonic();print(name,flush=True)
        p=subprocess.run([str(x) for x in args],cwd=cwd,env=env,input=input_text,text=True,encoding='utf-8',errors='replace',capture_output=True,timeout=timeout)
        records.append({'id':name,'command':sanitize(subprocess.list2cmdline([str(x) for x in args])),'exit_code':p.returncode,'elapsed_s':time.monotonic()-start,'output':sanitize(p.stdout+p.stderr)})
        save()
        if p.returncode:raise RuntimeError(f'{name} failed; inspect installation.json')
        return p.stdout
    def download(url,destination,algorithm,expected):
        if destination.exists() and hashlib.file_digest(destination.open('rb'),algorithm).hexdigest()==expected:return
        print('Downloading '+destination.name,flush=True)
        with urllib.request.urlopen(url,timeout=90) as response, destination.open('wb') as output:
            shutil.copyfileobj(response,output,1024*1024)
        actual=hashlib.file_digest(destination.open('rb'),algorithm).hexdigest()
        records.append({'id':'download-'+destination.name,'source':url,'size_bytes':destination.stat().st_size,'algorithm':algorithm,'expected':expected,'observed':actual,'status':'PASS' if actual==expected else 'FAIL'});save()
        if actual!=expected:raise RuntimeError('Download checksum mismatch')
    def extract(archive,destination):
        base=destination.resolve();base.mkdir(parents=True,exist_ok=True)
        with zipfile.ZipFile(archive) as z:
            for entry in z.infolist():
                target=(base/entry.filename).resolve()
                if target!=base and base not in target.parents:raise RuntimeError('Unsafe archive path')
            z.extractall(base)
    try:
        cli=next(p for p in pins['packages'] if p['path']=='cmdline-tools;24.0')
        cli_zip=downloads/'android-cli-24.0.zip'
        download(cli['url'],cli_zip,cli['checksum_type'],cli['checksum'])
        cli_dir=sdk/'cmdline-tools/24.0'
        if not (cli_dir/'bin/sdkmanager.bat').exists():
            stage=LOCAL/'android-cli-extract';extract(cli_zip,stage)
            cli_dir.parent.mkdir(parents=True,exist_ok=True);shutil.move(str(stage/'cmdline-tools'),str(cli_dir))
        # CLI24's legacy sdkmanager wrapper split semicolon package names and
        # returned 0 for missing packages. Use documented slash paths directly.
        manager=cli_dir/'bin/android.exe'
        packages=[p['path'].replace(';','/') for p in pins['packages'] if not p['path'].startswith('cmdline-tools;')]
        command('sdk-install',[manager,'--no-metrics','--sdk='+str(sdk),'sdk','install',*packages],input_text='y\n'*50)
        command('sdk-inventory',[manager,'--no-metrics','--sdk='+str(sdk),'sdk','list'])
        required=[sdk/'platforms/android-36/android.jar',sdk/'build-tools/36.0.0/zipalign.exe',sdk/'platform-tools/adb.exe',sdk/'ndk'/pins['ndk']/'toolchains/llvm/prebuilt/windows-x86_64/bin/clang.exe']
        missing=[str(p.relative_to(sdk)) for p in required if not p.is_file()]
        records.append({'id':'sdk-required-files','status':'FAIL' if missing else 'PASS','missing':missing});save()
        if missing:raise RuntimeError('SDK installer returned but required files are absent: '+', '.join(missing))
        version=subprocess.check_output(['rustc','+stable','--version'],text=True)
        if not version.startswith('rustc '+pins['rust']+' '):raise RuntimeError('Existing stable alias differs from pinned Rust; no automatic upgrade')
        command('rust-android-target',['rustup','target','add',pins['target'],'--toolchain','stable'])
        gradle_zip=downloads/'gradle-8.13-bin.zip'
        download('https://services.gradle.org/distributions/gradle-8.13-bin.zip',gradle_zip,'sha256',pins['gradle_sha256'])
        if not (LOCAL/'gradle-8.13/bin/gradle.bat').exists():extract(gradle_zip,LOCAL)
        bootstrap=LOCAL/'wrapper-bootstrap';bootstrap.mkdir(exist_ok=True);(bootstrap/'settings.gradle').write_text("rootProject.name='wrapper-bootstrap'\n")
        command('wrapper-generation',[LOCAL/'gradle-8.13/bin/gradle.bat','--no-daemon','wrapper','--gradle-version','8.13','--distribution-type','bin','--gradle-distribution-sha256-sum',pins['gradle_sha256']],cwd=bootstrap)
        for relative in ['gradlew','gradlew.bat','gradle/wrapper/gradle-wrapper.jar','gradle/wrapper/gradle-wrapper.properties']:
            dest=ANDROID/relative;dest.parent.mkdir(parents=True,exist_ok=True)
            if not dest.exists():shutil.copyfile(bootstrap/relative,dest)
        with (ANDROID/'local.properties').open('w',encoding='utf-8',newline='\n') as properties:
            properties.write('sdk.dir='+sdk.as_posix().replace(':','\\:')+'\n')
        command('gradle-version',[ANDROID/'gradlew.bat','--version'],cwd=ANDROID)
        command('adb-version',[sdk/'platform-tools/adb.exe','version'])
        records.append({'id':'installed-disk-growth','bytes':initial_free-shutil.disk_usage(ROOT).free,'note':'Includes concurrent project builds/cache changes; upper bound, not isolated package footprint'});save()
        print('Android setup complete',flush=True)
    except Exception as error:
        records.append({'id':'setup-error','status':'FAIL','error':sanitize(str(error))});save();raise

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--install',action='store_true');parser.add_argument('--accept-sdk-licenses',action='store_true');parser.add_argument('--evidence-dir',type=Path,required=True);a=parser.parse_args()
    if not a.install:print('DRY RUN: CLI24, API36, build-tools36, NDK30, platform-tools37.0.3, Gradle8.13, Rust ARM64 target; ~1.0GB Android archives plus build dependencies; requires explicit license approval.')
    elif not a.accept_sdk_licenses:raise SystemExit('Required: --accept-sdk-licenses after explicit user approval')
    else:install(a.evidence_dir.resolve())
