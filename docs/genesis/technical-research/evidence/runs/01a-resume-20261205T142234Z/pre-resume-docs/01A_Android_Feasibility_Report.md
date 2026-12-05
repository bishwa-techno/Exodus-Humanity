# Prompt 01A — Android feasibility, work in progress

Date: 5 December 2026. Status: **BLOCKED — unresolved user-reported antivirus alert; no Android device result or approval to close 01A.**

## Scope and current state

The user authorized executing `prototypes/platform-feasibility/01A_Android_Feasibility_and_Review_Gate.md`, then explicitly approved local Android tools/licenses within 3 GB download / 8 GB disk, reusing the JDK, with no Android Studio/emulator, driver changes, global installs or cloud resources. The user also authorized the debug POC install/run and sanitized device diagnostics. Starting HEAD was `272624f7e0ff578b853261be8c8b68fbd002a133`; work branch is `feasibility/01a-android`. Nothing was committed, pushed or merged. The reviewed remote branch was fetched without pulling over local changes.

Run: [01a-20261205T134725Z](evidence/runs/01a-20261205T134725Z/manifest.json). Original committed and locally modified evidence were copied separately under `preflight/head/` and `preflight/working/`, with the initial report/matrix. S1/S2 were not rerun. Existing modified legacy files remain preserved. New tests write into the run directory rather than replacing Prompt 00 results.

## Security interruption

The user reported a “Malware-gen Trojan” antivirus alert while connecting the phone. Read-only inventory found Norton 360 and Windows Defender registered. The exact detection name, flagged path, time and action are unavailable; no conclusion about malware or a false positive is justified. No APK had been installed, signed or built by this task. Android execution/downloads and device installation were put on hold. No antivirus settings, exclusions or quarantined files were changed. An ignored local `.local/01a-security-hold.json` guard makes the Android setup/build scripts refuse further work until the hold is explicitly resolved after identification.

Read-only checks show the CLI ZIP matches its official SHA-1 metadata and the Gradle ZIP matches its official SHA-256. This identifies those archive bytes, **not the unknown flagged file**, and does not establish that the alert is harmless. See [security checkpoint](evidence/runs/01a-20261205T134725Z/security-checkpoint.json) and [hold](evidence/runs/01a-20261205T134725Z/security-hold.json). The NDK archive was not downloaded: its required files were absent because installation was incomplete, not because quarantine was established.

An existing event may be recoverable in Norton through Security → Security History, then its event details; see [Norton's instructions](https://support.norton.com/sp/en/us/home/current/solutions/v20240108181911461), accessed 5 December 2026. Record the exact file path, detection and action. Do not restore/exclude it or disable protection merely to continue the POC.

## Implemented remediation and prototype source

- Shared core returns explicit submission, timeout/occlusion, zero-size, reconfiguration and lost-surface outcomes. Suboptimal frames are submitted/presented before configuration. `displayed_frames` remains null; queue submission is not compositor evidence.
- The final lost-surface change returns a recreation-required outcome rather than configuring an invalid surface. Android source drops/rebuilds the renderer against its retained window; desktop/browser require restart/reload for this condition. These last edits were **not rerun after the alert**. The pinned [wgpu surface contract](https://docs.rs/wgpu/30.0.2/wgpu/struct.Surface.html) prohibits reconfiguration with a live acquired texture; local pinned source separately specifies recreation for `Lost`.
- JS baseline remains independent; JS/Rust browser counters now distinguish submitted/skipped/reconfigured/lost surface frames from rAF cadence. Browser evidence can be directed into a run-specific directory.
- Added `prototypes/rendering/android`: standalone Java SurfaceView shell, bounded JNI event commands, Rust render-owner thread, shared Rust mesh/WGSL/pipeline, Vulkan-only creation, quality/pixel controls, camera drag/pinch, reset/export, zero-size, surface recreation and loss controls. It is source under development, **not a runnable/validated APK**.
- Intended ownership: ANativeWindow reference acquired from Surface, retained by an Arc owner, GPU resources used on one Rust thread, acknowledged detach before release, nonreused handle IDs, stop/join, and stale callback checks in Java. Touch updates are coalesced; Java polls diagnostics ~1 Hz rather than sending per-frame state. Unsafe native-window ownership still needs review and device validation.
- Metrics buffers are bounded. Native callback cadence is distinct from GPU/display timing; thermal temperatures and ambient conditions remain null. Java source samples PSS and thermal status when available, but no actual measurements have been collected.
- Corrected the broad `**/bin/` ignore rule to the .NET generated bin path. It had also hidden the Rust `core/src/bin/desktop.rs` source from Git. That source must be included when this work is eventually reviewed/committed.

## Setup observations and failures

Pinned proposed combination: existing JDK 21.0.9; AGP 8.13.2 / Gradle 8.13; compile/target API 36, min API 26; build-tools 36.0.0; NDK 30.0.16248370; ARM64 Rust 1.91.1. Direct versions, archive checksums and official metadata are in `prototypes/rendering/android/toolchain.json`. AGP and Gradle compatibility was researched; **the entire combination has not been built successfully**. [AGP table](https://developer.android.com/build/releases/agp-8-13-0-release-notes), [Gradle Java 21 support](https://docs.gradle.org/8.5/release-notes.html), [NDK r30](https://github.com/android/ndk/releases/tag/r30), accessed 5 December 2026.

Installed: CLI 24 archive, platform-tools 37.0.3, Rust ARM64 target, Gradle 8.13 and generated checksum-pinned wrapper. Gradle's URL validation initially failed; using the existing Windows root certificate store for Java allowed wrapper creation. TLS verification was retained. No new JDK was installed. CLI24's deprecated sdkmanager wrapper automatically unpacked Android CLI and accepted the authorized SDK terms; its behavior and output are preserved in [installation log](evidence/runs/01a-20261205T134725Z/setup/installation.json).

**Installer defect identified:** semicolon package arguments were split by the compatibility wrapper; it printed missing packages but returned 0. The script initially mistook that exit code for complete setup. API platform/build-tools/NDK were not installed. ARM64 clippy typechecking passed, then release linking failed because the NDK linker was absent. This is separate from the unexplained antivirus alert. Script source now uses documented direct `android --no-metrics --sdk=… sdk install` slash paths and verifies required files after the command; that correction is not executed/validated yet. [Current SDK command reference](https://developer.android.com/tools/agents/android-cli/commands/sdk) documents the syntax. No Android init/agent skill install was requested or intentionally run.

Browser dependency restoration with a new project-local npm cache failed with ECONNRESET. Typecheck/build/browser commands then failed because their tools were missing; the JS unit tests passed at that attempt. No successful final browser regression is claimed. Logs are retained instead of overwriting historical successes.

## Evidence and open gates

See [01A test matrix](01A_Test_Matrix.md) for exact PASS/FAIL/BLOCKED/NOT RUN distinctions. Initial shared/native/WASM checks passed before the final lost-surface adjustment; Android metrics tests and cross-target clippy passed, linking failed, APK/lint/device/performance checks are unrun. No phone was re-enumerated after the alert; the user reports it is connected, while initial pre-alert enumeration found no devices. No serial/account identifiers were saved in public evidence.

Before continuing: identify/resolve the alert; review tool provenance; explicitly clear the local execution hold only when appropriate; finish SDK setup with actual file/version checks; restore npm; rerun the affected final source checks; link/package/lint the APK; then test the authorized phone. Run ten pause/resume and rotation cycles, recreation, zero-size, touch, loss/recovery and handle/memory trend checks. Only then collect equal-resolution 30 s warmup / 300 s / three-repeat device results and compare browser paths where practical. No current result supports a mobile performance claim, RN implementation, final stack approval or production work.
