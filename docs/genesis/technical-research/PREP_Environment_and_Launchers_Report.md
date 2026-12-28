# PREP environment and common launcher foundation report

28 December 2026 (Asia/Calcutta). **Native PREP execution complete; ready for user/architecture review. R0 has not started.**

The user invoked PREP and the common contract. Handoffs were read chronologically:2December00,5December01A,12December01D,27December01B,then Science Simulator context; current architecture v0.2 and plan v0.1 were loaded. Existing prompt location`GenesisScienceSimulatorPrompts/science/`was retained. Work started clean on main`2bc861d55890b261e8c8b4328c9bcd7a9a3e472a`, then isolated on`feasibility/science-prep`. No commit/push/merge or new scientific implementation.

## Results and evidence

| Evidence layer | Executed result | Scope |
|---|---|---|
| Final registered suite |43 PASS,0 FAIL,0 BLOCKED,0 NOT RUN |18offline launcher tests,4unit command checks,3reference commands,16managed lifecycle tests,2legacy regression commands |
| Nested01B host regression |29 PASS |Included in the43-level command results, not43additional tests |
| Nested01B jobs regression |16 PASS |Included through its command result; bounded cancellation/retention/shutdown |
| Actual Windows command workflow |22 expected outcomes PASS |Includes positive and deliberately unsupported/invalid requests; not visual/container feature passes |
| Repaired readiness stress |5 two-instance cycles PASS |Verified kept user instance and cleaned only the other; no survivors |
| Native/Windows equivalence |PASS |Bare native command sees the Windows-started instance without workspace override |
| Clean rebuild |PASS |New native checkout/output, same final reviewed source, cached dependencies; no old outputs deleted |
| Windows localhost health/calculation |PASS |Actualhealth`{"status":"ok","smokeOnly":true}`and4096-step legacy result |
| Container parity |PASS local PREP after user-authorized Docker update |22 container checks; see [Docker report](PREP_Docker_Profile_Report.md); no production claim |
| Scientific Test Bench/visual observation |NOT AVAILABLE / NOT RUN |R1 not implemented; noGPU/device observation claimed |

[Final suite](evidence/runs/prep-20261228T140935Z-4c8006/summary.json), [master manifest](evidence/runs/prep-20261228T134326Z/manifest.json), [Windows commands](evidence/runs/prep-20261228T134326Z/windows-command-checks.json), [stress](evidence/runs/prep-20261228T134326Z/readiness-stress.json), [native equivalence](evidence/runs/prep-20261228T134326Z/native-equivalence.json), [clean rebuild](evidence/runs/prep-20261228T134326Z/clean-rebuild-check.json) and [live response](evidence/runs/prep-20261228T134326Z/live-health-calculation.json). Individual expected/observed outcomes, source file hashes, environment/pins and bounded logs are retained. The43summary is one run, not an inflated sum of repeated runs or nested assertions.

## What changed

- One declarative stage/capability/profile/build/suite manifest under`prototypes/science-platform`and one native lifecycle controller under`scripts/feasibility/science`.
- Eight thin Windows wrappers and equivalent native commands for doctor/start/status/stop/test/visual/run/logs. Transport is separate from lifecycle logic; no new packages/frameworks required.
- Legacy01B host gets an optional identity route only when launched with lifecycle metadata; original health/request/science semantics remain. Worker is on demand; no new Calculation/Simulation Service or R0schema.
- Stable source/config/build/process ownership, verified socket/health readiness, idempotence, occupied-port rejection, startup rollback, bounded rotating logs, safe stop and isolated integration instances.
- Offline units run without service startup and leave any existing user instance unchanged. Unsupported contract/visual/scenario/agent suites return NOT AVAILABLE instead of passing.
- A clearly synthetic manifest extension proves component/UI-route registration without rewriting wrappers. Its process is removed after tests; it is not scientific visualization.
- The optional Docker profile subsequently qualified using a pinned runtime-only image, non-root bridge networking with localhost host publication, explicit limits and scoped lifecycle. See the Docker addendum for final source evidence and limitations.

## Environment and reconciliation

Verified existing dedicated ExodusFeasibility WSL2, Ubuntu 24.04.5LTS x86-64,6 logicalCPUs/~5.79GiB, kernel6.6.87.2/WSL2.6.3. Rust 1.91.1, .NETSDK 10.0.401 and Python 3.12.3 are reused. WindowsPython 3.11.9/Node 24.11.1 are present; LinuxNode is absent and optional until a UI stage needs it. No native toolchain reinstall/update, native apt/sudo changes or daemon installation/start by the agent. The later Docker image installs only pinned GNU time; the user started Desktop.

The old Linux clone remains dirty at its historical6c53a5e baseline and was preserved. A local reviewed Git bundle plus an explicit hash-checked patch prepared`~/projects/Exodus-Humanity-science-2bc861d55890`; source/build output stays on native Linux filesystem. Existing scientific venv/dependency caches were reused. Windows and Linux source identities match; clean rebuild uses another initially clean native checkout plus the reviewed patch. This is not clean-OS or completely uncached reproduction.

## Failure retained and corrected

One full run [prep-20261228T140351Z-668a50](evidence/runs/prep-20261228T140351Z-668a50/summary.json) recorded40 PASS/1 FAIL:the second isolated service timed out readiness. The/proc snapshot had captured an empty cmdline during exec even though the host later ran. This caused the original supervisor identity guard to refuse its own child and an early cleanup timeout skipped final cleanup; one owned host remained.

The host was recovered only after matching originalPID/start/UID/boot, the exact reviewed launch argv and live instance/source/config response; [recovery proof](evidence/runs/prep-20261228T134326Z/owned-recovery.json). No global process kill or relaxed matching was used. Identity capture now requires consecutive stable expected command readings; supervisor cleanup and exit evidence run unconditionally and rescan verified descendants. Startup rollback must prove cleanup. A deterministic empty-cmdline regression, active-worker-stop test, final complete suite and five two-instance cycles pass after remediation. The failed evidence and earlier passing snapshots remain; final cleanup is verified separately.

A Windows py_compile wildcard invocation also failed because the literal wildcard was not expanded; explicit Path.glob compilation succeeded. This was a verification-command issue, not a hidden runtime pass. No scientific tolerance, request cap or deadline was relaxed to obtain passing results.

## User commands and extension contract

[Runbook](../../../scripts/feasibility/science/README.md). From repository root:

```powershell
.\scripts\feasibility\science\science-doctor.bat
.\scripts\feasibility\science\science-run.bat
.\scripts\feasibility\science\science-test.bat --suite unit
.\scripts\feasibility\science\science-test.bat --suite all
.\scripts\feasibility\science\science-stop.bat
```

`run`currently prints a headless endpoint. `science-visual.bat --source fixture`honestly reports NOT AVAILABLE until the R1 bench exists. The old rendering launcher remains independent. Do not infer a scientific graphical demo or production service from the legacy calculation result. Container parity is established separately in the Docker addendum.

Future stages extend the same manifest/controller with accepted capabilities, build inputs/outputs, components, tests and views. No hand-launched extra component or ad hoc launcher family. Stage end requires stopped-state readiness, unit/reference/integration/regression and owned cleanup evidence; scientific preflight/model approval remains before new algorithms.

## Review disposition and remaining scope

Mandatory native PREP checks pass. Optional container qualification subsequently passed after the user started/authorized Docker Desktop; see the [Docker addendum](PREP_Docker_Profile_Report.md). Scientific visualization remains unavailable until R1. PREP remains subject to user acceptance before R0. Provider/cost/globalOS changes remain unauthorized. No production stack or deployment approval.

Prior01B qualifications remain:aggregate OS quotas,forced blocked-stdin interleaving,real Linux server/security/capacity and representative science. Prior client sustained/PWA/native/release/browser quarantine gates remain deferred/open; no package restore or protection change occurred. R0contracts/model choices and R1 bench require their own current prompts. Stop here for review.


Existing legacy browser regression: [Rust/WASM and isolated web build](evidence/runs/prep-20261228T134326Z/legacy-browser-build.json) passed using verified cached tools. No browser was launched, no TypeScript/Playwright or quarantine restore occurred, and no new GPU observation is claimed.
