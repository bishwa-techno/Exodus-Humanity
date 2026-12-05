# Prompt 01A ? evidence identity and reconciliation

5 December 2026. Run `01a-20261205T134725Z`, starting HEAD `272624f7e0ff578b853261be8c8b68fbd002a133`. Distinct committed/local observations are retained rather than relabeled as one run. The initial status/manifest and separate byte copies live in [the run directory](evidence/runs/01a-20261205T134725Z/manifest.json).

## Scientific/host timing sources (milliseconds)

| Source snapshot | SciPy runtime | Rust 4096 compute range | Host startup | Valid HTTP | Timeout response |
|---|---|---|---|---|---|
| Committed HEAD 272624f | 10.5475 | 0.2392?0.3614 | 634.3724 | 39.8956 | 2033.2216 |
| Local working files at 01A start | 10.6151 | 0.2436?0.2457 | 1673.8003 | 39.6189 | 2047.6734 |

Both source snapshots report S1/S2 PASS for their declared fixture. They do not carry unique execution IDs in the legacy files. The older report prose describes yet another timing set whose original JSON was not identified; it is preserved in `preflight/00_Platform_Feasibility_Report.md` and labeled historical in the report. No current timing or benchmark claim is inferred from that prose. S1/S2 were not rerun for Android work.

## Paths and interpretation

- `preflight/head/`: file bytes obtained from starting HEAD, not a new test execution.
- The byte-preserved Markdown report/matrix in `preflight/` retain hyperlinks relative to their original `docs/genesis/technical-research/` location. They are archival inputs, not relocated live documentation; static link checks use that original base.
- `preflight/working/`: local evidence at task start, including the user's changed files and failed web results. Originals at the legacy root remain unchanged by 01A.
- `setup/installation.json`: appended setup attempts, including missing-package messages and initial Gradle URL-validation failure. An exit 0 did not establish complete SDK installation.
- `validation/native-commands.json`: initial shared renderer checks, before the final lost-surface changes. Their earlier PASS is not final-source validation.
- `validation/web-commands.json`: attempted local-cache npm restore and dependent commands; install ECONNRESET, missing tools, unit test PASS at that source revision.
- `validation/android-build-*.json`: timestamped attempts; cross-clippy PASS, native release link FAIL from absent linker; no APK was produced.
- `security-checkpoint.json` and `security-hold.json`: read-only observations and unresolved alert, not a false-positive determination.

Future `run.py` calls default to a fresh timestamp/UUID directory; explicit evidence directories must also be unique per attempt when preserving failures. Browser output follows `GENESIS_EVIDENCE_DIR`; camera/metrics exports now distinguish submissions from callback cadence. Do not rerun unrelated S1/S2 just to obtain newer numbers.


## Authorized Android resume and emulator results

Run directory: `evidence/runs/01a-resume-20261205T142234Z/`. `resume-authorization.json`, `prior-security-hold.json` and `emulator-authorization.json` preserve the permission transitions. Pre-resume reports/handoff were copied under `pre-resume-docs/`; their links retain their original document base.

- `setup/installation.json`: corrected setup attempts and success; do not interpret earlier command exit codes as proof of installed tools.
- `android-version-license-inventory.json`, `sdk-archive-checks.json`: installed SDK and provenance observations.
- `validation/native-commands.json`: final shared renderer native/WASM checks, all six PASS. Its legacy envelope says `run_id: validation`; the enclosing timestamped run path identifies this execution. This metadata limitation is not a separate run.
- `validation/js-unit-tests.json`: three passing dependency-free Node tests; not a successful TypeScript/browser build.
- `validation/android-build-*.json`: chronological build attempts, including failures and final passes for ARM64 and x86-64.
- `validation/arm64-only-apk-verification.json`: preserved earlier ARM64 artifact; distinct from the final dual-ABI APK.
- `validation/final-emulator-apk/apk-verification.json`: final APK SHA-256 `c98c1bdba43bee8302d3b1df5cbb44b86c56e5beb6b5b50f3405633e7a063154`, 11,022,140 bytes; both libraries, signature and alignment checks PASS.
- `emulator-candidates.json`, `emulator-setup/`, `emulator-reuse-check/`: approved image sizes, setup/boot and safe reuse of the named test AVD.
- `emulator-tests/`: failed first functional attempt with a stale JSON export. Preserved as failed evidence.
- `emulator-tests-retry1/device-checks.json`: 32/32 PASS after stable control layout and fresh-export enforcement. Includes ten lifecycle cycles, zero-size, recreation, input and injected loss/recovery. Screenshot `native-scene.png` was visually inspected.
- `emulator-tests-retry1/lifecycle-summary.json`: bounded PSS/window-count observations, not a phone memory benchmark or leak proof.

Raw private emulator logs stay ignored under `.local/` because they can contain ADB key/instance identifiers. Public device evidence omits serial/account IDs. No emulator timing is accepted as physical performance. The npm TypeScript quarantine remains unresolved and was not restored or excluded.


## 5 December visual workflows and end-of-day review

Run `01a-session-review-20261205T165834Z` contains [manifest](evidence/runs/01a-session-review-20261205T165834Z/manifest.json), pre-review document snapshots, browser build/HTTP/isolated-package records, sanitized latest Android visual build/install/launch and `session-observations.json`. Phone smoke is explicitly user-reported. Browser graceful shutdown checks are recorded from this session's tool output; no fresh GPU performance or actual keyboard Ctrl+C assertion is invented. Raw `.local/` ADB keys, session tokens and signing material are excluded. Archival Markdown copies retain links relative to their original documents. See [coverage review](01_Feasibility_Coverage_Review.md) and [checkpoint](../development-plan/handoffs/01A_Session_Checkpoint_2026-12-05.md).
