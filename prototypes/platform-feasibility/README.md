# Disposable platform/runtime feasibility

`Prompt_00_Platform_Feasibility.md` is the supplied prompt and remains unchanged. `science/` contains a tiny headless Rust JSON worker and independent SciPy reference. `host/` is a loopback-only ASP.NET Core process-boundary smoke; it is not a production API. Source under root `src/` remains untouched.

Run from root: `python scripts/feasibility/run.py --suite science`, then `--suite host`. Setup and full command evidence are in `docs/genesis/technical-research/00_Environment_Setup.md` and `evidence/`.

## Visual testing commands

Use PowerShell. These are illustrative rendering POCs; the science/host fixtures above are headless. Start from the repository root:

The science fixture now has separate environment shortcuts: `scripts\feasibility\science\science-wsl.bat run` and `scripts\feasibility\science\science-docker.bat run`. Replace `run` with `doctor`, `status`, `test --suite all`, `logs` or `stop` as needed. Double-click either shortcut to launch its default environment and retain the endpoint on screen. These share the existing lifecycle controller; they do not start a visual scene. See the [science launcher runbook](../../scripts/feasibility/science/README.md). For a visual scene now, use `scripts\feasibility\browser-visual.bat` below; it is independent of the science APIs.

```powershell
cd D:\Exodus\Exodus-Humanity
```

### Local Windows native window

```powershell
cd D:\Exodus\Exodus-Humanity
$env:CARGO_TARGET_DIR = "$PWD\.local\target-rendering"
# Build and open the interactive scene.
cargo +stable run --manifest-path prototypes/rendering/core/Cargo.toml --release --locked --bin desktop
# Alternatively, reopen the already built executable.
.\.local\target-rendering\release\desktop.exe
```

Left-drag to orbit, use the wheel to zoom, and close the window to stop. For a short visual smoke test that exits after 60 submitted frames:

```powershell
cargo +stable run --manifest-path prototypes/rendering/core/Cargo.toml --release --locked --bin desktop -- --smoke
```

### Local browser: JS WebGPU and Rust/WASM

For the complete interactive visual-testing sequence, double-click **`scripts/feasibility/browser-visual.bat`**. It prepares an isolated Vite/React runtime on first use, rebuilds the current Rust/WASM and browser scenes, starts a loopback server on an available port, and opens a maximized Chrome window (or the default browser) with buttons for both scenes. No automated tests run. Keep the console open; Ctrl+C stops the server. You can also use the selection screen's Stop visual server button or double-click `scripts/feasibility/browser-stop.bat` from another window.

The first launch needs registry access for the existing pinned Vite/React packages. TypeScript and Playwright are excluded; nothing is restored from quarantine and antivirus settings are unchanged. Later launches reuse the runtime and rebuild current source. This visual build does not run TypeScript typechecking. Generated tools and output stay under `.local/browser-visual/`.

Double-click the mode-specific files to carry out the same full sequence and open that scene directly, or run from PowerShell:

```powershell
cd D:\Exodus\Exodus-Humanity
# Entire sequence, followed by a visual screen with both choices.
.\scripts\feasibility\browser-visual.bat
# Stop registered visual servers from another console.
.\scripts\feasibility\browser-stop.bat
# Entire sequence, opening the selected scene directly.
.\scripts\feasibility\browser-js.bat
.\scripts\feasibility\browser-wasm.bat
# Dependency-free scene/frame-counter unit tests.
.\scripts\feasibility\browser-unit-tests.bat
# Typecheck, unit tests, build and automated Chrome visual checks for both modes.
.\scripts\feasibility\browser-tests.bat
```

Each visual launcher finds the repository independently of the current folder, builds both scenes and chooses an available port. The browser opens only after a successful build and server startup. If a stage fails, its error stays visible. Stop a visual session with Ctrl+C before rebuilding the same output in another session. The separate automated/unit launchers accept `--no-pause`; automated evidence goes into a unique `.local/browser-tests-*` directory.

The manual development-server commands below and the full automated browser suite still use the original frontend environment, which is missing dependencies after the TypeScript quarantine. The new interactive launchers above work independently of that environment. Do not restore quarantine or add exclusions to run these checks.

Regenerate Rust/WASM bindings if necessary, using existing tools without downloading a new wasm-bindgen helper:

```powershell
cd D:\Exodus\Exodus-Humanity\prototypes\rendering\core
$env:RUSTUP_TOOLCHAIN = 'stable'
$env:CARGO_TARGET_DIR = "$PWD\..\..\..\.local\target-wasm"
wasm-pack build --mode no-install --target web --release --no-opt --out-dir ../web/src/wasm -- --locked
```

Start the browser POC in a dedicated terminal:

```powershell
cd D:\Exodus\Exodus-Humanity\prototypes\rendering\web
npm run dev -- --port 5173 --strictPort
```

Leave it running. In another PowerShell terminal, open either mode:

```powershell
# Independent JS WebGPU scene.
Start-Process 'http://127.0.0.1:5173/'
# Shared Rust/wgpu scene compiled to WebAssembly.
Start-Process 'http://127.0.0.1:5173/?mode=wasm'
```

Use the scene's camera/quality controls and JSON export. Stop the server with Ctrl+C. WebGPU support is required; missing tools/GPU support produce a failure, with no automatic WebGL/CPU fallback.

### iPhone/iPad Safari, home-screen PWA and Expo Go (01D)

This is an independent physical-host feasibility gate, not an iOS simulator/native Metal proof. See the [01D device checklist](../../docs/genesis/technical-research/01D_Device_Test_Checklist.md), [report](../../docs/genesis/technical-research/01D_iOS_Feasibility_Report.md) and [iOS web probe README](../rendering/ios-web/README.md).

```powershell
cd D:\Exodus\Exodus-Humanity
# Build the current JS/WASM + separate PWA package; starts no LAN service.
.\scripts\feasibility\ios-web.bat --prepare
# Only after specific private-network/certificate approval; use the laptop's IP.
$pcLanIp = Read-Host 'PC private Wi-Fi IPv4'
.\scripts\feasibility\ios-web.bat --serve --bind $pcLanIp --port 8443 --allow-lan --cert .local/ios-certificates/server.pem --key .local/ios-certificates/server.key --ca .local/ios-certificates/ca.pem --minutes 30
# From another terminal: graceful stop of this recorded iOS server only.
.\scripts\feasibility\ios-web-stop.bat
```

The server prints a private HTTPS URL; copy it to Safari on each device. It serves only built assets, never repo roots/keys, and auto-expires. Device localhost is not the laptop. The approved three-day CA/public profile setup is documented in the probe README; only the public `.cer` leaves the PC. Installing a profile and enabling full SSL trust are separate. If Safari says Not Secure or warns about a certificate, stop and diagnose it; do not bypass warnings. No automatic trust, firewall, antivirus or tunnel changes.

Test Safari JS and actual Rust/WASM separately, then the explicit `/pwa/` home-screen route with scoped offline-cache/update controls. Use reset, diagnostics and fresh JSON export; keep each host/device/mode separate. No offline authoritative scientific evolution.

Expo Go SDK58 testing uses the separately approved Metro LAN8081 terminal/QR and the [minimal native-controls/WebView probe](../rendering/expo/README.md):

```powershell
.\scripts\feasibility\expo-visual.bat
```

User handles any matching existing Expo account sign-in. Enter the approved HTTPS renderer origin inside the native probe. No tunnel, cloud job, signing/native Rust build or paid account is started. Ctrl+C in its dedicated terminal stops Metro. An iOS JS export is not physical WebView rendering; see the test matrix for open gates.

### Android emulator: start, install and launch

Double-click **`scripts/feasibility/android-visual.bat`** for the entire interactive sequence: build current ARM64/x86-64 native libraries and the debug APK, verify packaging/signature/alignment, start or reuse `Genesis_01A_API36`, wait for boot, install the app and open its scene in the emulator window. This mode skips automated tests, clippy and lint; the separate full-check commands below remain available.

```powershell
cd D:\Exodus\Exodus-Humanity
# Complete build-to-screen sequence.
.\scripts\feasibility\android-visual.bat
# Faster repeat viewing: verify/install/open the existing APK without rebuilding.
.\scripts\feasibility\android-visual.bat --reuse-apk
```

Uses the existing SDK/NDK/JDK/Gradle/Rust tools and emulator image. No SDK installation, driver changes or physical-phone selection. Build dependencies may need registry access if absent from caches. Each run saves results under a unique `.local/android-visual-*` directory. Failures stop the sequence and stay visible. After success, use the emulator directly; closing the launcher console leaves it running.

Drag/pinch the camera, change quality/pixel scale, rotate or background/resume, and try **Zero-size**, **Recreate**, and **Device loss** followed by **Recreate**. These are manual visual observations, not physical-phone performance measurements.

For individual manual stages instead of the complete launcher:

```powershell
cd D:\Exodus\Exodus-Humanity
$testStamp = Get-Date -Format 'yyyyMMdd-HHmmss'
# Start or reuse the installed Genesis_01A_API36 AVD.
python scripts/feasibility/android_emulator.py --start --evidence-dir ".local/manual-emulator-$testStamp"
# Continue after the helper reports booted/already running.
.\.local\android-sdk\platform-tools\adb.exe -e install -r .\prototypes\rendering\android\app\build\outputs\apk\debug\app-debug.apk
.\.local\android-sdk\platform-tools\adb.exe -e shell am start -W -n org.exodus.genesisprobe/.MainActivity
```

The `-e` commands require this to be the only running emulator; a connected physical phone is not selected. Installation should print `Success`. If the APK is missing or lacks the emulator's x86-64 library, build both targets below first.

To reopen, restart only the POC, or close the test emulator:

```powershell
# Reopen the installed app.
.\.local\android-sdk\platform-tools\adb.exe -e shell am start -W -n org.exodus.genesisprobe/.MainActivity
# Fresh process restart.
.\.local\android-sdk\platform-tools\adb.exe -e shell am force-stop org.exodus.genesisprobe
.\.local\android-sdk\platform-tools\adb.exe -e shell am start -W -n org.exodus.genesisprobe/.MainActivity
# Close the emulator when finished (only the test emulator should be running).
.\.local\android-sdk\platform-tools\adb.exe -e emu kill
```

### Android physical phone

The user reports successful manual installation and launch after transferring the APK through WhatsApp. Tap **Genesis Feasibility** on the phone to reopen it; manual viewing does not require USB debugging. The generated APK is:

```text
D:\Exodus\Exodus-Humanity\prototypes\rendering\android\app\build\outputs\apk\debug\app-debug.apk
```

For optional USB installation/launch, unlock the phone, enable USB debugging and accept its authorization prompt. These commands require exactly one ready USB device; `-d` selects the phone rather than an emulator:

```powershell
cd D:\Exodus\Exodus-Humanity
# Local inventory; keep device serials out of shared evidence.
.\.local\android-sdk\platform-tools\adb.exe devices
.\.local\android-sdk\platform-tools\adb.exe -d install -r .\prototypes\rendering\android\app\build\outputs\apk\debug\app-debug.apk
.\.local\android-sdk\platform-tools\adb.exe -d shell am start -W -n org.exodus.genesisprobe/.MainActivity
```

If no authorized USB device appears, continue manual viewing. These commands do not install drivers. After tapping **Save JSON**, copy the phone's private diagnostic export locally, preserving UTF-8 bytes:

```powershell
python -c "import pathlib,subprocess; p=pathlib.Path('.local/manual-phone-metrics.json'); p.parent.mkdir(exist_ok=True); p.write_bytes(subprocess.check_output(['.local/android-sdk/platform-tools/adb.exe','-d','exec-out','run-as','org.exodus.genesisprobe','cat','files/last-run.json']))"
```

For emulator export, replace `'-d'` with `'-e'` and choose a different output filename. Each export overwrites the named local file; keep separate filenames for separate measurements.

### Android rebuild and functional automation

From the repository root, build both ABI libraries into the debug APK and verify packaging:

```powershell
cd D:\Exodus\Exodus-Humanity
$testStamp = Get-Date -Format 'yyyyMMdd-HHmmss'
python scripts/feasibility/android_build.py --evidence-dir ".local/manual-build-arm64-$testStamp"
python scripts/feasibility/android_build.py --target x86_64-linux-android --evidence-dir ".local/manual-build-x64-$testStamp"
python scripts/feasibility/android_verify.py --evidence-dir ".local/manual-apk-verification-$testStamp"
```

Continue only when each command succeeds. Run automated emulator functional tests, including ten lifecycle/rotation cycles, while leaving the emulator untouched:

```powershell
python scripts/feasibility/android_device.py --emulator --install --lifecycle --benchmark-repeats 0 --evidence-dir ".local/manual-emulator-tests-$testStamp"
```

For a ready, authorized physical phone, the functional-only equivalent is:

```powershell
python scripts/feasibility/android_device.py --install --lifecycle --benchmark-repeats 0 --evidence-dir ".local/manual-phone-tests-$testStamp"
```

### What to inspect

On Android, drag to orbit and pinch to zoom; select mesh quality and pixel scale. **Reset** restarts measurement; **Save JSON** writes app-private diagnostics; **Copy JSON** copies them on request. **Zero-size** briefly skips drawable submissions. **Recreate** rebuilds the surface. **Device loss** injects an error; use **Recreate** to recover. Use the emulator's multitouch controls for pinch gestures.

Check rotation, background/resume and resumed submissions after recreation. Emulator cadence/memory are functional diagnostics, not physical-phone performance evidence. Displayed frames and touch-to-photon timing remain unmeasured.

Details: [Android POC](../rendering/android/README.md), [rendering probes](../rendering/README.md), [01A report](../../docs/genesis/technical-research/01A_Android_Feasibility_Report.md) and [handoff](../../docs/genesis/development-plan/handoffs/01A_Codex_Handoff.md).

## Headless science and host fixture details

Science fixture: SI units, fixed central gravitational parameter 1.32712440018e20 m³/s², radius 149597870700 m, massless circular test particle, seed 42 mapped by an explicit 32-bit LCG to initial phase. Duration T = 2π√(r³/μ). Inertial planar coordinates relative to the fixed central body; no perturbations or relativity. Rust velocity-Verlet uses acceleration a=−μr/|r|³, position update r'=r+v·dt+a·dt²/2 and velocity update v'=v+(a+a')·dt/2. Steps 4096 and 8192 span exactly one analytic period. Python DOP853 uses rtol 1e−12 and SI component atols [0.01 m, 0.01 m, 1e−8 m/s, 1e−8 m/s]. See [SciPy solve_ivp](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html).

Predeclared disposable smoke tolerances: relative final position and reference difference <6e−6 (4096) / <1.5e−6 (8192); mean-angle period estimate error <1e−6; maximum sampled relative specific-energy drift <1e−10 and angular momentum drift <1e−11; convergence ratio >3.5; finite state; five identical repeats excluding runtime; independent reference position/energy/angular-momentum <1e−9. The period estimate is 2π divided by accumulated angle per analytic period, not a fitted crossing period. Rust reports extrema over every step, not just final cancellation of drift. These limits validate this fixture/integrator only, not a Genesis scientific model.

Worker accepts bounded JSON `{"steps":4096,"seed":42}`, returns JSON on stdout, diagnostics on stderr, invalid/malformed input exits 2; 128–1,000,000 step cap, 4096-byte request cap. The test-only `--delay-test` flag sleeps 10 s for host timeout/cancellation testing. No arbitrary executable selection is exposed by HTTP; an absolute worker path is configured in the host environment. `/health` and `/run` bind only 127.0.0.1:5087. Two-second job bound, 4 KiB body bound, worker exit mapping, process-tree kill and wait in cleanup. This does not establish persistent worker throughput, checkpoint semantics, auth, ownership, or public API security.


## Linux headless server feasibility (01B)

The prepared dedicated `ExodusFeasibility` Ubuntu24.04.5LTSWSL2 environment runs headless science/host/job tests. From the Windows repository root:

```powershell
.\scripts\feasibility\linux-server.bat --suite all
# Individual selectors:environment,build,science,host,jobs,benchmark
.\scripts\feasibility\linux-server.bat --suite jobs
.\scripts\feasibility\linux-server.bat --stop
```

Within Linux:

```bash
cd ~/projects/Exodus-Humanity
python3 scripts/feasibility/linux_server.py --suite all
python3 scripts/feasibility/linux_server.py --stop
```

The launcher applies a hash-reviewed source snapshot, refusing unexpected Linux edits/base-commit mismatch. It never installs/updates prerequisites. Use one suite at a time per checkout; outputs/counts print under Linux `.local/01b/run-*`. Selectors assume a previously successful build, except`all`which builds first. `--stop` verifies the recorded owned host's PID/start time and requests graceful shutdown; no globalWSL/distro/process-name termination. No rendering tests are included.

See [setup and exact environment](../../docs/genesis/technical-research/01B_Linux_Environment_Setup.md) for prerequisites,reviewed pins,reproduction/cache limits and future-server qualification.
