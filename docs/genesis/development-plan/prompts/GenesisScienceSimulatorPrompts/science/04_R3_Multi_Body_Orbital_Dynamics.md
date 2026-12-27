# R3 — bounded 3D multi-body gravitational mechanics

**Status:** draft for user-approved staged execution.  
**Prerequisites:** R2 accepted. Independent reference and live trajectory viewer available.

You are Codex working in the Exodus: Humanity repository. Execute only this stage. Read and apply `docs/genesis/development-plan/prompts/science/00_COMMON_EXECUTION_CONTRACT.md` in full (or the common execution contract supplied with this prompt), the architecture/plan and relevant prior handoff. Inspect live workspace first. Stop if approval or evidence is missing for a mandatory prerequisite.

## Objective

Determine feasibility of mutual gravity, perturbations and short-horizon system evolution before collision outcomes or billion-year models.

## Tasks

- Propose supported body counts, mass/distance ranges, time horizon and solver options, including reference integrator, error/energy/momentum/center-of-mass tolerances, cost caps, close approach policy. Evaluate existing reference tooling and REBOUND only as an independently validated candidate if approved. Do not imply exact chaotic long-horizon prediction.
- Implement bounded 3D Newtonian mutual gravitational acceleration and propagation, including star + three planets + moon + minor body kickoff fixture. Explicit model choice for any test-particle approximation or ignored interactions. Compare at least two appropriate approaches or step settings against an independent higher-accuracy reference; select only provisional candidate based on evidence. Return valid segment, confidence/diagnostics, closest-approach data and unsupported/partial status for regime/compute limits. No hidden softening or unstable encounter continuation.
- Tests: symmetric configuration, conservation (where applicable), frame/translation consistency, convergence, known perturbation, near approach vs reference, high-eccentricity cases within range, invalid/finite/budget, cross-platform repeat and load. Measure latency and work vs body count/steps for representative bounded cases; report limitations and prediction horizon.
- Extend live viewer: object IDs/selection, multiple paths, close-approach distance and timestamp marker, reference overlay and model status. Avoid precision jitter from astronomical coordinates; compare actual state vs interpolated rendering.
- Register new direct operations, fixture catalog, and solver/benchmark suite. Maintain R2 operations and regressions; do not add event outcome yet.

## Acceptance gate

- Accepted multi-body test suite compares time-aligned states and invariants under declared assumptions; finite bounded state and error/limit diagnostics, independent reference.
- Live kickoff system displayed, perturbation and closest approach visible, not a scripted animation. No claim of collision resolution or long-term chaotic trajectory.
- Server tests and actual workload profile pass within accepted scope; common lifecycle handles current service set with no agent.

In addition to the stage checks, follow the continuing launcher, evidence, regression and handoff requirements in the common contract. Record PASS/FAIL/BLOCKED/NOT RUN; do not hide failures. Stop for user review. No transition to next stage; no commit/push/merge without authorization.

## User-facing verification

Run current bench, choose star+3 planets+moon+minor-body fixture, compare predicted trajectories and nearest approach. Execute `science-test.bat --suite reference` and relevant benchmark suite documented in manifest; stop.
