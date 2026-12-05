# Standalone Android feasibility POC

5 December 2026: ARM64/x86-64 native libraries, debug APK packaging/lint/alignment and emulator rendering pass. Physical Android feasibility remains open. This disposable Java/JNI host is not React Native integration or a selected production stack.

The user also reports manually installing the APK on an Android phone via WhatsApp and successfully running it. This is a user-reported physical-device smoke result; device details, lifecycle stress and performance measurements have not been collected.

## Launch on the emulator

Open PowerShell and run:

```powershell
cd D:\Exodus\Exodus-Humanity
# Start the installed local emulator (no new download).
$launchEvidence = '.local/manual-emulator-' + (Get-Date -Format 'yyyyMMdd-HHmmss')
python scripts/feasibility/android_emulator.py --start --evidence-dir $launchEvidence
# Wait for the helper to report that the emulator is booted or already running.
# Install/update the built POC, then open it.
.\.local\android-sdk\platform-tools\adb.exe -e install -r .\prototypes\rendering\android\app\build\outputs\apk\debug\app-debug.apk
.\.local\android-sdk\platform-tools\adb.exe -e shell am start -W -n org.exodus.genesisprobe/.MainActivity
```

The helper starts or reuses `Genesis_01A_API36`. These ADB commands assume it is the only running emulator; `-e` selects the emulator even when a physical phone is connected. Installation should print `Success`. The APK must contain the x86-64 library for this emulator; build both targets below if the APK is missing or installation reports an ABI mismatch.

To reopen the installed app while the emulator is already running:

```powershell
cd D:\Exodus\Exodus-Humanity
.\.local\android-sdk\platform-tools\adb.exe -e shell am start -W -n org.exodus.genesisprobe/.MainActivity
```

To restart only the POC from a fresh process:

```powershell
.\.local\android-sdk\platform-tools\adb.exe -e shell am force-stop org.exodus.genesisprobe
.\.local\android-sdk\platform-tools\adb.exe -e shell am start -W -n org.exodus.genesisprobe/.MainActivity
```

## Rebuild and automated checks

APK: `app/build/outputs/apk/debug/app-debug.apk` (generated, ignored). From the repository root, if it needs rebuilding:

```powershell
python scripts/feasibility/android_build.py --evidence-dir .local/manual-build-arm64
python scripts/feasibility/android_build.py --target x86_64-linux-android --evidence-dir .local/manual-build-x64
python scripts/feasibility/android_verify.py --evidence-dir .local/manual-apk-verification
# Functional-only automation; leave the emulator untouched while it runs.
python scripts/feasibility/android_device.py --emulator --install --lifecycle --benchmark-repeats 0 --evidence-dir .local/manual-emulator-tests
```

Use unique evidence paths per attempt. The emulator helper uses existing WHPX; it does not enable Windows features or install drivers. To close the test emulator when it is the only running emulator:

```powershell
.\.local\android-sdk\platform-tools\adb.exe -e emu kill
```

Drag the scene to orbit, pinch to zoom, choose mesh quality and pixel scale. Reset starts a measurement; Save JSON writes app-private `files/last-run.json`; Copy JSON is an explicit user clipboard action. Recreate rebuilds the surface; Zero-size briefly suspends drawable submissions; Device loss is an injected error followed by explicit Recreate recovery. Eight bodies, seven illustrative orbit lines, seed 42. No scientific simulation is implemented here.

Rust owns the render thread and retained ANativeWindow. JNI sends bounded events, coalesces camera updates and polls diagnostics at about 1 Hz. Callback cadence, GPU submissions and displayed frames are distinct; displayed frames remain unknown. PSS is sampled process memory, not peak RSS. Emulator metrics do not qualify as mobile performance or thermal evidence.

Tools and archives are pinned in `toolchain.json`; Gradle dependency verification is checked in. Local SDK/caches/keys/generated libraries remain ignored. No antivirus exclusions or quarantine restores were made. The unrelated web dependency quarantine remains unresolved; Android continuation was explicitly authorized. See [current report](../../../docs/genesis/technical-research/01A_Android_Feasibility_Report.md) and [handoff](../../../docs/genesis/development-plan/handoffs/01A_Codex_Handoff.md).
