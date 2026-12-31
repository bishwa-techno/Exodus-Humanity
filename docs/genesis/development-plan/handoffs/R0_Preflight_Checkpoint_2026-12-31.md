# R0 preflight checkpoint — 31 December 2026

**Status: mandatory preflight failed; R0 implementation NOT STARTED.** Preserve this failure alongside previous PREP-R results. The newer R0 execution prompt requires a review/remediation stop when the mandatory baseline fails.

## Authorization, references and repository

The user requested implementation using both R0 prompts. The newer `01_R0_Scientific_Foundation_and_Visual_Verification.md` revision 0.2 explicitly supersedes the older `01_R0_Contracts_and_Fixtures.md` for this execution. It authorizes documented working defaults, packages R0.1–R0.6 and a small read-only fixture/reference inspector; it does not authorize the full R1 bench or an R2 scientific solver. The earlier no-R0-visual statement is historical.

The architecture v0.3 package, all twelve domain profiles, development plan v0.2, common execution contract, product references and PREP-R handoffs were loaded. The existing R1 prompt was read to preserve its boundary. Actual user-supplied architecture paths are under `docs/genesis/architecture/Genesis_Scientific_Services_Architecture_v0.3/`; the plan is `docs/genesis/development-plan/06_Genesis_Science_Stagewise_Development_Plan_v0.2.md`.

Branch remains `main`; HEAD `4fbaa95ab541e086d24e5ed5f68db174ce52e4aa`. Reviewed PREP-R commit `173502622fdbd02c74632e3f9a56918bf69a30e2` is an ancestor. The architecture package, new plan and new prompt were already untracked and preserved. No R0 branch/source/schema/fixture/viewer/decision implementation was created. No tracked implementation files were changed; no commit, merge or push.

## Actions and observed results

Docker Desktop was initially stopped. The existing installed application was explicitly started in the background as a setup step, without installing/upgrading software or changing settings. Ordinary launcher logic was not modified to auto-start a daemon. The existing WSL `user` record on 5091 reports stale identity and was left untouched; port 5091 appeared available. Isolated baseline tests did not adopt or stop that instance.

| Required command | Exit/result | Evidence |
|---|---|---|
| `science-doctor.bat --sync` | 0 / READY | Pinned Rust 1.91.1, .NET SDK 10.0.401, Python 3.12.3, scientific dependency pins and pip check passed; current source/raw-byte parity recorded below. |
| `science-wsl.bat test --suite all` | 0 / 79 PASS, no failures/blocks/skips | [Native summary](../../technical-research/evidence/runs/prep-20261231T124917Z-f42107/summary.json) and per-suite/export evidence |
| `science-docker.bat test --suite all` | 1 / FAIL | [Docker selection](../../technical-research/evidence/runs/prep-r-container-20261231T125119Z-d5a509/summary.json) |

Preflight source fingerprint: `998f777894a553cac3fa7a09a0ec37e00b691fa46d05779385f67f3e7bdc3124`, commit `4fbaa95ab541e086d24e5ed5f68db174ce52e4aa`. It differs from older PREP-R fingerprints because the commit is part of source identity. WSL and Windows doctor identities matched. Prepared native checkout is `/home/genesis/projects/Exodus-Humanity-science-4fbaa95ab541`; old checkouts were preserved.

Docker selection results:

- Shared/native unit delegation: 52 PASS.
- Direct Docker reference fixture: 6 checks completed, then an evidence-writing execution failure. The independent numerical reference comparison was not reached; do not interpret this as a numerical mismatch or a passing reference suite.
- Direct Docker integration: 21 PASS.
- Shared/native legacy regression delegation: two command checks PASS, with nested original assertions retained.
- Direct Docker recovery/doctor guards: eight PASS.

The failure occurred replacing `checks.json.tmp-42380` with `checks.json` under run `prep-docker-20261231T125126Z-e009ee`: **WinError 5 / Access is denied**. [Failed runtime summary](../../technical-research/evidence/runs/prep-docker-20261231T125126Z-e009ee/summary.json) and [reference selection result](../../technical-research/evidence/runs/prep-r-container-20261231T125119Z-d5a509/reference-result.json). The cause of denied replacement is not established; no antivirus, ACL, trust or other security diagnosis is inferred merely from this error. No exclusions, protection changes, forced overwrite or threshold changes were made.

## Gate and next step

Section 2 of the newer prompt states: “If mandatory preflight fails, preserve evidence and stop for remediation.” Accordingly R0.1–R0.6 remain NOT STARTED, with no R0 acceptance claims or visual observations.

Next authorized work should first address the evidence-writer failure: inspect the target file/permissions and possible transient file access under bounded diagnostics; preserve the original failed run; propose/verify any necessary narrowly scoped correction without changing security policy or weakening evidence requirements. Then rerun the mandatory baseline on an identified source and capture the new exit/results. Do not silently replace the failed run with a later success or count delegated/native results as direct Docker coverage.

After mandatory preflight passes, create the intended isolated `feasibility/science-r0` branch while preserving supplied documents, record DEC-01–DEC-05 working defaults, and execute the newer R0 prompt incrementally. Reuse cached serde/serde_json, installed Rust/.NET/Python and existing local browser tooling where suitable; actual dependency decisions belong in the implementation record. Keep the small fixture/reference inspector distinct from live physics and the full R1 bench. No production services, solver, cloud or Kubernetes changes.

## Reproduction commands

From `D:\Exodus\Exodus-Humanity`, with the existing Docker Desktop engine running:

```powershell
.\scripts\feasibility\science\science-doctor.bat --sync
.\scripts\feasibility\science\science-wsl.bat test --suite all
.\scripts\feasibility\science\science-docker.bat test --suite all
```

Use these for a reviewed rerun after remediation. Source changes invalidate prior fingerprints/build receipts. Keep failed evidence, use isolated instances, and do not reset/clean or terminate unrelated services. Kubernetes remains blocked/nonmandatory and was not started. Final read-only container inspection found no project test containers; unrelated ArcadeDB remained stopped. Docker Desktop itself remains running for the user's subsequent work.
