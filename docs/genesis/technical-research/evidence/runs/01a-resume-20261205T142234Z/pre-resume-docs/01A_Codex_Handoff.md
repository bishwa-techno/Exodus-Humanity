# Prompt 01A — interrupted Android feasibility handoff

Saved 5 December 2026. **Work in progress, blocked by an unidentified user-reported antivirus alert. Do not automatically resume Android execution.**

Branch `feasibility/01a-android`; starting/current HEAD `272624f7e0ff578b853261be8c8b68fbd002a133`. No commit, push, merge or reset. Initial six modified legacy evidence files were preserved, with separate committed/local snapshots under `docs/genesis/technical-research/evidence/runs/01a-20261205T134725Z/preflight/`. Run ID is also in ignored `.local/01a-run.txt`.

Read [Android report](../../technical-research/01A_Android_Feasibility_Report.md), [matrix](../../technical-research/01A_Test_Matrix.md), [evidence index](../../technical-research/01A_Evidence_Index.md), original 01A prompt under prototypes, root AGENTS and architecture/product references.

## Authorization and interruption

User approved 01A, local SDK/NDK/Gradle/Rust target downloads/licenses within 3 GB network / 8 GB disk, reusing JDK, no Studio/emulator/global installs/drivers/cloud. User approved installing/running only this debug POC and sanitized device diagnostics. After initial adb enumeration returned zero devices, user connected a device and reported a “Malware-gen Trojan” alert. Read-only inventory finds Norton 360 and Defender; exact file/detection/action are unknown. User cannot currently retrieve the pop-up. No APK has been installed or built by this task. No exclusions, restores, protection changes or further Android executions were performed after the alert.

The local `.local/01a-security-hold.json` file prevents setup/build scripts running. Do not delete it automatically. First identify the alert via Norton Security History, verify the exact file/source/hash and action, and resolve it appropriately with the user. Official archive hashes matching does not prove the flagged file safe. Device serials must remain private.

## Saved work

- Core frame outcomes and suboptimal presentation/reconfigure order; zero-size state; final Lost outcome requires surface recreation. Browser counters distinguish submissions/skips/reconfiguration, and displayed frames are unknown.
- Android source under `prototypes/rendering/android`: Java SurfaceView, JNI bridge, native worker, retained native-window ownership, camera/quality, bounded metrics, lifecycle/zero/loss controls, private JSON save. It has not been packaged or device-tested.
- Pin file, actual Gradle wrapper, Android Rust Cargo.lock and setup/build scripts. Generated binaries/cache/signing paths remain ignored. No key or APK generated before failed native linking.
- Run-specific evidence routing/timestamps, project-local npm cache, and stronger log path redaction. Corrected a global `**/bin/` rule that hid the Rust desktop adapter source; that source now needs inclusion in the eventual reviewed commit.

## Actual outcomes / remaining checks

Six initial shared/native/WASM checks passed; Android metrics unit tests and ARM64 clippy passed. Initial metrics clippy issue fixed. Native release link failed: NDK/platform/build-tools were never installed. SDK CLI24's deprecated sdkmanager shim split package arguments and returned 0 despite missing packages. Only CLI/platform-tools, Gradle wrapper and Rust ARM64 target were installed. Source installer now uses direct documented slash-path Android CLI calls plus required-file validation, but **has not been rerun**. Wrapper generation initially failed URL validation, then worked using Java Windows root trust with TLS enabled.

Browser locked install in a new cache failed ECONNRESET; subsequent tools were missing. JS unit tests passed at that attempt. The final Lost/counter changes came later and remain unverified after the alert. Do not present old passing evidence as passing final source. S1/S2 were deliberately not rerun.

After security resolution, first inspect current Git diff/status and preserve all existing evidence. Review the untested script changes, then execute with a NEW run directory (examples only, not current permission to bypass the hold):

```powershell
cd D:\Exodus\Exodus-Humanity
# Replace <new-run> with a unique directory; SDK licenses already approved for this scope.
python scripts/feasibility/android_setup.py --install --accept-sdk-licenses --evidence-dir docs/genesis/technical-research/evidence/runs/<new-run>/setup
# Format reviewed changed Rust source before the checks if necessary.
python scripts/feasibility/run.py --suite native --evidence-dir docs/genesis/technical-research/evidence/runs/<new-run>/validation
python scripts/feasibility/run.py --suite web --evidence-dir docs/genesis/technical-research/evidence/runs/<new-run>/validation
python scripts/feasibility/android_build.py --bootstrap-locks --evidence-dir docs/genesis/technical-research/evidence/runs/<new-run>/validation
```

The corrected SDK command must prove android.jar/build tools/NDK linker presence and exact versions, not merely exit 0. Check installer budget and native owner/drop ordering; compile/link APK, lint, dependency verification and 16 KiB alignment. Re-enumerate the authorized physical phone without exporting serials. Device automation scripts and physical performance evidence are not yet provided; finish them only after the APK works. Test ten lifecycle/rotation cycles, zero size, input, loss/recreate, window counts and memory trend. Measurement remains 30 s warmup + 300 s, three repetitions where practical and no displayed-frame/touch-to-photon claim from callback timing.

01A cannot close until the evidence is reviewed. RN/iOS/Linux-server work and production architecture remain separate gates. No cloud resources were provisioned and no final technology choice was approved.
