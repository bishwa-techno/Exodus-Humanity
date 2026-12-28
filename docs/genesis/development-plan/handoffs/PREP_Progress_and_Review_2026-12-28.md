# Genesis Science Simulator — PREP progress and review

Saved 28 December 2026, Asia/Calcutta. Consolidated progress, environment loading instructions and review record for the PREP stage, including the subsequent Docker qualification and separate environment shortcuts.

## Review disposition

**PREP execution is complete for review.** The native WSL fixture and optional local Docker profile have passing evidence. Separate WSL/Docker shortcuts are implemented and verified. User acceptance of PREP remains pending; R0 has not started. This document records results and proposed next steps; it does not authorize the next stage.

The implemented service remains the earlier 01B legacy host and fixed-central-mass orbit worker. No new scientific algorithms, Calculation/Simulation Services, scientific contracts or production project were implemented. Exodus flagship scope remains separate from Exoplanet: Genesis Mode A.

Repository: `D:\Exodus\Exodus-Humanity`. Saved branch: `feasibility/science-prep`. Base HEAD: `2bc861d55890b261e8c8b4328c9bcd7a9a3e472a`. Work remains substantially uncommitted/untracked, including code, documents and evidence. No commit, merge or push was performed. Preserve existing files, failed runs and older dirty Linux checkouts.

## Context loading for the next session

Start with read-only workspace inspection in PowerShell:

```powershell
Set-Location 'D:\Exodus\Exodus-Humanity'
git status --short
git branch --show-current
git rev-parse HEAD
Get-Content .\AGENTS.md
Get-Content .\README.md
Get-ChildItem .\docs\genesis\development-plan\handoffs
```

Read historical checkpoints in this order, followed by their engineering handoffs as necessary:

1. [2 December checkpoint](00_Session_Checkpoint.md) and [00 handoff](00_Codex_Handoff.md).
2. [5 December checkpoint](01A_Session_Checkpoint_2026-12-05.md) and [Android handoff](01A_Codex_Handoff.md).
3. [12 December checkpoint](01D_Session_Checkpoint_2026-12-12.md) and [iOS handoff](01D_Codex_Handoff.md).
4. [27 December checkpoint](01B_Session_Checkpoint_2026-12-27.md) and [Linux handoff](01B_Codex_Handoff.md).
5. [Science Simulator context/preparation](Science_Simulator_Context_and_Preparation.md).
6. [PREP checkpoint](PREP_Session_Checkpoint_2026-12-28.md), [PREP engineering handoff](PREP_Codex_Handoff.md), then this consolidated progress document. Initial daemon-unavailable statements are historical; the subsequent Docker result supersedes them.

Load the current product/architecture and execution references:

- [Genesis product baseline](../../Product_Baseline.md) and [architecture kickoff](../../Architecture_Kickoff.md).
- [Architecture baseline](../../architecture/Genesis_Architecture_Baseline.md).
- [Scientific Services Architecture v0.2](../../architecture/02_Genesis_Scientific_Services_Architecture.md).
- [Incremental development plan v0.1](../03_Genesis_Science_Incremental_Development_Plan.md).
- [Common execution contract](../prompts/GenesisScienceSimulatorPrompts/science/00_COMMON_EXECUTION_CONTRACT.md), [PREP prompt](../prompts/GenesisScienceSimulatorPrompts/science/00_PREP_Environment_and_Launchers.md) and [stage index](../prompts/GenesisScienceSimulatorPrompts/science/README.md). Preserve these actual paths.
- [PREP report](../../technical-research/PREP_Environment_and_Launchers_Report.md), [test matrix](../../technical-research/PREP_Test_Matrix.md), [Docker addendum](../../technical-research/PREP_Docker_Profile_Report.md) and [launcher runbook](../../../../scripts/feasibility/science/README.md).

## Work completed and design choices

| Area | Delivered behavior and reason |
|---|---|
| Environment reconciliation | Reused existing approved tools and scientific venv; created a separate native science mirror, preserving older dirty 01B clones. No native SDK reinstall. |
| Source/build identity | Reviewed branch bundle and declared file-hash snapshot; unexpected native edits block synchronization. Input/output receipts skip unchanged builds. |
| Shared lifecycle | Manifest-driven doctor/start/status/stop/test/visual/run/logs; Windows transport and native Linux entry point share lifecycle rules. No permanent service manager. |
| Ownership and cleanup | Native PID/start/UID/boot/exact-command checks and pidfd/subreaping; Docker immutable ID/image/creation/name/labels checks. Bounded readiness, rollback, logs and stop. No global kills or pruning. |
| Extension proof | Clearly synthetic component/HTML registration demonstrates adding capabilities without rewriting wrappers; it is not scientific visualization. |
| Docker profile | Minimal artifact-only runtime image, non-root, loopback host publication and effective resource limits. Optional alongside WSL, not a production deployment decision. |
| Separate launchers | `science-wsl.bat` and `science-docker.bat` fix their profile and delegate to the same bridge/controller. Conflicting profile overrides are rejected. |
| Honest availability | Scientific contracts, Test Bench, scenario and agent suites remain unavailable pending their stages. No rendering fixture is presented as science-service validation. |

Primary implementation locations are `scripts/feasibility/science/`, `prototypes/science-platform/` and the limited host bootstrap additions in `prototypes/platform-feasibility/host/Program.cs`. The host adds lifecycle identity and a guarded container-only listener setting. Scientific kernels, original reference equations/tolerances, dependency locks and production `src/` remain unchanged.

## Prepared environments

| Item | Recorded baseline |
|---|---|
| Windows tooling | Existing Python 3.11.9 and Node 24.11.1; no Linux Node required for headless PREP |
| WSL | Dedicated `ExodusFeasibility`, WSL2, Ubuntu 24.04.5 LTS x86-64, kernel 6.6.87.2; six logical CPUs/about 5.79 GiB guest memory |
| Native tools | Rust 1.91.1 with fmt/clippy, .NET SDK 10.0.401/runtime 10.0.12, Python 3.12.3 and existing scientific venv |
| Native science checkout | `/home/genesis/projects/Exodus-Humanity-science-2bc861d55890`; confirm current pointer using doctor or `.local/science/bridge.json` |
| Docker | Existing Docker Desktop 4.88.1, Linux engine 29.7.2, linux/amd64, cgroup v2; explicit local `desktop-linux` context |
| Container base | Official ASP.NET `10.0.12-noble`, digest `sha256:0fa044f682cb7d93a5a90401a00c626c66f7b00b86922be9441f869eae039f80` |
| Image packages | GNU time `1.9-0.2build1`; util-linux/setsid `2.39.3-9ubuntu6.6` inherited from pinned base |
| Runtime boundaries | UID/GID 10001, two CPUs, 512 MiB/no extra swap, 64 PIDs, read-only root, 64 MiB temporary filesystem, dropped capabilities, no-new-privileges, init; logs three × 512 KiB |

The Docker image includes only compiled Linux worker/host runtime artifacts. No SDK, scientific venv, source, secrets, Docker socket or host directory mounts. Its bridge-private listener uses container interfaces, while Windows publication is exclusively `127.0.0.1`; native binding remains loopback. No WSL Docker integration, daemon/global networking, Windows feature, firewall, antivirus, trust or cloud changes were made. The user started Docker Desktop.

## Load and use the WSL environment

These commands are the everyday path; no manual SDK activation or venv activation is required. From the Windows repository root:

```powershell
.\scripts\feasibility\science\science-wsl.bat doctor
.\scripts\feasibility\science\science-wsl.bat run
.\scripts\feasibility\science\science-wsl.bat status
Invoke-RestMethod 'http://127.0.0.1:5091/health'
Invoke-RestMethod 'http://127.0.0.1:5091/run' -Method Post -ContentType 'application/json' -Body '{"steps":4096,"seed":42}'
.\scripts\feasibility\science\science-wsl.bat logs --component legacy-orbit-host
.\scripts\feasibility\science\science-wsl.bat stop
```

`doctor` inventories without setup. If the private mirror pointer is absent, explicitly prepare it using the existing source transport:

```powershell
.\scripts\feasibility\science\science-doctor.bat --sync
```

Normal run/start/test commands reconcile the reviewed source and build as needed, without reinstalling SDKs. Unexpected native edits cause a block rather than overwrite. To enter the dedicated native shell directly:

```powershell
wsl -d ExodusFeasibility -u genesis
```

Then use the shared Linux entry point:

```bash
cd /home/genesis/projects/Exodus-Humanity-science-2bc861d55890
python3 scripts/feasibility/science/controller.py doctor
python3 scripts/feasibility/science/controller.py run
python3 scripts/feasibility/science/controller.py status
python3 scripts/feasibility/science/controller.py test --suite unit
python3 scripts/feasibility/science/controller.py stop
exit
```

Use the current path printed by doctor if the checkout changes. Linux and Windows native commands share the generated workspace namespace.

## Load and use the Docker environment

Start the existing Docker Desktop application in Linux-container mode first; launchers do not start its daemon or install a runtime. From the Windows repository root:

```powershell
.\scripts\feasibility\science\science-docker.bat doctor
.\scripts\feasibility\science\science-docker.bat run
.\scripts\feasibility\science\science-docker.bat status
Invoke-RestMethod 'http://127.0.0.1:5092/health'
Invoke-RestMethod 'http://127.0.0.1:5092/run' -Method Post -ContentType 'application/json' -Body '{"steps":4096,"seed":42}'
.\scripts\feasibility\science\science-docker.bat logs
.\scripts\feasibility\science\science-docker.bat stop
```

The pinned base and prepared image are already cached. Source changes build a new local artifact image; a missing reviewed base blocks instead of silently pulling it. Recreating missing runtime prerequisites needs a separate reviewed setup action. Run one source-sync/build at a time. Existing unrelated containers/images/volumes must be preserved.

Bare WSL container commands, such as `python3 scripts/feasibility/science/controller.py status --profile container`, delegate through Windows Python Interop to the same adapter because this distro has no Docker socket/integration. This is not an independent native Linux Docker installation.

Both shortcuts support `start`, `run`, `doctor`, `status`, `logs`, `test` and `stop`. Double-clicking without arguments defaults to run and pauses to retain output; closing the console leaves the background service running. Explicit actions do not pause. Use the matching environment shortcut to stop. Optional `--instance demo --port 0` selects a separate instance/free port; read the returned endpoint rather than assuming the default. Include the same instance in status/logs/stop. WSL and Docker defaults can coexist at ports 5091 and 5092.

`--rebuild` and `--clean-rebuild` are explicit options; native clean rebuild creates a fresh checkout/output tree, Docker clean rebuild uses no-cache image construction. Neither deletes old trees/prunes resources nor establishes a clean-OS reproduction.

## Test commands and evidence interpretation

```powershell
# No-service units, then complete native suite:
.\scripts\feasibility\science\science-wsl.bat test --suite unit
.\scripts\feasibility\science\science-wsl.bat test --suite all
# Isolated container runtime/reference checks:
.\scripts\feasibility\science\science-docker.bat test --suite all
```

Native `all` includes launcher units, Rust fmt/clippy/tests, host self-test, independent Python reference/validation, managed lifecycle integration and original 01B host/jobs regressions. Container `all` runs its own isolated lifecycle/policy/reference/parity checks. Container `unit` and `regression` explicitly delegate to the shared/native suites; they do not imply full fault-worker regression inside the minimal image. Tests manage their own instances and preserve user instances. Success is exit 0; failed tests 1; blocked/invalid operations 2; unavailable future suites 3.

| Evidence layer | Recorded result | Review reference |
|---|---|---|
| Full native suite after Docker changes | 43 PASS, 0 FAIL | [Native summary](../../technical-research/evidence/runs/prep-20261228T145328Z-65b932/summary.json) |
| Nested legacy host/jobs assertions | 29/16 PASS | Included as two commands in native 43; do not add them as separate top-level counts |
| Container lifecycle/reference/policy | 22 PASS, 0 FAIL | [Docker summary](../../technical-research/evidence/runs/prep-docker-20261228T145224Z-a647d8/summary.json) |
| Actual Docker wrappers/WSL delegation | 11 expected outcomes PASS | [Command evidence](../../technical-research/evidence/runs/prep-docker-20261228T143835Z/command-checks.json) |
| Shared no-service unit execution | 23 PASS | Included in command evidence; no API launched |
| Separate environment shortcuts, added afterward | 10 expected outcomes PASS | [Shortcut evidence](../../technical-research/evidence/runs/prep-shortcuts-20261228T145916Z/summary.json): doctor/run/status/stop/profile-override refusal for each |
| Earlier native workflow and readiness stress | 22 command outcomes and five two-instance cycles PASS | [Initial master evidence](../../technical-research/evidence/runs/prep-20261228T134326Z/manifest.json) |

The full native/container suites above tested source identity `41d19ce88354dfa818844bf2bde5f00ca0b74ad45e01eb9f5ad70811e268eda2`. Adding the thin shortcuts afterward produced source identity `e5929aafa678c3ea1222705a72f7150f85775a3a4d6de923cbcf667118c9705b`; the 10 shortcut checks passed on that snapshot. The full suites were not rerun after the shortcut-only change; do not represent earlier full-suite evidence as a run on the later snapshot. Documentation edits are outside the declared executable source fingerprint.

Parity compares the same Linux artifact/request: scientific state fields are exactly equal, excluding runtime. The original independent SciPy reference and thresholds remain unchanged. Effective cgroup values, non-root UID and read-only behavior were observed, but exhaustion and production workload capacity were not tested.

Public evidence lives under `docs/genesis/technical-research/evidence/runs/`. Private pointers, image/build receipts and Docker ownership records live under ignored `.local/science`; native state/logs are under `~/.local/state/genesis-science/<workspace>/instances/`. Do not copy credentials or private launch environments into review documents. Logs are bounded; source/command/config identities and preserved failed evidence support reproducibility.

## Visual testing available now

The existing browser rendering POC can be viewed independently of either science environment:

```powershell
.\scripts\feasibility\browser-visual.bat
# Stop from a second terminal when finished:
.\scripts\feasibility\browser-stop.bat
```

It prepares/builds the existing scenes, opens the selection screen and supports JS/WebGPU and Rust/WASM viewing. Select both, inspect rendering, orbit/zoom, resize and try available recreation/device-loss controls. Keep the console open while viewing. See the [platform visual guide](../../../../prototypes/platform-feasibility/README.md) for browser/Android sequences.

This is illustrative rendering, not a view of calculations served from the WSL/Docker endpoints. No science service is needed for it. No new visual run, browser/GPU observation or user visual acceptance was performed while adding the shortcuts/documents. Earlier cached Rust/WASM and isolated browser builds passed. The R1 Scientific Test Bench, recorded-science playback and science-service visual parity remain unavailable; `science-visual.bat` reports this honestly.

## Failures retained and current limitations

- Native exec-identity race: an early run recorded 40 PASS/1 FAIL and left one owned host after rollback timed out. Recovery verified original PID/start/UID/boot, reviewed argv and live source/config identity. Stable expected-command capture and unconditional cleanup were added; regression/stress checks passed. [Failed run](../../technical-research/evidence/runs/prep-20261228T140351Z-668a50/summary.json), [recovery](../../technical-research/evidence/runs/prep-20261228T134326Z/owned-recovery.json).
- First Docker image: application-directory permissions prevented non-root traversal, causing startup exit 155. Corrected directory permissions fixed readiness; the exact failed container was removed. [Retained failure](../../technical-research/evidence/runs/prep-docker-20261228T143835Z/initial-image-failure.json).
- An order-sensitive preservation comparison initially failed because Docker reordered mount entries. Set comparison confirmed unchanged mount identities and exact remaining fields; the original comparison was preserved. [Preservation evidence](../../technical-research/evidence/runs/prep-docker-20261228T143835Z/unrelated-preserved.json).
- Prior browser TypeScript quarantine remains unresolved; no exclusion, restoration or false-positive assertion. The isolated rendering runtime omits TypeScript/Playwright and is not full frontend regression.
- Client sustained performance/lifecycle, installed PWA/native/release qualification, iPhone slow WASM startup, real-server/security/capacity, forced blocked-stdin cases and representative science remain open. Per-container quota configuration does not close exhaustion/capacity validation.
- No coupled planetary evolution, full orbital/intervention, scientific event/job integration or branching proof was added. The one-orbit fixture cannot validate long-term evolution or Genesis scientific accuracy.

At the saved checkpoints, test-owned native services and containers were stopped and unrelated ArcadeDB resources preserved. Shortcut verification also stopped both of its isolated instances. Inspect live status again before work; saved stopped-state evidence is not a guarantee about subsequent user activity.

## Review checklist and next actions

1. Review the common contract, scoped PREP deliverables, evidence counts/source identities and retained failures. Confirm whether PREP is accepted.
2. Optionally reproduce doctor, headless health/calculation, native/container tests and rendering POC with the commands above. Record new observations separately; keep unknown measurements unknown.
3. Resolve or explicitly defer deeper platform qualification according to the next scoped request. No cloud/provider/production choice follows from local WSL/Docker proof.
4. Once PREP is accepted and the next stage is requested, load the actual R0 prompt from the supplied stage directory. Review scientific units/frame/epoch/model/reference/tolerances before new scientific implementation. R1 visual work follows its own prerequisites.
5. Preserve the uncommitted review package and prior evidence. Commit/push/merge, production implementation and additional environment changes require applicable authorization; this handoff does not grant it.
