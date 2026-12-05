# Session checkpoint - 5 December 2026

Date: 5 December 2026 (Asia/Calcutta). **Overall architecture feasibility is incomplete; bounded platform and emulator proofs are usable evidence for the next review. No production approval.**

## Repository and entry points

Repository `D:\Exodus\Exodus-Humanity`; branch `feasibility/01a-android`, HEAD `272624f7e0ff578b853261be8c8b68fbd002a133` at review. Work remains uncommitted/unpushed with substantial tracked and untracked changes. Preserve all existing work, supplied inputs and six pre-existing modified legacy JSONs; no reset, clean, merge or push was performed. Production `src/` remains untouched.

Read [coverage review](../../technical-research/01_Feasibility_Coverage_Review.md), [technology register](../../decisions/00_Technology_Recommendations.md), [Android gate](../../decisions/01A_Android_Review_Gate.md), [report](../../technical-research/01A_Android_Feasibility_Report.md) and [matrix](../../technical-research/01A_Test_Matrix.md). Root AGENTS, Product Baseline and Architecture Kickoff remain the scope references. Their original contents were preserved.

## Today's progress

- Finished local Android setup and native ARM64/x86-64 debug APK, signature/alignment and full lint checks. Original full-check evidence remains separate from later visual-only builds.
- Corrected renderer submission/skip/reconfiguration/lost-surface accounting and native surface/window ownership workflow. Six native/WASM command checks, three JS tests and Android metrics tests/cross-clippy/linking pass within their recorded fixtures.
- Corrected stale JSON export automation after dynamic status text moved tap targets. Preserved the failed attempt. Corrected emulator run passes 32 assertions, including ten background/resume and rotation cycles, zero-size, recreation, drag proxy and injected loss/recovery. Normal cycles: one window and zero failures; expected injected loss increments failures once. Emulator sampled PSS peak about 56 MiB is not a phone budget result.
- User reports transferring the APK through WhatsApp and successfully installing/running it on an Android phone. Record as **user-reported smoke**, not instrumented physical-device acceptance. No phone model/OS/GPU, installed hash or sustained/lifecycle metrics are recorded. Do not continue saying no physical install occurred.
- Added complete browser visual workflow: prepare isolated pinned Vite/React runtime (no TypeScript/Playwright), build current WASM/web source, serve on an available loopback port and open selection/scene in Chrome/default browser. Builds, selection/mode routes and asset/MIME checks pass. Full TypeScript/Playwright regression remains blocked; new build/HTTP checks do not imply fresh automated GPU/lifecycle assertions.
- Added Android visual workflow: build both libraries/APK, verify, start/reuse the named AVD, wait for boot, install and launch with Android Status ok. `--reuse-apk` is the faster repeat path. `--visual-build` skips test/clippy/lint; default Android build still runs its full checks.
- User encountered a stuck browser tester. Read-only process inspection found two Exodus Python visual servers; both were stopped without terminating unrelated Node/Chrome/emulator processes. Replaced the indefinite event wait with 0.2 s polling; added token-protected stop endpoint, selection-screen stop button and separate stop batch. Controlled stop/rejection/exit/metadata-cleanup checks passed. Actual keyboard Ctrl+C was not independently exercised by that harness.
- Updated technology recommendations/01A gate and mapped every kickoff POC/product obligation. Rendering remains partial, orbit is a fixture prerequisite only, coupled evolution unrun, scientific integration prerequisite only, branching unrun. No final framework, scientific regime, contract, database or cloud/cost conclusion.

## Visual-testing commands

Full commands and controls are in [platform-feasibility README](../../../../prototypes/platform-feasibility/README.md). From repository root:

```powershell
.\scripts\feasibility\browser-visual.bat
.\scripts\feasibility\browser-js.bat
.\scripts\feasibility\browser-wasm.bat
# Stop the current browser session before starting another rebuild.
.\scripts\feasibility\browser-stop.bat
.\scripts\feasibility\android-visual.bat
.\scripts\feasibility\android-visual.bat --reuse-apk
```

Choose one browser launcher, rather than executing all of them in sequence. Interactive launchers do not run headless tests. Browser stop handles registered servers for this repository only. Closing the Android launcher leaves the emulator running. Actual process/GUI state may have changed since this checkpoint; inspect before stopping or reusing anything.

## Evidence and historical preservation

- Initial interrupted run: `01a-20261205T134725Z`, separate committed/local preflight snapshots and failed setup/security records.
- Main Android resume: `01a-resume-20261205T142234Z`; corrected emulator evidence under `emulator-tests-retry1/` and 32-assertion JSON. Earlier `emulator-tests/` remains failed.
- Today's documentation/visual evidence review: [manifest](../../technical-research/evidence/runs/01a-session-review-20261205T165834Z/manifest.json). Includes pre-review documentation snapshots, sanitized latest visual Android build/install/launch records, isolated browser build/HTTP/runtime-package inventory and session observations. Original `.local/` runtime data remain ignored; never publish ADB keys, serials, session stop tokens or signing keys.
- Final observed dual-ABI APK hash: `c98c1bdba43bee8302d3b1df5cbb44b86c56e5beb6b5b50f3405633e7a063154`, 11,022,140 bytes. User's phone artifact identity has not been checked.
- Legacy S1/S2 JSONs were preserved, not rerun. Timing-source reconciliation stays in the [evidence index](../../technical-research/01A_Evidence_Index.md). Do not relabel historical timing prose or visual-only checks as current benchmark/full-test results.

## Permissions, limits and next work

User approved local Android tool/download/license setup and the later bounded emulator experiment, debugging only this POC and sanitized diagnostics. Existing JDK/Windows acceleration reused. No Android Studio, drivers, Windows features, antivirus settings or cloud resources were changed. Norton quarantine for the TypeScript npm object remains unresolved; no restore/exclusion or false-positive declaration. A separate pip/orjson build path did not establish an Exodus detection. Browser viewing now uses an isolated runtime that excludes the flagged package; full original frontend restoration requires a reviewed resolution.

Next: review this coverage, collect actual phone details/manual interaction and JSON evidence, then sustained equal-workload physical measurements. Resolve current browser regression/clean-checkout gaps. Propose bounded RN/native-host/iOS work only after review. Prepare separate Linux/server 01B and full orbital POC 02 criteria, including units/frames/time, encounters, failure policies and costs. Coupled planetary evolution, integration and branching remain later gated proofs. The product's 5 Gyr runtime, numerical caps and sustained device targets remain hypotheses. No new implementation, provisioning, final stack, commit or push follows from this checkpoint.
