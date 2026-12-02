# Prompt 00 — Environment/platform feasibility handoff

2 December 2026. User authorized executing supplied architecture kickoff Prompt 00, using the preliminary architecture baseline. Later approval allowed adding missing Rust components and bounded out-of-sandbox hardware checks/builds/local dependency downloads. The environment is experimental; future server evaluation is intended. No final stack, production work, deployment, commit or push is authorized by this handoff.

## Repository state and preserved inputs

Starting/current HEAD: `e2b7b4a6b0ec109f5bf3d594a5dc68c4237a5ac4`. Started on `main`, working branch `feasibility/00-platform`. Origin unchanged. Work remains uncommitted. The existing untracked architecture baseline, prompt, placeholder files and folders were retained. All supplied architecture/product references remain in their original paths and were not edited. Earlier React/WebGPU and Python/Ursina POCs were not supplied; probes here are independent, disposable code. Root production `src/`, orbital-mechanics/planetary-evolution prototypes, AGENTS and existing references were not changed.

Changed tracked files: `.gitignore` (generated/cache/signing exclusions), root `README.md` (feasibility navigation/status), `prototypes/rendering/README.md` (probe run/workload documentation). New work: isolated rendering `core/`, `shared/`, `web/`; `prototypes/rust-toolchain.toml`; platform-feasibility `science/`, `host/`, README; `scripts/feasibility/`; the five requested technical handoff artifacts plus detailed handoff here, prompt copy in `prompts/`, and small sanitized evidence in `technical-research/evidence/`. Lockfiles are retained, binaries/caches are ignored. Exact final file list is captured in `evidence/repository-review.json`.

## Results

The 20 final automated command checks pass: seven science checks, six shared/native/WASM checks, five web checks and two host checks. This includes 2 Rust science tests, 1 Rust mesh test, 1 Python reference test, 2 JS tests, 3 browser integration tests and 8 HTTP/process assertions. Windows native surface: Vulkan/DiscreteGpu, 60 frame submissions. Browser: actual JS WebGPU and Rust/WASM BrowserWebGpu scene, screenshot, camera/resize, export, loss handling and reload. Independent numerical errors converge by about 4× when dt halves. Local host rejects invalid/malformed/oversized requests, bounds execution and kills disconnected/timed-out workers. Evidence and detailed expectations are in [test matrix](../../technical-research/00_Test_Matrix.md).

Not established: any five-minute physical-device benchmark, mobile memory/thermal/input budget, Android APK or native lifecycle, RN bridge/Dawn sample, WebView support, Apple build, Linux Rust/.NET runtime or clean-checkout/cloud reproduction. Those statuses remain BLOCKED/NOT RUN. No scientific correctness claim extends beyond the declared one-orbit fixture.

## Exact reproduction

From repository root on the inventoried Windows host:

```powershell
powershell -NoProfile -File scripts/feasibility/setup.ps1
# Only when opting into project-local dependency installation:
powershell -NoProfile -File scripts/feasibility/setup.ps1 -InstallProjectDependencies
python scripts/feasibility/inventory.py
python scripts/feasibility/run.py --suite science
python scripts/feasibility/run.py --suite native
python scripts/feasibility/run.py --suite web
python scripts/feasibility/run.py --suite host
prototypes/platform-feasibility/science/.venv/Scripts/python.exe scripts/feasibility/audit.py
```

`--suite all` runs science → native/WASM → web → host, continuing other suites after failures. It is convenient but was not rerun after the independently passing final suites; no need to repeat expensive checks without changes. Read setup documentation before a fresh install: Rust is pinned to 1.91.1, existing stable alias is version-checked, wasm-bindgen 0.2.127 must be available for no-install binding mode, Node uses system certificate trust, Python uses isolated venv and system trust feature. `prototypes/rendering/README.md` gives the explicit one-time binding setup command for an approved fresh host. No script silently adds Android/Apple SDKs.

Interactive viewing: from `prototypes/rendering/web`, run `npm run dev`; open `http://localhost:5173/?mode=js` or `?mode=wasm`. Native: from core, set `CARGO_TARGET_DIR` to repo `.local/target-rendering`, then `cargo +stable run --release --locked --bin desktop` for interactive drag/wheel, add `-- --smoke` for 60-frame exit. Browser tests used dev build/headless Chrome; sustained physical comparisons must use a production build and equal backing resolution.

## Fixes and limitations to carry forward

Initial TLS chain failures were fixed by verified system trust, not insecure settings. wgpu 30 API changes were compiled against locked sources. TypeScript's WebGPU declarations overlapped a separate types package; redundant package removed. Generated binding declarations require ESNext.Disposable; generated WASM belongs in the bundler source path, not imported from Vite public assets. Initial failed .NET/browser command records are preserved separately from final passing records. Input proxy uses performance.now at callback observation rather than rAF's earlier timeline timestamp; it is not touch-to-photon latency.

Resolved application dependency license metadata is saved; native wheel/prebuilt notices, optional SDK distribution terms, tool-only binding CLI dependencies and production patch updates remain unresolved distribution gates. The native renderer does not provide an Android/iOS surface adapter. Device loss is visible and requires reload; automated recovery isn't claimed. No CI, provider/account setup, database, auth, full orbital/planetary engine or scientific-model selection was introduced.

## Prioritized next actions and owners

1. User/architecture thread: review [recommendations](../../decisions/00_Technology_Recommendations.md) and proposed probe thresholds. Approve a narrowly scoped follow-up; no production green light follows from this machine.
2. User: supply prior POCs if reuse is wanted, and identify/authorize physical Android devices. Decide whether to approve the Android CLI/NDK/JDK downloads and SDK license steps; current approval covered small existing-tool/local probe work only.
3. Codex after that approval: pin compatible RN/Gradle/SDK versions, prove standalone ARM64 Vulkan lifecycle, then one RN native Rust host. Treat Dawn and WebView as alternative evidence, not equivalent Rust integration.
4. User: supply authorized Mac/Xcode/signing/device access for iOS. Codex then creates/tests the actual Metal shell; no cloud rental or purchase is implied.
5. Codex with a separately supplied Linux/server environment: reproduce patched scientific/host tools and assertions, implement a portable cancellation process check, measure new timings. Current WSL only has Python; no Rust/.NET was installed there.
6. User: perform guided 30 s warmup/5 min/three-repeat physical runs and measured memory/thermal observations. Then architecture thread reviews client route and the next full orbital POC prompt.

No further work proceeds into production under Prompt 00. Commit/push only when separately directed.

## Session continuation

For the session-end snapshot, exact POC viewing commands and next-step prerequisites, read [00_Session_Checkpoint.md](00_Session_Checkpoint.md). A [ready-to-paste continuation prompt](../prompts/Next_Session_Resume.md) is saved for the next session. These notes preserve the completed feasibility evidence and do not start or approve a subsequent implementation phase.
