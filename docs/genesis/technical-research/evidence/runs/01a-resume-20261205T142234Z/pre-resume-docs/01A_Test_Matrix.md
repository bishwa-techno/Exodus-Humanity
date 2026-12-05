# Prompt 01A — test matrix at security hold

5 December 2026. Owner: Codex for automated checks; user + Codex for authorized device work. Environment: existing Windows/JDK/Rust workstation. Run evidence: [01a-20261205T134725Z](evidence/runs/01a-20261205T134725Z/manifest.json). **No Android gate is closed.** Historical PASS is not a final-source PASS after subsequent edits.

| Check | Expected / observed | Status | Evidence / next action |
|---|---|---|---|
| Preserve initial evidence | Separate HEAD and local copies created | PASS | `preflight/head`, `preflight/working`; legacy inputs unchanged |
| Initial renderer regression | fmt/clippy/tests/release/WASM/native, six commands exit 0 | PASS for tested revision | [native commands](evidence/runs/01a-20261205T134725Z/validation/native-commands.json); later lost-surface edits need rerun |
| Final lost-surface and counter changes | Skip submission accounting and recreate instead of configure | NOT RUN | Static changes made after discovering pinned Lost contract; rerun Rust/JS/browser checks after hold resolution |
| Android metrics unit tests | Three numerical/count/window/bounds tests | PASS for tested revision | Android build attempt JSON in validation; last outcome-range edit needs rerun |
| Android host clippy | Warnings denied | PASS for tested revision | Build attempt JSON; initial derivable-Default lint fixed |
| ARM64 clippy | Android JNI/core typechecking | PASS for tested revision | Build attempt JSON; not native linking or device proof |
| ARM64 release linking | Complete native .so | FAIL | NDK linker missing due incomplete SDK install; no quarantine attribution |
| CLI and Gradle ZIP hashes | Match official published metadata | PASS | [security checkpoint](evidence/runs/01a-20261205T134725Z/security-checkpoint.json); unknown flagged file remains unidentified |
| Gradle wrapper generation | Version/checksum-pinned wrapper | PASS | Installation log, after initial URL-validation failure; no app build |
| Android platform/build-tools/NDK setup | Required versions and executable files present | FAIL / incomplete | sdkmanager printed missing packages but exit 0; only CLI/platform-tools installed. Corrected direct CLI script NOT RUN |
| New npm cache install | Locked dependency restoration | FAIL | [web commands](evidence/runs/01a-20261205T134725Z/validation/web-commands.json), ECONNRESET |
| Web typecheck/build/browser | Tools and actual JS/WASM checks | FAIL due missing dependencies | Same log; final-source status remains unverified |
| JS unit tests | Existing mesh/statistics plus frame-count test | PASS for tested revision | Same log; outcome 7 extension came later |
| APK assemble/lint/signature/16 KiB alignment | Build APK and validate packaging | NOT RUN | Link/setup prerequisites failed; no APK/debug key produced |
| Physical device enumeration after connection | Authorized model/OS/ABI, no public serial | BLOCKED | User reports connected; antivirus alert intervened before re-enumeration |
| Device install/run/visible Vulkan frame | Authorized APK visible on physical GPU | BLOCKED | No APK installed by this task |
| Rotation/pause/resume x10 and recreation | No crash/stale callback/unbounded handles | NOT RUN | Needs validated APK and resolved execution hold |
| Drag/pinch/quality/zero-size/loss | Interaction and recovery on device | NOT RUN | Controls implemented in unvalidated source only |
| Sustained native/browser metrics | Comparable backing resolution, 30 s + 300 s, three repetitions | NOT RUN | No metrics fabricated; memory/thermal/device benchmark remains open |
| S1/S2 | Preserve unrelated scientific/host evidence | NOT RUN in 01A | Inputs archived; host hardening belongs to 01B |

Exact attempt filenames are timestamped under `validation/`; failed attempts remain. The legacy host/science/native/web JSON files describe earlier runs and are not the authoritative status of this unfinished change. No new CI, clean-checkout test, RN, iOS, cloud or final technology selection occurred.
