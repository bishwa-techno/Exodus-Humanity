# R2 — elementary orbital physics vertical slice

**Status:** draft for user-approved staged execution.  
**Prerequisites:** R0 accepted scientific thresholds/contracts; R1 native bench and server.

You are Codex working in the Exodus: Humanity repository. Execute only this stage. Read and apply `docs/genesis/development-plan/prompts/science/00_COMMON_EXECUTION_CONTRACT.md` in full (or the common execution contract supplied with this prompt), the architecture/plan and relevant prior handoff. Inspect live workspace first. Stop if approval or evidence is missing for a mandatory prerequisite.

## Objective

Implement the first actual reusable physical capability and prove server-to-visual trajectory with independent reference.

## Tasks

- Preflight review: Newtonian point-mass two-body/central-force vacuum model under bounded assumptions, supported masses/radii/distances/time and numerical precision. Propose analytic and independent Python reference, integration method comparison (evaluate existing Verlet fixture rather than assume final choice), tolerances for relative/absolute states, period, invariants and convergence. Stop if criteria unapproved.
- Implement Rust domain routines for acceleration, derived orbital quantities where defined and bounded trajectory propagation from initial position/velocity. Distinguish restricted central mass and mutually moving two-body assumptions if supported; state frame/epoch/integration interval, sample timestamps and valid-until, finite/error/unsupported statuses. Reject unsupported collision/near singular cases or stop with invalidity, not a fabricated continuation.
- Register capability IDs/version and expose via direct Calculation Service. Avoid LLM, plan orchestration and implicit scenario writes. Bounded work and request budgets, cancellation where applicable; no HTTP call per substep. Measure actual reference error and server latency separately (direct kernel, IPC, API, client).
- Extend bench T03–T05: gravity vector/result, circular/elliptical/inclined reference path and actual overlay; adjust validated mass/initial-state/interval, request live bounded trajectory; animation uses same contract as fixture mode. Reference source and errors visible.
- Test analytic gravity direction/magnitude, two-body cases, invalid inputs, convergence under refinement, energy/angular momentum where applicable, repeat/platform parity, timeout/budget, stale response handling. Preserve prior tests; compare reference vs computed result at same physical times.
- Register current operations, build, reference fixtures and UI demo in common launch/suite manifest.

## Acceptance gate

- Accepted scientific tests all pass within reviewed limits, with numeric observed errors/reference source and convergence; no unsupported behavior mislabeled as science.
- Live server output replaces recorded fixture in same viewer; displayed trajectory and reference agree within agreed error; explicit diagnostics/validity; visual and numerical evidence separate.
- Direct call remains state-free/agent-free; native integration and compatible prior tests pass. Conditional container parity report. Baseline latency/CPU/RSS measured, not declared production SLA.

In addition to the stage checks, follow the continuing launcher, evidence, regression and handoff requirements in the common contract. Record PASS/FAIL/BLOCKED/NOT RUN; do not hide failures. Stop for user review. No transition to next stage; no commit/push/merge without authorization.

## User-facing verification

Run `science-test.bat --suite reference` then `science-run.bat`; choose circular/elliptical fixtures, change mass or velocity, request real trajectory, compare and animate, inspect error and timing. Stop with common command.
