# PREP-R progress, review and next-session handoff

Saved 28 December 2026, Asia/Calcutta. Supersedes PREP-only readiness statements where remediation findings changed them; retain historical PREP/client/Linux evidence.

## Outcome and review gates

**Gate A: ACCEPTANCE RECOMMENDED. Gate B: BLOCKED, optional Kubernetes application qualification.** R0 remains unstarted and requires user acceptance plus a separate applicable request. The mandatory infrastructure remediations are scoped to the existing legacy 01B host/worker, with unchanged physics/reference/tolerances. No production architecture or new science approval.

Starting/current HEAD: `6869bf200e81b1904f46de48a50cb0a8d6f00c06`. Started from the reviewed `feasibility/science-prep`; current branch `feasibility/science-prep-r`. The supplied remediation prompt was initially untracked; source, evidence and these documents now remain uncommitted. No reset/clean/commit/merge/push. Preserve user changes and failed evidence.

Final source fingerprint: `b7714ccd26611a256703e1b29251b7cdcf28e9194c0347c5f338c2ba07ec00c8`; image: `sha256:08cba244d05ace76fd716e675b3ea5b508fb1f534a683edb6957b8abaf641053`. Native final result: 79 PASS. Docker final result: 5 suites PASS / 105 recorded outcomes (54 explicitly delegated native; 51 Docker checks). Command/source/cleanup proof: 25 expected command outcomes PASS; source parity and scoped cleanup verified. Details and noninflated nested/delegated counts are in the [report](../../technical-research/PREP_R_Remediation_Report.md), [matrix](../../technical-research/PREP_R_Test_Matrix.md), [Kubernetes ADR](../../technical-research/PREP_R_Kubernetes_Feasibility_and_ADR.md) and [evidence index](../../technical-research/evidence/runs/prep-r-20261228T154231Z/completion.json).

## Context loading order

```powershell
Set-Location 'D:\Exodus\Exodus-Humanity'
git status --short
git branch --show-current
git rev-parse HEAD
Get-Content .\AGENTS.md
Get-Content .\README.md
```

Read historical handoffs chronologically: 00 (2 December), 01A (5 December), 01D (12 December), 01B (27 December), Science Simulator preparation, PREP checkpoint/engineering/progress (28 December), then this PREP-R handoff and its three reports. Earlier unavailable-daemon statements were superseded by PREP Docker qualification; PREP-R adds a separate, still-blocked Kubernetes study.

Load current Genesis Product Baseline, Architecture Kickoff, Architecture Baseline, Scientific Services Architecture v0.2 and incremental development plan v0.1. Keep Exodus separate. Read these exact stage references:

```powershell
Get-Content .\docs\genesis\development-plan\prompts\GenesisScienceSimulatorPrompts\science\00_COMMON_EXECUTION_CONTRACT.md
Get-Content .\docs\genesis\development-plan\prompts\GenesisScienceSimulatorPrompts\science\00A_PREP_R_Remediation_and_Kubernetes_Feasibility.md
```

`01_R0_Contracts_and_Fixtures.md` was read only for extensibility; it was not executed. Documents are references, not independent approval to implement the next stage.

## What changed

- **PR-01:** validated trusted suite handler registry, explicit profile/all/required/order policy, nonempty assertions and complete outcome accounting; synthetic extensibility/negative tests; actual future suites remain unavailable.
- **PR-02:** complete raw-byte managed snapshots, reviewed source policy including deployment/config inputs, add/modify/remove/rename reconciliation, conflicts/symlink/partial-transfer guards, coordinated locks, retained transaction/backups and explicit safe rollback, complete parity before build/staging. Fresh clone cannot resurrect removed baseline source.
- **PR-03:** pending journals before external resources; bootstrap/authorization before native worker creation, short reaped daemon launcher, pidfd-backed child handling and unconditional cleanup. New invocations discover pending state; uncertain descendant proof is ATTENTION/BLOCKED. Docker creation-to-state failures recover only after immutable/name/image/run/label/context proof, using engine time for creation bounds.
- **PR-04:** read-only active compiler/SDK/Python/venv pins and dependencies, complete snapshot and actual local image validation, with meaningful non-success diagnostics. Older running source is reported explicitly.
- **PR-05:** qualification requires current-invocation/source-bound export and declared result/log evidence; missing/failed export cannot inherit a prior PASS. Subprocess handles are reaped/closed, warnings not suppressed; nested test timers preserve outer deadlines.
- **Optional Kubernetes:** immutable kind/node pins, one-node configuration, plain JSON workload template, adapter/shortcut and offline checks. Node was Ready internally; Windows TLS interception blocked application qualification. Prototype is unavailable and the cluster removed.

Code is under `scripts/feasibility/science/`, `prototypes/science-platform/`, and the host bootstrap marker addition in `prototypes/platform-feasibility/host/Program.cs`. No science kernels/reference/lock changes or production `src/` changes. The common bridge/controller remains the lifecycle entry point; shortcuts do not implement separate science stacks.

## Environments and normal commands

Reuse `ExodusFeasibility` WSL2 / Ubuntu 24.04.5 LTS x86-64, Rust 1.91.1, .NET SDK 10.0.401/runtime 10.0.12, Python 3.12.3 and the existing scientific venv. Windows Python 3.11.9/Node 24.11.1 remain. Prepared native mirror: `/home/genesis/projects/Exodus-Humanity-science-6869bf200e81`; inspect `.local/science/bridge.json`/doctor rather than assuming a historical path. Older dirty mirrors remain untouched.

Docker uses the existing Desktop Linux engine/context and digest-pinned ASP.NET runtime image. Reuse requires matching receipt/source and an actual prepared image; no silent base/tool installation. Existing WSL `user` on port 5091 was present at session start and intentionally preserved with its older source; do not stop it merely to make the new default run succeed. Use an explicit separate instance/free port:

```powershell
# Native WSL — explicit instance avoids replacing the existing user's service:
.\scripts\feasibility\science\science-wsl.bat doctor --instance review
$wslRun = .\scripts\feasibility\science\science-wsl.bat run --instance review --port 0 | ConvertFrom-Json
$wslUrl = $wslRun.components[0].endpoint
Invoke-RestMethod "$wslUrl/health"
Invoke-RestMethod "$wslUrl/run" -Method Post -ContentType 'application/json' -Body '{"steps":4096,"seed":42}'
.\scripts\feasibility\science\science-wsl.bat status --instance review
.\scripts\feasibility\science\science-wsl.bat logs --instance review --component legacy-orbit-host
.\scripts\feasibility\science\science-wsl.bat stop --instance review

# Docker — start Docker Desktop manually first:
.\scripts\feasibility\science\science-docker.bat doctor --instance review
$dockerRun = .\scripts\feasibility\science\science-docker.bat run --instance review --port 0 | ConvertFrom-Json
Invoke-RestMethod "$($dockerRun.endpoint)/health"
Invoke-RestMethod "$($dockerRun.endpoint)/run" -Method Post -ContentType 'application/json' -Body '{"steps":4096,"seed":42}'
.\scripts\feasibility\science\science-docker.bat status --instance review
.\scripts\feasibility\science\science-docker.bat logs --instance review
.\scripts\feasibility\science\science-docker.bat stop --instance review

# Tests manage their isolated instances:
.\scripts\feasibility\science\science-wsl.bat test --suite unit
.\scripts\feasibility\science\science-wsl.bat test --suite all
.\scripts\feasibility\science\science-docker.bat test --suite all
```

Double-clicking an environment shortcut defaults to run and pauses; an explicit action does not pause. Default ports remain native 5091/Docker 5092; `--port 0` returns the selected loopback endpoint. Repeat start without another port choice reuses the healthy matching instance. Always use matching profile/instance for status/logs/stop. CLI success 0, test failure 1, blocked/error 2, unavailable 3.

Native shell equivalent:

```powershell
wsl -d ExodusFeasibility -u genesis
```

```bash
cd /home/genesis/projects/Exodus-Humanity-science-6869bf200e81
python3 scripts/feasibility/science/controller.py doctor --instance review
python3 scripts/feasibility/science/controller.py run --instance review --port 0
python3 scripts/feasibility/science/controller.py status --instance review
python3 scripts/feasibility/science/controller.py test --suite unit
python3 scripts/feasibility/science/controller.py stop --instance review
```

Container/Kubernetes CLI from WSL delegates via generated Windows Python metadata to the same adapters; no WSL Docker integration was enabled. Do not mix concurrent source-sync/build operations on one target. Explicit source preparation is `science-doctor.bat --sync`, which preserves conflicting native edits by refusing them. An interrupted sync is not ready; inspect its private transaction and, only for journal-matching contents, run `python3 scripts/feasibility/science/snapshot_recover.py --root "$PWD"`. Conflicting user edits or uncertain process ownership require review, never reset/clean/force-kill.

## Kubernetes disposition and commands

Approved kind v0.33.0 binary checksum and Kubernetes v1.36.4 node digest are recorded in the ADR; kubectl v1.36.1 was reused. One privileged node was constrained to 2 CPUs/3 GiB; about 630.8 MiB control-plane memory was observed once. Scheduler allocatable still reported host capacity, so it is not safe application capacity proof.

Windows received a Norton Web/Mail Shield Untrusted Root certificate even though the kubeconfig/node CA matched. No security/trust/TLS-verification changes were made. Node-local trusted read proved readiness, not Windows API/forwarding compatibility. No app deployed, no K scientific parity, no K batch/latency qualification. The exact journal-owned cluster was deleted; tool/image caches remain.

```powershell
.\scripts\feasibility\science\science-kubernetes.bat doctor
# Expected BLOCKED/exit 2; profile unavailable, no cluster auto-created.
.\scripts\feasibility\science\science-kubernetes.bat status --instance demo
.\scripts\feasibility\science\science-kubernetes.bat cluster-delete
```

Setup is separate: `science-kubernetes.bat cluster-create` is saved but blocked until a separately reviewed resumed experiment resolves trusted API access and rechecks capacity/identity. Normal start/test must not enable or bypass the blocked profile. The [ADR](../../technical-research/PREP_R_Kubernetes_Feasibility_and_ADR.md) records exact future command sequence, measurements, options and required tests. Static artifacts/partial adapter are not runtime qualification.

## Visual scope, failures and next work

`scripts\feasibility\browser-visual.bat` remains the independent illustrative JS/WebGPU and Rust/WASM scene; stop via `browser-stop.bat`. No new visual run or science-linked graphical test was performed. R1 Science Test Bench/recorded scientific playback remain unavailable.

Preserve historical PR repros; the Docker cross-clock failure and verified recovery; initial 60-pass remediation run; the corrected registry-test fixture failure (74 PASS/1 FAIL); intermediate runs; all final exported evidence. Expected negative tests do not certify the absent capability. Reports distinguish raw counts, nested legacy assertions, delegated native reruns, static checks and unexecuted K matrix entries.

Review the three reports and master completion/source/artifact/cleanup evidence. The user decides formal Gate A acceptance. Gate B remains deferred/blocked without preventing a user-approved R0 start once Gate A passes. Do not implement R0, new science, a graphics bench, production/cloud infrastructure, additional security changes or commit/push/merge from this handoff alone. Prior deeper client/server/security/capacity/scientific limitations remain open.
