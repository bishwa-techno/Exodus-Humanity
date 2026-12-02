# Prompt 00 — Experimental environment setup

Date: 2 December 2026 (Asia/Calcutta). Scope: disposable feasibility probes. This is not a production installation or a final stack selection. User confirmed the environment is experimental and future work will move to a cloud server. No cloud resources were configured.

## Repository and permissions

Starting commit: `e2b7b4a6b0ec109f5bf3d594a5dc68c4237a5ac4`, branch `main`; working branch `feasibility/00-platform`. Origin: `https://github.com/bishwa-techno/Exodus-Humanity.git`. Initial untracked baseline, prompt, README placeholders and folders were preserved. No commits, pushes, merges or settings changes were made.

Read root README/AGENTS and all four Exodus/Genesis references. Documents supply architectural direction; only the explicitly requested Prompt 00 authorizes these experiments. Earlier React/WebGPU and Python/Ursina POCs were not supplied in the authorized repository/workspace; no unrelated folders were searched for them.

The agent starts in a restricted Windows sandbox. Initial WMI and WSL queries were denied and registry access failed. User explicitly approved bounded out-of-sandbox hardware checks, builds and small local dependency downloads, plus missing Rust components. Android SDK/NDK/JDK downloads, SDK license acceptance and cloud access were not approved or performed. No driver changes or admin installers were used.

## Observed host and tools

Sanitized executable output: [environment.json](evidence/environment.json). Hardware observations are a dated snapshot, not synthesized benchmark data.

| Item | Observed | Interpretation |
|---|---|---|
| Host | Windows 11 Home Single Language 25H2, build 26200, x64 | Local workstation, not CI/cloud |
| RAM / D: free at inventory | 15.8 GiB / 31.6 GiB | Limited room for optional SDKs |
| GPU / driver | NVIDIA RTX 3050 Laptop / 32.0.15.9597 | No mobile performance inference |
| Hypervisor | Present | WSL2 distribution starts successfully |
| Git | 2.52.0.windows.1 | Existing |
| Rust / Cargo | 1.91.1 stable / 1.91.1 | Existing compiler reused; not current latest |
| rustfmt / clippy | 1.8.0-stable / 0.1.91 | Added to existing stable toolchain |
| Rust targets | x86_64-pc-windows-msvc, wasm32-unknown-unknown | Existing; no Android/iOS target installed |
| C++ tools | Visual Studio instance 18.10.12224.181 | Successful Rust native linking is the verification |
| wasm-pack / wasm-bindgen CLI | 0.13.1 / 0.2.127 | Existing pack tool; matching CLI compiled into its user cache |
| Node / npm | 24.11.1 / 11.6.2 | Existing LTS line; older patch, experimental only |
| Python | 3.11.9 | Existing; isolated venv, older security patch |
| NumPy / SciPy / pytest | 2.4.6 / 1.17.1 / 8.4.2 | Installed into probe-local venv |
| .NET SDK / runtime | 10.0.401 / 10.0.12 | Existing; SDK pinned; runtime patch not newest |
| JDK | Oracle 21.0.9 | Existing; not validated against RN/Gradle |
| Chrome / Edge | 158.0.8127.37 / 158.0.4370.45 | Existing browsers; no download |
| Android adb / sdkmanager / SDK directory | Absent | APK/NDK/device probes BLOCKED |
| macOS / Xcode | Not available on this host | Native iOS BLOCKED |
| Existing WSL | Linux 6.6.87.2-microsoft-standard-WSL2; Python present | No Rust/Cargo/.NET; Linux compile/run BLOCKED |

## Pins and installation log

Probe Rust toolchain: `prototypes/rust-toolchain.toml` pins 1.91.1, formatting/lint components and WASM target. To avoid downloading a second identical toolchain, current commands use `+stable` with an exact `rustc 1.91.1` preflight. Fresh hosts may install the named version explicitly after download approval. JS versions and transitives are pinned by `package.json` and `package-lock.json`; Python by `requirements-lock.txt`; Rust dependencies by both Cargo.lock files; .NET by `global.json` and `packages.lock.json`. No Gradle project/wrapper was fabricated for an unavailable Android toolchain.

| Action | Before → after | Result / exit evidence |
|---|---|---|
| `rustup component add rustfmt clippy --toolchain stable` | Both missing → installed | Install messages and subsequent version/lint checks confirm success; initial compound command ended 1 because its later Node fetch failed, so the install's individual exit was not captured |
| Cargo lockfile resolution and builds | No probe crates → locked, compiled | Final command logs record exit codes |
| `python -m venv .venv` in science probe | No venv → isolated venv | Created; plain pip install failed with certificate-chain error |
| `.venv/Scripts/python -m pip install --use-feature=truststore -r requirements.txt` | Empty venv → pinned scientific packages | Exit 0; use full requirements-lock.txt for subsequent installs |
| `NODE_OPTIONS=--use-system-ca`; `npm install --ignore-scripts` | No JS dependencies → local node_modules/lockfile | Exit 0; initial fetch without system trust failed `UNABLE_TO_VERIFY_LEAF_SIGNATURE` |
| `wasm-pack build --target web --release --no-opt ... -- --locked` | Matching binding CLI absent → cached 0.2.127 | Exit 0; prebuilt download failed, tool compiled CLI from crates.io; no security bypass |
| .NET restore/build | Existing SDK → local obj/bin and lock | Build exit 0; final suite logs retain a corrected locked-build command |

TLS verification stayed enabled; no `strict-ssl=false`, trusted-host bypass, or disabled browser security. The binding CLI build warned about future Rust incompatibility in tool-only `buf_redux`/`multipart`; they are not rendering runtime dependencies. No system-wide framework install, Docker/PostgreSQL setup, WSL install, driver update or cloud change occurred.

## Reproduce on Windows

From repository root, with the approved existing tools:

```powershell
# Dry run first; installs only project-local Python/JS dependencies when opted in.
powershell -NoProfile -File scripts/feasibility/setup.ps1
powershell -NoProfile -File scripts/feasibility/setup.ps1 -InstallProjectDependencies
python scripts/feasibility/inventory.py
python scripts/feasibility/run.py --suite science
python scripts/feasibility/run.py --suite native
python scripts/feasibility/run.py --suite web
python scripts/feasibility/run.py --suite host
```

Run native before web so the generated WASM package exists. `run.py` uses no-install binding mode; the exact 0.2.127 CLI must already be in wasm-pack's cache/PATH. On a fresh approved setup, run the one-time wasm-pack command from the rendering README to install that build tool. Native/wasm-pack output is generated under `.local/` and `web/src/wasm/`, not committed. The web suite runs `npm ci --ignore-scripts`, which needs the already approved local dependency download/cache. Browser tests use installed Chrome, not Playwright downloads.

Interactive browser: `cd prototypes/rendering/web; npm run dev`; open `http://localhost:5173/?mode=js` and `?mode=wasm`. The dev server binds loopback. Phone use needs a separately arranged trusted HTTPS origin or secure device-local context; this task did not publish anything or disable security.

## Linux/macOS equivalents and future server

After approved installation of the pinned host tools and linker, use `python3 -m venv prototypes/platform-feasibility/science/.venv`, then `.venv/bin/python -m pip install -r requirements-lock.txt` in that probe and `npm ci --ignore-scripts` in the web probe. The Python runner selects Unix venv paths/executable suffixes. If retaining `+stable`, ensure stable is exactly 1.91.1; otherwise adjust the explicit toolchain alias after review. Native window smoke needs a graphical session and supported GPU; it cannot establish success on a headless cloud VM. The current desktop adapter selects DX12/Vulkan, so macOS Metal selection is a remaining adapter change and test, not claimed support.

For future Linux server evaluation, install approved Rust and .NET on the chosen host, rerun science and host suites with new environment evidence. The Windows cancellation process-count assertion is NOT RUN on Unix until a portable child-process check is added. Do not transfer local timing claims to the cloud. No provider, image, container layout, VM size or deployment stack is selected.

## Rollback

All application dependencies/builds are in the probe venv, node_modules, generated WASM, local build folders and SDK-generated obj/bin. Remove only these generated directories if desired, after verifying their absolute paths are inside this repo; source, lockfiles and evidence remain. User-level Rust components can be removed explicitly with `rustup component remove rustfmt clippy --toolchain stable` if no other work needs them. The wasm-pack cached CLI can be removed from its exact 0.2.127 user cache after checking other projects do not use it. No rollback was performed. No host SDK/runtime upgrade needs undoing.

## Official version/support references

Accessed 2 December 2026: [Rust release notes](https://doc.rust-lang.org/releases.html) report 1.100.1; installed 1.91.1 is retained only for reproducible experiments. [Node schedule](https://github.com/nodejs/Release) lists 24.x maintenance LTS and 26.x active LTS. [Python 3.11 security release](https://www.python.org/downloads/release/python-31118/) confirms newer security updates than 3.11.9. [.NET policy](https://dotnet.microsoft.com/en-us/platform/support/policy) lists .NET 10 LTS and newer patches. Upgrade/patch and compatibility evaluation remain necessary before any production or internet-facing deployment.
