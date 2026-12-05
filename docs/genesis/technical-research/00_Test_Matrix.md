# Prompt 00 — Test matrix

Historical matrix. Current 01A source/evidence status is in [01A_Test_Matrix.md](01A_Test_Matrix.md); do not treat the historical PASS rows below as final-source validation after 01A changes.

2 December 2026. Status vocabulary: PASS = stated bounded assertion observed; FAIL = assertion/command failed; BLOCKED = prerequisite absent; NOT RUN = not attempted. Compile, execution and sustained benchmark are separate. All automated rows below are owned by Codex and run on the Windows x64 host described in [environment.json](evidence/environment.json). Exact working directories, commands, output, exits and elapsed times are retained in the linked command files. No clean-checkout run was claimed: existing user changes were preserved and no commit was requested.

## Automated checks actually run

Run from root with `python scripts/feasibility/run.py --suite <suite>`. Commands below are run in their probe directory with appropriate local target paths. Expected exit is 0 unless a rejection is explicitly tested internally.

| ID | Command / assertion | Expected → observed | Status | Evidence / next action |
|---|---|---|---|---|
| S1-fmt | `cargo +stable fmt --check` | Clean → clean | PASS | [science commands](evidence/science-commands.json); retain gate |
| S1-clippy | `cargo +stable clippy --locked --all-targets -- -D warnings` | No warnings → no warnings | PASS | Same evidence; retain gate |
| S1-test | `cargo +stable test --locked` | Conservation/convergence/repeat and invalid-input tests → 2 pass | PASS | Same evidence; one orbit only |
| S1-release | `cargo +stable build --release --locked` | Native link → linked | PASS | Same evidence; MSVC linker verified by execution |
| S1-pip-check | Venv `python -m pip check` | Compatible installed graph → no broken requirements | PASS | Same evidence; patches remain a production gate |
| S1-pytest | Venv `python -m pytest -q` | Analytic return/conservation → 1 pass | PASS | Same evidence; independent SciPy reference |
| S1-reference | Venv `reference.py --worker … --output …` | Predeclared numerical limits, five repeats, invalid/malformed exits 2 → all pass | PASS | [raw metrics](evidence/s1-results.json); full scientific POC requires another prompt |
| R2-fmt | Core `cargo +stable fmt --check` | Clean → clean | PASS | [native commands](evidence/native-commands.json) |
| R2-clippy | Core locked all-target clippy, warnings denied | No warnings → no warnings | PASS | Same evidence |
| R2-test | Core `cargo +stable test --locked` | Mesh topology, normals, bounds → 1 pass | PASS | Same evidence; not a GPU benchmark |
| R2-release | Core locked release build | Native executable → built | PASS | Same evidence |
| R1-wasm-bindings | `wasm-pack build --mode no-install --target web --release --no-opt --out-dir ../web/src/wasm -- --locked` | WASM + matching JS bindings → generated | PASS | Same native command evidence; generated source module bundled and loaded by web suite |
| R2-desktop | `cargo +stable run --release --locked --bin desktop -- --smoke` | GPU surface + 60 frame submissions → Vulkan, DiscreteGpu, 60 frames | PASS | Same evidence; manual desktop lifecycle/performance NOT RUN |
| R1-locked-install | `npm ci --ignore-scripts` | Lock resolves → exit 0 | PASS | [web commands](evidence/web-commands.json) |
| R1-typecheck | `npm run typecheck` | No TS errors → exit 0 | PASS | Same evidence; no skipLibCheck workaround |
| R1-test | `npm run test` | Mesh/statistics assertions → 2 pass | PASS | Same evidence |
| R1-build | `npm run build` | Typecheck + bundled app/WASM → exit 0 | PASS | Same evidence; physical performance not implied |
| R1-test:browser | `npm run test:browser` using installed headless Chrome | JS + actual Rust/WASM frames, drag/wheel, resize, export, device loss/reload; unsupported GPU graceful error → 3 tests pass | PASS | Same evidence; [JS](evidence/r1-js.json), [WASM](evidence/r1-wasm.json), PNGs and export JSON; orientation/pinch/background manual |
| S2-build | `dotnet build -c Release -p:RestoreLockedMode=true --nologo` | Locked SDK/project build → exit 0 | PASS | [host commands](evidence/host-commands.json) |
| S2-boundary | `python test_host.py --worker … --output …` | 8 checks: health, valid, malformed, invalid, oversized, timeout, continued health, disconnect cleanup → 8 pass | PASS | [host results](evidence/s2-results.json); Windows only |

Failure history remains: [host initial](evidence/host-initial-commands.json) used an unsupported dotnet build switch, then fixed it; [web initial](evidence/web-initial-commands.json) caught Vite public-module import rejection; [web integration](evidence/web-integration-commands.json) caught the binding declaration's missing ESNext.Disposable lib. These FAIL records were fixed and are not erased or presented as current failures. [Initial native evidence](evidence/native-initial-commands.json) retains the earlier successful compile/output location; the final command log uses corrected `src/wasm`. Initial dependency/API errors and TLS remediation are described in environment setup.

## Blocked/unrun gates

| ID | Owner | Expected check | Observed / limitation | Status | Next action |
|---|---|---|---|---|---|
| R2-Android-compile | User + Codex | ARM64 Rust library and APK assemble | SDK/NDK/platform tools absent; no Gradle project fabricated | BLOCKED | Approve SDK/license/download scope; pin compatible tools, create minimal shell, build |
| R2-Android-device | User + Codex | Vulkan surface, frames, touch, rotation, pause/resume | No device supplied to test interface; adb unavailable, devices not enumerated | BLOCKED | Supply/authorize debugging device after tool setup |
| R2-iOS-compile/run | User + Codex | Metal shell and signed device frames | No Mac/Xcode/signing/device access | BLOCKED | Use supplied authorized Mac and device; follow report steps |
| R3-RN-Rust | Codex | Development build hosts shared Rust renderer + touch | Android/iOS prerequisites missing; design investigation only | BLOCKED | Standalone mobile shell first, then Fabric/JNI/C bridge |
| R3-Dawn | Codex | Maintained sample build/run | Only official package/peer metadata inspected | BLOCKED | Approved SDK + pinned RN/Dawn sample; separate from Rust reuse |
| R3-WebView | Codex | Same scene inside real app secure origin | No native host/device/provider capability test | BLOCKED | Probe navigator.gpu/adapter in host, then lifecycle/performance |
| S1/S2-Linux | Codex | Release Rust fixture and .NET boundary under Linux | WSL starts, but Cargo/Rust/.NET absent | BLOCKED | Approved Linux tools or future server; no WSL install/cloud allocation done |
| S2-Axum / FFI | Codex | Alternative measured host boundary | Optional alternatives not implemented | NOT RUN | Only if a concrete stack decision needs these comparisons |
| R1-Edge | User | Browser functional/device run | Version inventoried only | NOT RUN | Repeat browser checklist in Edge |
| R1/R2-physical-performance | User | Warmup + sustained comparable measurements | No five-minute physical runs, memory profiler or thermal readings | NOT RUN | Use matrix/checklist below |
| Clean-checkout / CI | Codex | Reproduce source and locks without current workspace | No authorized commit/CI run; reused local environment | NOT RUN | Review/commit when directed, then reproduce on a clean host |

## Physical-device checklist (owner: user, assistance: Codex)

Run Windows Chrome and Edge; Android midrange phone; Android high-end phone/tablet; iPhone/iPad Safari and native shells when available. Record real model/OS, browser or app version, GPU/backend, build type, adapter features/limits, backing resolution/DPR, quality, power/battery/charging state, ambient conditions and profiler. No device performance data is prefilled. [device-runs.csv](evidence/device-runs.csv) is an empty-result checklist, not measurements.

For each mode at identical backing resolution and quality: release/production build, 30 s warmup, 300 s measurement, three repetitions where practical. Export JSON; retain screenshots and sanitized small CSV/JSON only. Measure median FPS and p95 frame cadence, drops >50 ms, early/late windows (thermal degradation), memory peak with source (RSS/PSS or labeled estimate), and a clearly specified input proxy. Physical touch-to-photon requires external measurement; JS callback timing is not that measurement. Memory and thermal fields stay null until measured.

Proposed probe-only thresholds: midrange median >=30 FPS and p95 <=50 ms; local input proxy <200 ms; client peak <500 MB under a stated metric; no unrecovered failures during a normal run. Discuss up-to-60 FPS for higher-end devices separately. Suggested thermal comparison: percent change between first and last 60 s measurement windows, with profiler temperature/throttling observations. These are discussion gates, not approved product requirements. Never use a headless/software GPU result as sustained hardware evidence.

Exercise drag, pinch and zoom; change quality; rotate/resize; background/resume; simulate device loss and reload/recover; test GPU absent and adapter refusal; confirm no silent fallback. Normal background transitions must not count hidden frames as slow/fast rendering. Current benchmark export invalidates interrupted runs; restart for a clean benchmark. Failure simulation intentionally interrupts the run and must not be scored as an uninterrupted benchmark. Check phone HTTPS trust without disabling security. Native Android: authorized adb/logcat/dumpsys or profiler; iOS: Instruments on an authorized Mac. Do not collect account IDs, serials or unrelated logs.
