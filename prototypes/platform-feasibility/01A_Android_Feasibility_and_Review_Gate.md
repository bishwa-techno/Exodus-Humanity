# Genesis — Prompt 00 review and proposed Prompt 01A

Date: 2 December 2026. Reviewed remote branch `feasibility/00-platform`, commit `14d8571047e813b9317fb51d2b9373375488ce2a`. This supersedes the local Git status in the earlier checkpoint, not its historical evidence. Source/document inspection only; no builds rerun. Bounded desktop feasibility provisionally accepted for planning; mobile/server gates remain open. No production stack approval.

## Review findings

- Test matrix reports 20 passing automated command checks. Raw S1 and S2 JSON reports PASS. JS WebGPU, Rust/WASM wgpu, Windows Vulkan, one fixed-central-mass orbit and local ASP.NET/Rust process isolation are positive bounded results.
- S1 relative endpoint errors of 4.92831e-6 and 1.23208e-6 at 4096/8192 steps show approximately second-order convergence for this fixture. No many-body, collision, planetary or long-horizon validation.
- S2 records eight passing checks including timeout and disconnect cleanup. No Linux, concurrency or cost conclusion.
- Evidence consistency: report timing prose differs from committed JSON: SciPy 10.5475 ms, Rust 4096 compute 0.2392–0.3614 ms, host startup 634.37 ms, valid HTTP 39.90 ms, timeout 2033.22 ms in current JSON. Reconcile run IDs and retain historical evidence; do not silently overwrite results.
- Renderer::frame returns Ok for timeout/occlusion/lost/outdated acquisition; browser increments rendered_frames after the call. Distinguish submitted frames, skipped/reconfigured frames and rAF cadence. Submitted does not mean displayed. Suboptimal branch reconfigures with acquired texture live; inspect pinned wgpu contract and release/present before reconfiguration as appropriate. Potential lifecycle defect, not observed crash.
- Loopback host mixes byte and character request limits, reads output without size bound, and needs cleanup race/process-tree tests before wider use. Not a production API.
- Native Android/iOS, RN/Dawn/WebView, Linux Rust/.NET, clean-checkout and sustained physical-device tests remain open. No final stack selection.

## Next workstream recommendation (not authorization)

01A: standalone Android Rust/wgpu surface and device feasibility with narrowly scoped Prompt 00 remediation. Mobile is the first product's target and largest unresolved client platform gate. 01B Linux server reproduction is independent. Continue scientific runtime/time architecture discussion separately. No production coding.

## Codex execution brief — activate only after user approves scope

1. Read AGENTS.md, product references, architecture baseline, Prompt 00 report/matrix, recommendations, handoff and this review. Fetch/pull reviewed branch safely, inspect HEAD/status, preserve local changes. Create work branch from reviewed tip if approved. No reset/clean, merge or unrelated changes.
2. Inventory JDK/SDK/NDK/Gradle/adb, Rust targets, disk and available Android device. Verify official compatibility, pin tools and record sources/licenses/size/install/rollback commands. Obtain explicit approval for new SDK downloads/license acceptance or administrative changes. Reuse tools. If blocked, document exact prerequisites and continue independent remediation. No cloud provisioning or driver changes.
3. Reconcile timing evidence/report using run IDs and preserve historical runs. Fix frame outcome accounting and suboptimal/lost surface handling in shared renderer while preserving desktop/WASM. Add regression tests for outcome classification and run applicable existing suites. Distinguish rAF from GPU submission/display. Keep independent JS baseline.
4. Create minimal standalone Android shell in proposed `prototypes/rendering/android`. Build ARM64 Rust library with pinned NDK linker and APK with locked Gradle wrapper. Reuse existing mesh/WGSL/pipeline, Vulkan, native surface adapter and local camera/quality/metrics controls. Define JNI/handle/thread ownership, window retention/release and shutdown ordering. No per-frame bridge data. Test zero-size surface, rotation, background/foreground, destruction/recreation, drag/pinch and device loss/error. No RN implementation yet.
5. On authorized physical device, install/launch APK, confirm Vulkan hardware adapter and visible scene. Keep serials and account IDs out of evidence. Compile/install/run/interaction/performance are separate gates. If no device, mark device gates BLOCKED; emulator only functional evidence.
6. Compare same workload/preset/backing resolution with Android browser JS/WASM where practical. Warmup 30s, measure 300s, three repetitions where practical. Record median FPS, p95 cadence, submitted/skipped frames, early/late trend, memory metric/profiler, thermal context, input proxy (not touch-to-photon), resolution and OS/GPU. Provisional discussion gates: median >=30 FPS, p95 <=50 ms, input proxy <200 ms, peak <500 MB under stated metric; no unrecovered normal lifecycle failures. Null for unmeasured metrics. No production quality inference from this scene.
7. Tests: locked Rust fmt/clippy/test/build, WASM/web build and browser checks, Android ARM64 link/APK build, device smoke and at least ten pause/resume and rotation cycles where device available. Verify no crash, stale callback or unbounded handle growth; document memory trend. Preserve S1/S2 evidence; rerun only if affected. Review host issues separately in 01B.
8. Deliver runnable prototype, repeatable setup/run commands, version/license inventory, test matrix PASS/FAIL/BLOCKED/NOT RUN with raw evidence, mobile report, proposed decision update, handoff and updated session checkpoint under existing docs/genesis hierarchy. Keep generated binaries/caches out of Git. No final technology approval, deployment or push unless requested.

## Exit and subsequent gates

- 01A closes only on reviewed evidence; APK compile alone cannot pass device/lifecycle gates. Investigate poor physical performance before RN work.
- Next client gate: compare native RN view with Dawn/WebView in real hosts. iOS needs authorized Mac/Xcode/device.
- 01B Linux: clean checkout, pinned Rust/Python/.NET, S1/S2 reproduction, byte/output bounds and portable cancellation/process-tree cleanup, new timing evidence and host limitations. No paid infrastructure without explicit approval.
- Scientific architecture: authoritative state, engine dependencies, physical/visual clocks, hybrid integration, event boundaries, reproducibility and bounded failure policies. Genesis timeline/on-demand rules must not constrain Exodus autonomous colonies.

## Resume next session

Start with this review and current remote branch, not the stale local uncommitted checkpoint. User may review desktop POC and decide whether to approve Android tool setup and supply a device. Codex handles setup/build/test scripts and evidence; user handles permission/license approvals, physical connection and manual interactions; ChatGPT reviews architecture and results. This document is a proposed execution brief, not permission to start automatically.
