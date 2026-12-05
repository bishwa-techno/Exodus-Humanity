# Prompt 01A - Android feasibility

5 December 2026. **APK build and emulator rendering proven; physical-device feasibility and review gate remain open.** No final technology selection or production implementation.

## Scope, authorization and evidence

Work branch: `feasibility/01a-android`; starting HEAD `272624f7e0ff578b853261be8c8b68fbd002a133`. Existing files and six locally modified legacy evidence files were preserved. No commit, merge or push was performed. Production `src/` remains untouched.

The user approved bounded local SDK/NDK/Gradle/Rust setup and SDK licenses, then Android-only continuation after the antivirus screenshots, and subsequently a local emulator: up to an additional 3 GB download / 12 GB disk, with existing Windows acceleration. No driver, Windows-feature, antivirus or cloud changes. No Android Studio or new JDK was installed.

Initial interrupted run: `01a-20261205T134725Z`. Active resume run: `01a-resume-20261205T142234Z`. See [evidence index](01A_Evidence_Index.md) and [test matrix](01A_Test_Matrix.md). Original committed/local evidence snapshots and failed attempts are retained separately. S1/S2 were not rerun because their code was unaffected.

## Antivirus interruption and device availability

The screenshot identified `Other:Malware-gen [Trj]` in the user's npm cache. Its content-addressed SHA-512 path matches the locked TypeScript 7.0.2 package integrity in the web POC lockfile. This identifies the associated package; it does not prove a false positive. The separately shown `pip-install/.../orjson.../quote.../build-script-build.exe` is outside this repository and does not establish an Exodus build detection. No quarantine restore, exclusion or antivirus change was made. TypeScript restoration and dependent full browser regression remain blocked.

After the user explicitly requested Android continuation, the local workflow hold was archived and cleared for that scope. Two phones were visible to Windows as portable/media devices but never as ready ADB devices. No APK was installed by ADB on either phone during those attempts. The user subsequently transferred the APK through WhatsApp, installed it manually and reports that it works; this is user-reported physical smoke, with no recorded device identity/artifact verification or metrics. The user approved emulator functional testing instead. Emulator results cannot establish physical ARM64 loading, mobile performance, thermal behavior or touch latency.

## Implemented prototype and remediation

The shared renderer now reports explicit submitted, reconfigured, timeout, occluded, zero-size and surface-lost outcomes. Suboptimal acquired frames are submitted/presented and released before reconfiguration. Lost surfaces require recreation; Android recreates against its retained window, while desktop/browser require restart/reload. Submitted frames are distinct from callback cadence; displayed frames remain null.

`prototypes/rendering/android` contains a disposable Java SurfaceView host and Rust Vulkan-only renderer using the existing mesh/WGSL/pipeline. It provides drag/pinch, mesh quality, backing-resolution scale, reset/private JSON export, zero-size, recreation and simulated loss controls. JNI uses bounded acknowledged event commands, coalesced camera updates, retained ANativeWindow ownership, one render-owner thread, nonreused handle IDs and stop/join. Java samples PSS/thermal status approximately once per second; no per-frame scene data crosses JNI. Native ownership still requires broader device review.

The global `**/bin/` ignore rule had hidden Rust desktop source. It is narrowed to the generated .NET path; `core/src/bin/desktop.rs` must be included in eventual review/commit.

## Validated tool setup and packaging

Experimental pins: existing Rust 1.91.1 and JDK 21.0.9; Gradle 8.13 / AGP 8.13.2; compile/target API 36, minimum API 26; build-tools 36.0.0; NDK 30.0.16248370; platform-tools 37.0.3. ARM64 and x86-64 libraries are packaged in one debug APK. Pins, official source URLs and checksums are in `prototypes/rendering/android/toolchain.json` and run inventory. Gradle wrapper distribution checksum and dependency verification metadata are retained. The disposable debug key stays ignored under `.local/`.

The initial SDK compatibility wrapper split package arguments and returned 0 while tools were absent. Setup now invokes the direct Android CLI with slash package paths and checks required files. The corrected setup completed. Java uses the existing Windows root trust store per process, with TLS verification retained. Local SDK path escaping and a stale lint cache issue were corrected. Fresh lint, release native linking, APK signing and 16 KiB ZIP/ELF checks pass. Lint warnings remain development-shell issues, not production readiness evidence.

## Emulator functional tests

The approved API 36 Google APIs x86-64 AVD is `Genesis_01A_API36`, stored under `.local/avd/`. Existing WHPX acceleration and host GPU Vulkan are used. A real native scene was captured at 1080 x 1920 with the medium mesh. This is guest Android functional evidence using the host GPU, not a phone benchmark.

The first test attempt incorrectly accepted a stale export after dynamic status text moved control positions. Its FAIL and artifacts remain in `emulator-tests/`. Status layout is now fixed-height and automation rejects exports with unchanged run IDs. Corrected results are kept separately in `emulator-tests-retry1/`; consult its `device-checks.json` for individual outcomes. Ten pause/resume plus landscape/portrait cycles, zero-size, recreation, input and simulated loss/recovery are the functional checks. All 32 corrected assertions passed, including ten cycles. Normal cycles recorded zero failures and one live native window throughout. Sampled PSS peaked at 58,679,296 bytes (about 56 MiB); cycle endpoints were about 51.7-53.1 MiB and did not increase monotonically. This short functional observation cannot establish freedom from memory leaks. Injected loss produced the expected single failure, invalidated measurement and recovered with recreation. No sustained benchmark was requested from the emulator.

## Open gates

Physical installation and basic running have been reported by the user; instrumented ABI/device/artifact verification, documented visible-scene/interactions, lifecycle stress and equal-resolution native/browser performance comparison remain open. Required physical measurement is 30 s warmup + 300 s, three repetitions where practical, with cadence, submitted/skipped counts, PSS, thermal/power context and input proxy limitations. Emulator cadence/PSS are diagnostic only. Full original TypeScript/Playwright regression remains blocked by the quarantined npm dependency. Current WASM plus Vite/React visual builds and HTTP/assets are verified through an isolated runtime excluding TypeScript/Playwright; this restores interactive viewing, not complete current GPU/typecheck regression. RN/Dawn/WebView, iOS and Linux/server work remain separate prompts. 01A requires evidence review before closure.


## End-of-day review and visual workflows

The [coverage review](01_Feasibility_Coverage_Review.md) maps the incomplete architecture feasibility obligations. The [5 December checkpoint](../development-plan/handoffs/01A_Session_Checkpoint_2026-12-05.md) records complete browser/Android visual launchers, graceful browser shutdown fix, user phone smoke and sanitized current visual evidence. Android visual mode builds/verifies/boots/installs/opens the scene but skips tests/clippy/lint; it does not replace the earlier full-check run. No production or final stack approval.
