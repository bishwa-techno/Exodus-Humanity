# PREP engineering handoff - 28 December 2026

For the consolidated review record and environment loading commands, read [PREP progress and review](PREP_Progress_and_Review_2026-12-28.md). It includes the later separate-launcher verification and distinguishes its source snapshot from the full-suite snapshot.

**Later Docker update:** The user started and authorized existing Docker Desktop. Local PREP container setup/lifecycle/native parity now pass; see [Docker report](../../technical-research/PREP_Docker_Profile_Report.md). WSL remains default; no global settings changed. Earlier blocked-container statements below describe the initial checkpoint and are superseded. R0 still requires user acceptance.

## Current state

The user invoked PREP and the common contract. Handoffs were read chronologically: 00 on 2 December, 01A on 5 December, 01D on 12 December, 01B and Science Simulator context on 27 December. Current architecture v0.2 and incremental plan v0.1 were loaded. Supplied prompts remain at `GenesisScienceSimulatorPrompts/science/`.

**Native PREP is complete for review; user acceptance and R0 execution remain pending.** The final run has 43 PASS / 0 FAIL. All 22 actual Windows command outcomes and five two-instance stress cycles pass. Nested legacy host/job regressions have 29/16 passing assertions; they are represented by two command checks in the 43 total.

Read the [report](../../technical-research/PREP_Environment_and_Launchers_Report.md), [matrix](../../technical-research/PREP_Test_Matrix.md), [runbook](../../../../scripts/feasibility/science/README.md) and [manifest](../../../../prototypes/science-platform/manifest.json). Final evidence is [this summary](../../technical-research/evidence/runs/prep-20261228T140935Z-4c8006/summary.json); master context and command evidence is under `prep-20261228T134326Z`.

Branch: `feasibility/science-prep`. HEAD: `2bc861d55890b261e8c8b4328c9bcd7a9a3e472a`, with uncommitted source/docs/evidence. Started from clean main; no commit, push, merge, reset or clean. Inspect current status before acting and preserve failed evidence. Production src, scientific equations, fixtures and locks remain unchanged.

## Environment and reconciliation

Reuse dedicated ExodusFeasibility WSL2, Ubuntu 24.04.5 LTS x86-64, six logical CPUs and about 5.79 GiB guest memory. Tools: Rust 1.91.1, .NET SDK 10.0.401, Linux Python 3.12.3. Windows Python 3.11.9 and Node 24.11.1 remain available. Linux Node is absent and unnecessary for this headless stage. No tools were reinstalled or updated.

The old dirty 01B checkouts were preserved. Native science checkout: `~/projects/Exodus-Humanity-science-2bc861d55890`. Windows transports a reviewed Git bundle and explicit file-hash snapshot; unexpected Linux edits block sync. Builds stay on the Linux filesystem. The existing scientific venv is reused through an ignored symlink. Clean rebuild uses a new checkout/output tree with the same reviewed source and cached prerequisites, without deleting old trees. It does not establish clean-OS reproduction.

## Commands

Later user-requested shortcuts: `science-wsl.bat` and `science-docker.bat` under the same science launcher directory. Double-click defaults to run and pauses to retain output; explicit `run/status/stop/doctor/test/logs` actions do not pause. Profiles are fixed by each shortcut and conflicting overrides are rejected. Both delegate to the existing bridge/controller. See the updated runbook. Existing `browser-visual.bat` remains available for illustrative JS/WebGPU and Rust/WASM rendering, independent of the headless science services; no science Test Bench or service-linked visual was added.

From the Windows repository root:

```powershell
.\scripts\feasibility\science\science-doctor.bat
.\scripts\feasibility\science\science-run.bat
.\scripts\feasibility\science\science-status.bat
.\scripts\feasibility\science\science-test.bat --suite unit
.\scripts\feasibility\science\science-test.bat --suite all
.\scripts\feasibility\science\science-stop.bat
```

Native equivalent:

```bash
cd ~/projects/Exodus-Humanity-science-2bc861d55890
python3 scripts/feasibility/science/controller.py doctor
python3 scripts/feasibility/science/controller.py run
python3 scripts/feasibility/science/controller.py test --suite unit
python3 scripts/feasibility/science/controller.py test --suite all
python3 scripts/feasibility/science/controller.py stop
```

`run` starts the complete current service set in the background and returns a HEADLESS legacy API endpoint. It is not a Science Test Bench. `start --port 0` selects an available loopback port; default is 5091. `--instance demo` names a separate instance; use the same name for status/logs/stop. `--rebuild` forces build commands; `--clean-rebuild` uses fresh source/output. `logs --component legacy-orbit-host` locates bounded logs.

Default Windows and bare Linux commands share the same local workspace namespace. Doctor is read-only; Windows `doctor --sync` explicitly prepares source. Normal launches sync source/build as needed without SDK/package installs. Unsupported contract/visual/scenario/agent suites return NOT AVAILABLE (exit 3); blocked/invalid commands exit 2, failed tests 1 and success 0. Unit starts no API and preserves existing user instances. Integration uses isolated managed instances.

## Implementation and ownership

One checked-in manifest registers legacy capabilities, build inputs/outputs, components, profiles, suites and visual availability. Eight thin batch files use the same native controller. Runtime/supervisor modules provide source/config/build identity, loopback listener/health checks, bounded logs, instance locks and safe stop. Existing host Program.cs adds identity only when launched with lifecycle metadata; original legacy behavior remains.

Identity checks use UID, boot, PID start time and exact stable command; stop uses pidfd, parent/namespace checks and scoped subreaping. Startup rollback must prove cleanup. Never use global process-name kills, distro shutdown or unrelated container removal. Run one source-sync/build operation at a time per checkout; running user and isolated test instances may coexist. Runtime specs/state remain ignored and private; public exports contain bounded sanitized logs and original/sanitized hashes.

The synthetic registration example proves adding a component and HTML route without wrapper changes. It is test-only, not scientific visualization. Extend this same manifest/controller at later accepted stages rather than adding unrelated launchers.

## Retained failure and correction

Run `prep-20261228T140351Z-668a50` recorded 40 PASS / 1 FAIL. An empty `/proc` cmdline during exec was frozen as child identity; readiness failed and the initial supervisor timeout skipped cleanup, leaving one owned host. Recovery required the original PID/start/UID/boot, exact reviewed argv and matching live instance/source/config; [proof](../../technical-research/evidence/runs/prep-20261228T134326Z/owned-recovery.json).

The fix requires stable expected command readings, always performs supervisor cleanup/exit reporting and verifies rollback. A deterministic empty-cmdline test, active-worker-stop test, final suite and five two-instance cycles pass. Failed evidence is preserved; do not relabel it. No scientific tolerance or deadline was relaxed. A separate Windows wildcard py_compile command was corrected using explicit file enumeration.

## Remaining review

Initially container parity was blocked by the unavailable daemon. Subsequently the user started/authorized Desktop; final local Docker checks22/22 and native checks43/43 pass on source41d19ce88354dfa818844bf2bde5f00ca0b74ad45e01eb9f5ad70811e268eda2. See the Docker report for exact runs and daily commands. The original unavailable status is historical. No daemon, firewall, antivirus, trust, global WSL, Windows feature, cloud or LLM change occurred.

Scientific visual/recorded playback is NOT AVAILABLE until R1. The earlier renderer remains separate; its existing Rust/WASM and isolated web build passed without TypeScript/Playwright, browser startup or fresh GPU observation. Prior browser quarantine and mobile qualification remain open. Prior 01B OS quotas, blocked-stdin interleaving, real-server capacity/security and representative-science work remain open.

Stop at PREP review. Only a new applicable request proceeds to R0 contracts/fixtures with the common contract. Approve units/frame/epoch/model/reference/tolerance decisions before new science; prior one-orbit thresholds are not blanket approval. Keep Genesis timeline policy separate from reusable kernels and preserve Exodus independently. No automatic R0, production work or commit/push/merge.
