# Prompt 01A - Android and emulator handoff

Saved 5 December 2026 (Asia/Calcutta). **Android APK/emulator functional work is complete; physical-device and browser regression gates remain open.**

Branch `feasibility/01a-android`, unchanged HEAD `272624f7e0ff578b853261be8c8b68fbd002a133`. Changes are uncommitted/unpushed; preserve tracked/untracked work and the six pre-existing modified legacy evidence files. No reset/clean/merge. Production `src/` untouched. Read root AGENTS and the architecture/product baseline, then [report](../../technical-research/01A_Android_Feasibility_Report.md), [matrix](../../technical-research/01A_Test_Matrix.md), [evidence index](../../technical-research/01A_Evidence_Index.md) and [review gate](../../decisions/01A_Android_Review_Gate.md).

## Completed

- Corrected shared renderer outcome accounting and acquired-texture release/reconfigure order. Lost requires recreation. Six native/WASM command checks and three JS unit tests pass on final renderer source.
- Built standalone Java/JNI/Rust Vulkan POC; three metrics tests, cross-clippy and release linking pass for ARM64 and x86-64. Final dual-ABI debug APK builds, signs, passes lint (0 errors/6 warnings) and 16 KiB ZIP/ELF alignment.
- Installed API36 x86-64 emulator with existing WHPX and host Vulkan. All 32 corrected functional assertions pass: visible scene, drag proxy, zero-size, recreation, ten pause/resume and rotation cycles, injected device loss/recovery. One live native window and zero normal failures throughout cycles; expected injected loss increments failures once. No physical performance claim.
- First functional automation failure retained. Dynamic text shifted tap targets; fixed status height and fresh-export checks prevent stale JSON being accepted.
- Setup scripts now validate actual SDK files rather than trust the deprecated wrapper's false-success exit. Gradle/JDK use existing Windows trust per process without disabling TLS.

## Permissions and security context

User approved local Android SDK/NDK/Gradle/Rust targets/licenses within original 3 GB download/8 GB disk, then emulator functional work within additional 3 GB/12 GB. No Studio, drivers, Windows-feature, system antivirus or cloud changes. Existing JDK reused. User authorized only this debug POC install/run/diagnostics. Neither physical phone ever became a ready ADB device, so neither received the APK.

Norton screenshot identifies a TypeScript 7.0.2 npm-cache integrity object as `Other:Malware-gen [Trj]`. No false-positive finding is justified. The separate pip/orjson build-script path is outside this repo. After identification the user explicitly authorized Android-only continuation; the old workflow hold was archived and cleared for that scope. Quarantine was not restored, AV exclusions/settings were not changed. Full TypeScript/Vite/browser regression stays BLOCKED. Do not reinstall or restore the flagged dependency merely to make a check green.

## Paths and repeatable commands

Active evidence: `docs/genesis/technical-research/evidence/runs/01a-resume-20261205T142234Z/`. Original interrupted run `01a-20261205T134725Z` retains original committed/local snapshots. Pre-resume documents are archived separately. `.local/01a-run.txt` stores the active ID. Raw emulator logs remain private/ignored.

[Android README](../../../../prototypes/rendering/android/README.md) contains viewing, build, verification and test commands. AVD `Genesis_01A_API36`; SDK `.local/android-sdk`; AVD data `.local/avd`; Gradle cache `.local/gradle-home`; local debug signing key `.local/android-debug.keystore`. Generated dual-ABI APK: `prototypes/rendering/android/app/build/outputs/apk/debug/app-debug.apk`. Final hash is recorded in the evidence index. Experimental tool pins are in `toolchain.json`. The emulator was left running with the POC visible for user inspection; reuse the named AVD instead of launching another instance.

The global `**/bin/` ignore was narrowed; previously hidden Rust `prototypes/rendering/core/src/bin/desktop.rs` is now untracked and must accompany an eventual reviewed commit. Generated binaries, SDKs, keys and caches remain ignored. No commit/push is part of this continuation.

## Next steps

1. Inspect current status and preserve all work; review the report and final emulator evidence. 01A is not accepted merely because the APK/emulator passed.
2. With a ready authorized physical ADB phone, run ARM64 install/visible rendering, drag/pinch, zero-size/recreation, ten lifecycle cycles and memory observations. No driver changes were authorized. Keep identifiers private.
3. Collect physical native metrics with 30 s warmup/300 s measurement, three repetitions where practical, then compare browser JS/WASM at equal mesh/backing resolution when its dependency issue is resolved. Physical temperatures/display timing remain unknown unless independently measured. Emulator cadence is not phone performance.
4. Resolve the quarantined web dependency through a user-reviewed provenance/security decision before full frontend install/typecheck/build/browser reruns. Keep historical failures.
5. Seek evidence review before closing 01A or starting RN/Dawn/WebView work. iOS and Linux/server 01B remain independent workstreams; no cloud provisioning or production stack approval.
