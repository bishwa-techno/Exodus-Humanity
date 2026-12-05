"""Verify the already-built debug APK without rebuilding or installing it."""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import struct
import subprocess
from run import ROOT,sanitize

def verify(output):
    if (ROOT/'.local/01a-security-hold.json').exists():raise SystemExit('BLOCKED: Android execution hold is active')
    app=ROOT/'prototypes/rendering/android';sdk=ROOT/'.local/android-sdk';pins=json.loads((app/'toolchain.json').read_text())
    apk=app/'app/build/outputs/apk/debug/app-debug.apk';lib=app/'app/src/main/jniLibs/arm64-v8a/libgenesis_android_probe.so'
    if not apk.is_file() or not lib.is_file():raise SystemExit('BLOCKED: build the APK and ARM64 library first')
    ndk=sdk/'ndk'/pins['ndk']/'toolchains/llvm/prebuilt/windows-x86_64/bin';rows=[]
    env=os.environ.copy();env['JAVA_TOOL_OPTIONS']='-Djavax.net.ssl.trustStoreType=Windows-ROOT -Djavax.net.ssl.trustStore=NONE'
    commands=[('apk-zipalign16k',[sdk/'build-tools/36.0.0/zipalign.exe','-c','-P','16','4',apk]),('apk-signature',[sdk/'build-tools/36.0.0/apksigner.bat','verify','--verbose',apk]),('apk-badging',[sdk/'build-tools/36.0.0/aapt2.exe','dump','badging',apk]),('elf-needed',[ndk/'llvm-readelf.exe','-d',lib])]
    for name,args in commands:
        p=subprocess.run(list(map(str,args)),cwd=app,env=env,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=60)
        rows.append({'id':name,'status':'PASS' if p.returncode==0 else 'FAIL','exit_code':p.returncode,'command':sanitize(subprocess.list2cmdline(list(map(str,args)))),'output':sanitize(p.stdout+p.stderr)})
        print(name,rows[-1]['status'],flush=True)
    hashes={}
    for native in sorted((app/'app/src/main/jniLibs').glob('*/libgenesis_android_probe.so')):
        data=native.read_bytes();phoff=struct.unpack_from('<Q',data,32)[0];stride,count=struct.unpack_from('<HH',data,54)
        alignments=[struct.unpack_from('<Q',data,phoff+i*stride+48)[0] for i in range(count) if struct.unpack_from('<I',data,phoff+i*stride)[0]==1]
        rows.append({'id':'elf-load-alignments-16k-'+native.parent.name,'status':'PASS' if alignments and all(a>=16384 for a in alignments) else 'FAIL','alignments':alignments})
        hashes[native.parent.name]=hashlib.sha256(data).hexdigest()
    result={'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'apk_sha256':hashlib.sha256(apk.read_bytes()).hexdigest(),'apk_bytes':apk.stat().st_size,'native_lib_sha256':hashes,'checks':rows}
    output.mkdir(parents=True,exist_ok=True);(output/'apk-verification.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    for source,destination in [('01a-lint-rerun.log','lint-fresh.log'),('01a-final-apk.log','final-apk-build.log')]:
        path=ROOT/'.local'/source
        if path.exists():
            raw=path.read_bytes();text=raw.decode('utf-16') if raw.startswith((b'\xff\xfe',b'\xfe\xff')) else raw.decode('utf-8','replace')
            (output/destination).write_text(sanitize(text),encoding='utf-8')
    return 0 if all(row['status']=='PASS' for row in rows) else 1

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--evidence-dir',type=Path,required=True);a=p.parse_args();raise SystemExit(verify(a.evidence_dir.resolve()))
