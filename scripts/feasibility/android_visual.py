"""Build, verify, boot, install and open the POC for manual emulator viewing."""
import argparse
import datetime
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import uuid
import zipfile
from run import ROOT, sanitize

PACKAGE = 'org.exodus.genesisprobe'
AVD = 'Genesis_01A_API36'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reuse-apk', action='store_true', help='Verify and open the existing APK without rebuilding')
    args = parser.parse_args()
    if (ROOT / '.local/01a-security-hold.json').exists():
        raise RuntimeError('Android workflow hold is active; no build or installation performed.')
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    output = ROOT / '.local' / ('android-visual-' + stamp + '-' + uuid.uuid4().hex[:6])
    output.mkdir(parents=True)
    records = []
    serial = None

    def run(name, command, timeout=1200, capture=False):
        print('\n' + name, flush=True)
        try:
            result = subprocess.run(list(map(str, command)), cwd=ROOT, timeout=timeout,
                                    capture_output=capture, text=True, encoding='utf-8', errors='replace')
        except subprocess.TimeoutExpired:
            raise RuntimeError(name + ' timed out; no other device was selected.') from None
        row = {'stage': name, 'exit_code': result.returncode}
        if capture:
            text = sanitize(result.stdout + result.stderr)
            if serial:
                text = text.replace(serial, '<test-emulator>')
            row['output'] = text
            print(text, flush=True)
        records.append(row)
        (output / 'launch.json').write_text(json.dumps({'avd': AVD, 'automated_tests': False,
            'reuse_apk': args.reuse_apk, 'stages': records}, indent=2) + '\n', encoding='utf-8')
        if result.returncode:
            raise RuntimeError(name + ' failed with exit code ' + str(result.returncode))
        return result

    print('Genesis - Android interactive visual testing\nEvidence: ' + str(output), flush=True)
    print('Uses installed tools only. No SDK installation, driver changes or automated lifecycle tests.', flush=True)
    if not args.reuse_apk:
        for target in ('aarch64-linux-android', 'x86_64-linux-android'):
            run('[1/5] Build native library and debug APK: ' + target,
                [sys.executable, ROOT / 'scripts/feasibility/android_build.py', '--visual-build',
                 '--target', target, '--evidence-dir', output / 'build'])
    apk = ROOT / 'prototypes/rendering/android/app/build/outputs/apk/debug/app-debug.apk'
    with zipfile.ZipFile(apk) as archive:
        if 'lib/x86_64/libgenesis_android_probe.so' not in archive.namelist():
            raise RuntimeError('APK has no x86-64 library. Run again without --reuse-apk.')
    (output / 'apk.json').write_text(json.dumps({'sha256': hashlib.sha256(apk.read_bytes()).hexdigest(),
        'bytes': apk.stat().st_size}, indent=2) + '\n')
    run('[2/5] Verify APK signature, libraries and alignment',
        [sys.executable, ROOT / 'scripts/feasibility/android_verify.py', '--evidence-dir', output / 'verification'])
    run('[3/5] Start or reuse the test emulator and wait for Android boot',
        [sys.executable, ROOT / 'scripts/feasibility/android_emulator.py', '--start',
         '--evidence-dir', output / 'emulator'], timeout=360)
    adb = ROOT / '.local/android-sdk/platform-tools/adb.exe'
    devices = subprocess.run([str(adb), 'devices'], capture_output=True, text=True, check=True, timeout=20)
    selected = []
    for line in devices.stdout.splitlines():
        fields = line.split()
        if len(fields) != 2 or not fields[0].startswith('emulator-') or fields[1] != 'device':
            continue
        identity = subprocess.run([str(adb), '-s', fields[0], 'emu', 'avd', 'name'],
                                  capture_output=True, text=True, timeout=10)
        if identity.stdout.splitlines() and identity.stdout.splitlines()[0].strip() == AVD:
            selected.append(fields[0])
    if len(selected) != 1:
        raise RuntimeError('Exactly one ready ' + AVD + ' emulator is required. No physical phone selected.')
    serial = selected[0]
    prefix = [adb, '-s', serial]
    run('[4/5] Install/update this debug POC on the named emulator',
        [*prefix, 'install', '-r', apk], timeout=120, capture=True)
    run('Wake the emulator', [*prefix, 'shell', 'input', 'keyevent', 'KEYCODE_WAKEUP'], capture=True)
    run('Dismiss the emulator keyguard', [*prefix, 'shell', 'wm', 'dismiss-keyguard'], capture=True)
    run('Restart only the POC process', [*prefix, 'shell', 'am', 'force-stop', PACKAGE], capture=True)
    result = run('[5/5] Open the interactive scene',
        [*prefix, 'shell', 'am', 'start', '-W', '-n', PACKAGE + '/.MainActivity'], capture=True, timeout=60)
    if 'Error:' in result.stdout + result.stderr:
        raise RuntimeError('Android reported an activity launch error; see launch.json.')
    print('\nREADY: Use the emulator window for visual testing.\n'
          'Drag/pinch to move the camera; select mesh/pixel quality.\n'
          'Try Zero-size, Recreate and Device loss followed by Recreate.\n'
          'Save JSON exports app-private diagnostics. Emulator timings are not phone benchmarks.\n'
          'The emulator remains running when this launcher exits.', flush=True)
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, RuntimeError, subprocess.SubprocessError, zipfile.BadZipFile) as error:
        print('\nERROR: ' + sanitize(str(error)), file=sys.stderr, flush=True)
        raise SystemExit(1)
