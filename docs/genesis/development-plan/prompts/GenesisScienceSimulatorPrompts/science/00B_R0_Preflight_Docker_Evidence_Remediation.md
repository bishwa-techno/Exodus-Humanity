# Codex remediation prompt — R0 preflight Docker evidence publication

**Project:** Exodus: Humanity / Exoplanet: Genesis  
**Date:** 31 December 2026  
**Scope:** Narrow PREP-R infrastructure remediation before R0.1. No R0 foundation development until the preflight gate is reviewed.  
**Suggested location:** `docs/genesis/development-plan/prompts/GenesisScienceSimulatorPrompts/science/00B_R0_Preflight_Docker_Evidence_Remediation.md`

## 1. Confirmed findings from Ari's repository review

Read the current AGENTS.md, common execution contract and the original R0 preflight requirements. Review:
- `docs/genesis/development-plan/handoffs/R0_Preflight_Checkpoint_2026-12-31.md`
- `docs/genesis/technical-research/evidence/runs/prep-r-container-20261231T125119Z-d5a509/summary.json`
- `docs/genesis/technical-research/evidence/runs/prep-docker-20261231T125126Z-e009ee/summary.json`
- The same failed runtime folder's `checks.json` and `checks.json.tmp-42380`. Preserve both.

At review, the checkpoint is on main, and the R0 Start commit is `15c8ca7d4edc530014ecf6d3c6e9fb80e9ae69fd`. The failing test was executed against the previous commit `4fbaa95ab541e086d24e5ed5f68db174ce52e4aa`, source ID `998f777894a553cac3fa7a09a0ec37e00b691fa46d05779385f67f3e7bdc3124`. The subsequent commit comparison shows no changes under scripts/ or prototypes/. Verify actual present branch, head, dirty state, PREP-R ancestry and source hashes; do not reset anything.

Observed:
- Doctor READY; WSL full suite 79 PASS.
- Container selection FAIL: delegated unit 52 PASS, reference runtime six successful assertions followed by an evidence write failure, integration 21 PASS, delegated regression two commands PASS, Docker recovery/guards eight PASS.
- Container reference runtime summary: WinError 5 when replacing `checks.json.tmp-42380` with `checks.json` on Windows host. The destination contains five PASS rows; the surviving temp contains six, ending with loopback-publication. Thus the sixth assertion ran successfully but its incremental evidence was not published.
- The reference comparison itself was NOT REACHED. Do not report numerical failure or success. Later integration and recovery success suggest Docker runtime is functional for those tests, not that the reference gate passed.
- `scripts/feasibility/science/runtime.py:write_json` creates a PID-suffixed temp, writes/chmods it, then replaces target immediately, with no bounded retry. `docker_tests.py:_run_legacy/check` overwrites checks.json each assertion. Outer exception records execution failure and cleans up owned test containers. This is the directly observed failure point; transient file sharing, security scanning, IDE/indexing, ACL or read-only attribute are hypotheses, not established root cause.

## 2. Diagnostic work (before source modification)
- Inspect the original failed artifacts read-only, including timestamps, file attrs/access permissions and source provenance; preserve their hashes and any existing Git-tracked failure evidence. Do not delete or rename the old temp.
- Verify current local Windows Docker context, running engine, WSL identity, available disk and repo filesystem. Existing test instances must remain isolated; don't touch old user instance or unrelated containers.
- Run a narrowly scoped repeated replacement probe in a fresh project-owned diagnostic directory with fresh filenames, same Windows Python and same volume. Capture operation, attempt, exception errno/winerror, destination/source existence and file attributes (no sensitive ACL details in committed evidence). Probe repeated replacement with an existing target and simultaneous read-only access. If possible, reproduce a controlled sharing conflict using a Windows file handle that denies delete/replace for a bounded interval in a test-owned path. Do not change real file permissions, use elevated privileges, force-close external handles or inspect private unrelated process content.
- Run isolated existing Docker reference suite once after capturing baseline, even if it succeeds; record whether intermittent. Do not rerun repeatedly until lucky success; a later pass alone does not harden the writer.
- If a persistent environment issue is established, report exact blocker and stop for user review. Do not disable antivirus, create exclusions, alter TLS/certificates, install diagnostic tools, change Docker/WSL security, force-delete, truncate destination or bypass evidence. Docker Desktop may be started by ordinary approved means if not already running; no launcher auto-start behavior changes.

## 3. Minimal correction proposal

Goal: reliable, atomic publication of incremental JSON evidence on Windows, with fail-closed behavior when publication is impossible.

Implement narrowly in the shared `runtime.py` writer or an explicit evidence-only wrapper used in `docker_tests.py`, based on caller audit. Prefer scoped evidence handling if global lifecycle-state semantics might change. Preserve lifecycle ownership locks, recovery transaction semantics, same-directory atomic replace, source identity and all existing validation. Do not broadly refactor PREP.

- Allocate a uniquely named same-directory temp with exclusive creation (not PID alone); write complete UTF-8 JSON, close handle before replace, preserve existing permissions/encoding contract. Keep temporary paths owned and avoid untrusted symlink/path changes. Never fall back to delete-target-then-rename, in-place partial writes or overwriting an earlier run.
- On Windows only, retry the failed atomic replace of the already-complete temp for plausible transient access/sharing/lock failures (WinError 5, 32, 33 where appropriate) using a short fixed bounded policy: e.g. initial attempt + five retries at 50, 100, 200, 400, 800 ms, maximum 1.55 s sleep. Document the actual limit. Access denied can be permanent; retry does not diagnose its cause. No retries on unrelated nontransient exceptions, no rerunning the scientific operation and no infinite retries.
- On success retain an auditable record of any retry (attempt count, code, elapsed time, target relative path) via bounded diagnostics, not an unbounded log or recursive writer. On exhaustion preserve previous target and the owned complete temp or equivalent explicitly recorded diagnostic artifact, fail with precise context. Hard failures must never be converted to PASS, skipped or quietly swallowed.
- Ensure `docker_tests.py` classifies evidence-publication errors separately from failed scientific assertions, and marks remaining reference checks NOT RUN in the failure evidence or explicit execution detail. Preserve already-executed rows, cleanup semantics and reference provenance. If summary/completion publication itself fails, return nonzero and preserve recoverable diagnostics; no stale latest-test pointer may certify success. Review other callers of write_json; avoid regressions in current state/pending/receipt transitions.
- No change to the numerical reference, its thresholds, resource limits, test suite inclusion, source snapshot rules, ownership verification, old evidence files, Docker security or R0 architecture. Do not substitute native reference for direct container execution.

## 4. Verification

Add deterministic unit tests (mock file replace and sleep where appropriate) to existing PREP unit registration and run on Windows as well as WSL:
1. Initial create and normal repeat replacement: valid complete JSON; no leftover owned temp on success.
2. One/transient multiple Windows retryable errors then success: correct rows, exact bounded retry counts; preserve previous complete target until atomic success.
3. Persistent retryable access denied: bounded failure/nonzero, prior JSON unchanged, diagnostic temp retained/identified, no false PASS.
4. Nonretryable error and non-Windows handling: no inappropriate retry, explicit failure.
5. Independently created temp names cannot collide; never overwrite another writer's temp or delete unrelated files. Caller locks/ownership remain intact.
6. Inject evidence-write failure in container reference/check sequence or isolated fake backend: executed checks retained, numerical reference not run, failure surfaced, owned cleanup attempted, unrelated instances preserved; summary/latest evidence cannot falsely claim pass. Inject final summary publication failure too.
7. Actual Windows replacement probe including safe controlled temporary handle conflict if feasible. Record actual tests and results; simulated tests alone are not proof of host behavior.

Run the direct reference suite at least three consecutive isolated times after correction, each with fresh run ID and complete evidence, without discarding failures. Then run full post-change mandatory preflight from repo root:
```powershell
.\scripts\feasibility\science\science-doctor.bat --sync
.\scripts\feasibility\science\science-docker.bat test --suite reference
# Repeat reference invocation twice more, recording each outcome.
.\scripts\feasibility\science\science-wsl.bat test --suite all
.\scripts\feasibility\science\science-docker.bat test --suite all
```
Confirm actual CLI syntax and tool pins from repository. All must exit zero for closure; on any failure, preserve it and investigate, do not count a later lucky pass as resolution. Verify direct reference execution includes unchanged-independent-reference, reference.json numeric evidence, exact native/container scientific state parity and all original applicable runtime checks. Existing full integration/recovery, native unit and legacy regressions must stay green; report updated assertion totals rather than enforcing stale counts. Match final source/config/artifact identity and export current evidence. Inspect final owned container isolation/cleanup and unrelated instances read-only. No Kubernetes validation required or cluster creation.

## 5. Handoff and gate

Provide a dated remediation report under `docs/genesis/development-plan/handoffs/` (suggest `R0_Preflight_Docker_Remediation_YYYY-MM-DD.md`) with branch/commit/dirty source hashes, pre-change and post-change evidence IDs, concrete diff and reason for scope, confirmed cause vs unresolved hypotheses, actual Windows/WSL/Docker results (direct versus delegated), retry diagnostic and injection tests, reference comparison output, cleanup and any remaining limitation. Retain original failure and both files intact. Record current-run evidence locations and exact commands.

Stop for Ari/user review before R0.1. If no root cause is identified but supported transient handling and all repeated gates pass, report the residual uncertainty explicitly; do not claim Windows/security diagnosis. If any required gate fails, report BLOCKED with precise next step. Once approved, reuse the existing R0 prompt without changing its architecture or visual inspector scope. No commit/push/merge without user authorization; preserve supplied architecture documents and avoid unrelated changes. Do not begin R0 implementation or R1/R2 in this remediation.
