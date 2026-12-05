# Prompt 01A - Android and emulator handoff

Saved 5 December 2026 (Asia/Calcutta). **Bounded Android/emulator proof complete; broader architecture feasibility remains incomplete.** Read [today's checkpoint](01A_Session_Checkpoint_2026-12-05.md) and the [requirements coverage review](../../technical-research/01_Feasibility_Coverage_Review.md) for the latest visual-launcher, phone-smoke and shutdown findings.

Branch `feasibility/01a-android`, unchanged HEAD `272624f7e0ff578b853261be8c8b68fbd002a133`. Changes are uncommitted/unpushed; preserve tracked/untracked work and the six pre-existing modified legacy evidence files. No reset/clean/merge. Production `src/` untouched. Read root AGENTS and the architecture/product baseline, then [report](../../technical-research/01A_Android_Feasibility_Report.md), [matrix](../../technical-research/01A_Test_Matrix.md), [evidence index](../../technical-research/01A_Evidence_Index.md) and [review gate](../../decisions/01A_Android_Review_Gate.md).

## Completed

- Corrected shared renderer outcome accounting and acquired-texture release/reconfigure order. Lost requires recreation. Six native/WASM command checks and three JS unit tests pass on final renderer source.
- Built standalone Java/JNI/Rust Vulkan POC; three metrics tests, cross-clippy and release linking pass for ARM64 and x86-64. Final dual-ABI debug APK builds, signs, passes lint (0 errors/6 warnings) and 16 KiB ZIP/ELF alignment.
- Installed API36 x86-64 emulator with existing WHPX and host Vulkan. All 32 corrected functional assertions pass: visible scene, drag proxy, zero-size, recreation, ten pause/resume and rotation cycles, injected device loss/recovery. One live native window and zero normal failures throughout cycles; expected injected loss increments failures once. No physical performance claim.
- First functional automation failure retained. Dynamic text shifted tap targets; fixed status height and fresh-export checks prevent stale JSON being accepted.
- Setup scripts now validate actual SDK files rather than trust the deprecated wrapper's false-success exit. Gradle/JDK use existing Windows trust per process without disabling TLS.

## Permissions and security context

User approved local Android SDK/NDK/Gradle/Rust targets/licenses within original 3 GB download/8 GB disk, then emulator functional work within additional 3 GB/12 GB. No Studio, drivers, Windows-feature, system antivirus or cloud changes. Existing JDK reused. User authorized only this debug POC install/run/diagnostics. Neither phone became a ready ADB device during our USB attempts, so no ADB install was performed on a phone. The user later transferred the APK through WhatsApp and reports successful installation/run. This is user-reported smoke; instrumented physical lifecycle/performance evidence is still absent.

Norton screenshot identifies a TypeScript 7.0.2 npm-cache integrity object as `Other:Malware-gen [Trj]`. No false-positive finding is justified. The separate pip/orjson build-script path is outside this repo. After identification the user explicitly authorized Android-only continuation; the old workflow hold was archived and cleared for that scope. Quarantine was not restored, AV exclusions/settings were not changed. The full original TypeScript/Playwright regression stays BLOCKED. Current Vite/React visual builds now work through an isolated runtime excluding TypeScript and Playwright; build/route checks are distinct from automated GPU/runtime verification. Do not reinstall or restore the flagged dependency merely to make a check green.

## Paths and repeatable commands

Active evidence: `docs/genesis/technical-research/evidence/runs/01a-resume-20261205T142234Z/`. Original interrupted run `01a-20261205T134725Z` retains original committed/local snapshots. Pre-resume documents are archived separately. `.local/01a-run.txt` stores the active ID. Raw emulator logs remain private/ignored.

[Android README](../../../../prototypes/rendering/android/README.md) contains viewing, build, verification and test commands. AVD `Genesis_01A_API36`; SDK `.local/android-sdk`; AVD data `.local/avd`; Gradle cache `.local/gradle-home`; local debug signing key `.local/android-debug.keystore`. Generated dual-ABI APK: `prototypes/rendering/android/app/build/outputs/apk/debug/app-debug.apk`. Final hash is recorded in the evidence index. Experimental tool pins are in `toolchain.json`. The emulator was left running with the POC visible for inspection. Two stuck browser visual servers were stopped; the shutdown fix adds timed polling and `browser-stop.bat`. Process state can change; inspect/reuse the named AVD rather than assuming a live instance.

The global `**/bin/` ignore was narrowed; previously hidden Rust `prototypes/rendering/core/src/bin/desktop.rs` is now untracked and must accompany an eventual reviewed commit. Generated binaries, SDKs, keys and caches remain ignored. No commit/push is part of this continuation.

## Next steps

1. Inspect current status and preserve all work; review the report and final emulator evidence. 01A is not accepted merely because the APK/emulator passed.
2. With a ready authorized physical ADB phone, run ARM64 install/visible rendering, drag/pinch, zero-size/recreation, ten lifecycle cycles and memory observations. No driver changes were authorized. Keep identifiers private.
3. Collect physical native metrics with 30 s warmup/300 s measurement, three repetitions where practical, then compare browser JS/WASM at equal mesh/backing resolution when its dependency issue is resolved. Physical temperatures/display timing remain unknown unless independently measured. Emulator cadence is not phone performance.
4. Use the complete visual launchers in the checkpoint for interactive viewing. Resolve the quarantined dependency through a reviewed provenance/security decision before full original frontend restoration/regression. Current isolated visual builds are available; keep historical failures.
5. Seek evidence review before closing 01A or starting RN/Dawn/WebView work. iOS and Linux/server 01B remain independent workstreams; no cloud provisioning or production stack approval.
