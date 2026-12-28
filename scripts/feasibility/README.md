# Feasibility scripts

`android-visual.bat` runs the complete interactive emulator workflow: build both native ABIs/debug APK, verify, start/reuse the named AVD, wait for boot, install and open the scene. `android-visual.bat --reuse-apk` skips rebuilding for repeat viewing. It uses `android_visual.py` and existing helpers; `android_build.py --visual-build` skips tests/clippy/lint without changing the default full checks. No SDK installs or physical-device selection. Results go into unique ignored `.local/android-visual-*` directories; the app/emulator remains open for manual testing.

Windows browser entry points (double-click or run from any working directory):

- `browser-stop.bat`: gracefully stop this repository's registered visual servers. The selection screen also has a Stop visual server button; Ctrl+C uses a short timed wait on Windows.

- `browser-visual.bat`: complete interactive workflow: prepare isolated pinned Vite/React tools, rebuild current WASM/web source, start a local server on an available port and open a browser selection screen.
- `browser-js.bat`: same complete workflow, opening the JS WebGPU scene directly.
- `browser-wasm.bat`: same complete workflow, opening the Rust/WASM scene directly.
- `browser-unit-tests.bat`: run the three dependency-free Node scene/counter tests.
- `browser-tests.bat`: rebuild WASM, typecheck, unit-test, build and run Chrome visual tests; evidence goes to a unique ignored `.local/browser-tests-*` directory.

The visual launchers use `browser_visual.py`, keep the server in the console and show errors on failure. First use installs only an isolated Vite/React runtime under `.local/browser-visual`, verifies direct package versions/integrities against the existing lockfile, and excludes TypeScript/Playwright. They do not run typechecking or automated tests. Chrome/default browser opens after the current scenes have built. Stop with Ctrl+C before another session rebuilds the same output. Existing Rust/WASM tools build offline with wasm-pack's no-install mode. No system tools, browser binaries, antivirus changes or quarantine restores.

Automated/unit launchers use `browser-runner.bat`, pause on completion/errors and accept `--no-pause`. Full automated browser tests still require the original frontend dependencies and port 5173; that environment remains blocked pending review of the TypeScript quarantine. Dependency-free unit tests work with existing Node/npm.

Run from repository root. `setup.ps1` defaults to dry-run; `-InstallProjectDependencies` opts into only probe-local Python/JS packages. Toolchain/SDK installers and license acceptance are manual approved steps. `inventory.py` records sanitized read-only tools plus separately labeled historical starting-host observations. `run.py --suite science|native|web|host|all` runs bounded checks and writes exact commands, exit codes, stdout/stderr and statuses under `docs/genesis/technical-research/evidence/`. A failed or blocked command makes the suite nonzero. `all` runs science, native (including WASM), web, then host, continuing independent suites after a failure.

`audit.py` must run with the science venv Python to collect installed scientific package license metadata; it reads both locked Cargo dependency graphs and npm lock metadata. It writes `dependency-licenses.json`. This is an inventory, not approval to distribute. Logs redact repository/user-home prefixes. Generated binaries, caches, SDK-local paths and signing files stay ignored; lockfiles and small sanitized evidence remain tracked.

No script automatically elevates, installs SDKs, buys services, changes repository settings, commits, pushes or deploys. The web check uses npm ci (local dependencies) and installed Chrome; wasm-pack check mode forbids missing-tool installation. Environment setup must precede check scripts. Native windows and GPU access require an appropriate local graphical session; Linux server scientific/host results must be measured independently.

## 01D Apple device preparation

- `ios-web.bat --prepare`: build current locked JS/WASM and isolated scoped PWA without a listener.
- `ios-web.bat --serve ...`: opt-in explicit private-bind/cert/key/port HTTPS asset server, maximum60 minutes; no security/trust changes.
- `ios-web-stop.bat`: private local-file graceful stop, independent of TLS inspection; no unrelated PID termination.
- `ios_certificates.py --ip <PC-private-IP>`: dry-run; `--create` generates the specifically approved three-day CA/leaf with existing Git OpenSSL, no trust installation.
- `expo-visual.bat`: approved Metro LAN8081/Go SDK58 native-controls/WebView probe; account pairing remains user-controlled, no cloud/native build.
- `ios_desktop_check.mjs`: package-free Chrome CDP regression, strictly local desktop evidence. Current attempts were not qualified due stream/connection resets; do not count them as Safari/PWA success.

See [physical test sheet](../../docs/genesis/technical-research/01D_Device_Test_Checklist.md) and [handoff](../../docs/genesis/development-plan/handoffs/01D_Codex_Handoff.md). Current Safari trusted reopening is pending after full SSL trust was found OFF. Separate profile install, SSL trust, serving, rendering, lifecycle and measurement gates.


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

## Staged Science Simulator launchers

Use [the common science runbook](science/README.md): science-doctor/start/status/stop/test/visual/run/logs.bat. PREP exposes only the legacy headless fixture; later accepted stages extend the same manifest/controller. Earlier platform scripts remain usable.
