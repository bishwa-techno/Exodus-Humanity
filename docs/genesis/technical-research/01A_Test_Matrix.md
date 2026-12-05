# Prompt 01A - test matrix

5 December 2026. Active run `01a-resume-20261205T142234Z`. PASS applies only to the stated environment and scope. No physical mobile acceptance.

| Check | Status | Evidence / limitation |
|---|---|---|
| Existing evidence preservation/timing reconciliation | PASS | Initial run preflight committed/local snapshots; evidence index |
| SDK/NDK/Gradle/toolchain installation | PASS | Resume setup, actual file/version/license inventory; earlier failed attempts retained |
| Shared Rust fmt/clippy/test/native build/WASM check+build | PASS | Resume `validation/native-commands.json`, six command checks on final renderer source |
| Independent JS scene/unit counters | PASS | Resume `validation/js-unit-tests.json`, three tests |
| Full original TypeScript/Playwright regression | BLOCKED / NOT RERUN | Original frontend dependencies missing after quarantine; isolated visual build does not close the gate |
| Current isolated browser visual build/HTTP/assets | PASS within build/serve scope | Current WASM + Vite/React bundles, selection/mode routes and WASM MIME verified; no new automated GPU assertion |
| Browser stop workflow | PASS within controlled check | Token guard rejects unauthenticated stop; registered stop exits/cleans metadata. Timed polling fixes indefinite Windows wait; actual keyboard Ctrl+C not independently exercised |
| Android complete visual launcher | PASS within build/install/launch scope | Both ABIs, APK verification, emulator boot/install, Activity Status ok; skips automated tests/lint/clippy |
| Android metrics tests and clippy | PASS | Three host tests; host and both cross-target clippy checks |
| ARM64 release native link | PASS | Resume timestamped build records; ARM64-only APK proof retained |
| x86-64 release native link | PASS | Final timestamped build record |
| Debug APK build/lint | PASS | Final build record; 0 lint errors, 6 warnings in `validation/final-emulator-apk/lint-findings.json` |
| APK signature, both ABI libraries, 16 KiB ZIP/ELF alignment | PASS | `validation/final-emulator-apk/apk-verification.json`; 11,022,140 bytes |
| Emulator installation/boot/acceleration | PASS | `emulator-setup/emulator-setup.json`; existing WHPX, API36 x86-64 guest |
| First emulator automation attempt | FAIL | `emulator-tests/`: stale export after changing control layout; retained, not erased |
| Corrected emulator functional run | PASS | `emulator-tests-retry1/device-checks.json`: all 32 assertions pass; fresh export required |
| Visible Vulkan scene / debug APK install | PASS (emulator) | Screenshot and initial JSON, medium mesh 1080 x 1920; host-backed Vulkan, no CPU fallback |
| Drag/input proxy | PASS (emulator) | After-drag JSON; proxy is input to native callback, not touch-to-photon |
| Zero-size and recreation | PASS (emulator) | 43 zero-size skips; subsequent submissions; one retained native window |
| Ten background/resume + landscape/portrait cycles | PASS (emulator) | Ten cycle JSONs and lifecycle summary; 0 normal failures, live windows 1 throughout |
| Lifecycle memory observation | RECORDED (emulator) | Sampled PSS peak 58,679,296 bytes (~56 MiB); cycle endpoints ~51.7-53.1 MiB, not monotonic; short run cannot prove absence of leaks |
| Injected device loss and explicit recovery | PASS (emulator) | Error increments failure count once, measurement invalidated; recreation resumes READY/submissions |
| Pinch and quality/scale interactions | NOT RUN as formal checks | Controls implemented; manual checks remain |
| Physical install/basic running | USER-REPORTED WORKING | Manual APK transfer/install via WhatsApp; no recorded phone model/OS/GPU or installed artifact hash |
| Instrumented physical lifecycle/interaction/ABI validation | NOT VALIDATED | No ready ADB phone in observed setup; manual evidence can still be collected |
| Physical 30 s warmup + 300 s x3 / native-browser comparison | NOT RUN | Emulator is not eligible physical performance evidence |
| Displayed frames / touch-to-photon / physical temperature | NOT MEASURED | Remain null/unknown; callback cadence and sampled PSS have distinct meanings |
| S1/S2 science and host fixtures | PRESERVED | Unaffected, not rerun; no broader validation inferred |
| RN/iOS/Linux server/production | DEFERRED | Separate prompts and review gates |

See [report](01A_Android_Feasibility_Report.md), [evidence index](01A_Evidence_Index.md) and [review gate](../decisions/01A_Android_Review_Gate.md).

Latest scope/evidence distinctions are in the [coverage review](01_Feasibility_Coverage_Review.md) and [today's checkpoint](../development-plan/handoffs/01A_Session_Checkpoint_2026-12-05.md).
