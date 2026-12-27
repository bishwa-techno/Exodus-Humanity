# R4 — event localization, collision response and four interventions

**Status:** draft for user-approved staged execution.  
**Prerequisites:** R3 accepted bounded propagation and closest approach.

You are Codex working in the Exodus: Humanity repository. Execute only this stage. Read and apply `docs/genesis/development-plan/prompts/science/00_COMMON_EXECUTION_CONTRACT.md` in full (or the common execution contract supplied with this prompt), the architecture/plan and relevant prior handoff. Inspect live workspace first. Stop if approval or evidence is missing for a mandatory prerequisite.

## Objective

Prove supported event detection and outcomes across a rendered trajectory without sacrificing timing accuracy or silently inventing physics.

## Tasks

- Preflight choose collision/encounter geometry, event candidate/swept search + localization method, time/distance tolerance, root/refinement policy, supported impact regime and minimal outcome model. Explicit assumptions, energy/momentum/material accounting and unsupported cases. Do not assume complete fragmentation or atmospheric entry physics.
- Implement event candidates within propagation intervals, event localization against high-resolution independent reference, stop at accepted contact or regime boundary before end-of-request; no event for near miss. Handle simultaneous events with deterministic tie rule and bounded search. Treat grazing/high-speed/small-body cases; do not rely on rendered frames. Do not propagate through unresolved collisions.
- Add four typed bounded interventions: deflect asteroid, alter planet/moon trajectory, remove celestial object, create comet using position and velocity. Validate preconditions/limits and reference state. In direct mode return proposed modified input/state, not mutate committed timeline. Account for external momentum/energy/mass injection/removal; apply supported collision outcome through domain routine, explicitly declare approximation and limitations.
- Test hit, miss, graze, swept crossing between samples, initial-overlap/invalid geometry, reference event timing, repeated calls and budgets; all four commands, including deflection/movement that does not cause collision; no forced scripted success. Conservation tests use correct external accounting. Ensure obsolete trajectory invalidation on intervention and visual playback stops exactly at returned event/validity boundary.
- Extend bench intervention panel, prediction path, contact marker/time, pending vs accepted/synthetic outcome, event log and reference comparison. Model unsupported effects visible, not decorative physics.
- Register collision/intervention operations and fixtures, update shared launch and test suites; no stateful simulation runtime yet.

## Acceptance gate

- Agreed event test matrix passes; misses not false positives, crossing detectable within supported model, event localization error within agreed bounds and no post-event path from stale segment.
- All four player powers demonstrate scientifically computed effects with validated parameters, including non-collision outcomes; direct mode no implicit state writes.
- Minimal impact outcome scientifically accounted within model scope or explicitly unsupported; no claims about full geophysical consequences. R2–R3 regressions and lifecycle pass.

In addition to the stage checks, follow the continuing launcher, evidence, regression and handoff requirements in the common contract. Record PASS/FAIL/BLOCKED/NOT RUN; do not hide failures. Stop for user review. No transition to next stage; no commit/push/merge without authorization.

## User-facing verification

Run `science-run.bat`; select hit/miss fixtures; test each intervention, watch validity stop/contact time and event diagnostics; run reference/event suites through `science-test.bat`; stop.
