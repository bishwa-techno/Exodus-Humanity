# R6 — first coupled stellar and planetary environment

**Status:** draft for user-approved staged execution.  
**Prerequisites:** R5 accepted runtime and R3 orbital/flux input availability. R9 exploration may be separate, not required.

You are Codex working in the Exodus: Humanity repository. Execute only this stage. Read and apply `docs/genesis/development-plan/prompts/science/00_COMMON_EXECUTION_CONTRACT.md` in full (or the common execution contract supplied with this prompt), the architecture/plan and relevant prior handoff. Inspect live workspace first. Stop if approval or evidence is missing for a mandatory prerequisite.

## Objective

Implement a small scientifically justified chain from stellar irradiation to planet environment, with explicit time/coupling and model validity.

## Tasks

- Before code propose literature/independent reference calculations, simple stellar age/luminosity/radiation model within stated validity, orbital flux definition, mass/radius/gravity, atmospheric column mass/pressure, aggregate energy balance and conserved water inventory/phase partition. Agree supported inputs, equations, parameter ranges, conservation and convergence tolerances. Where a valid joint physical model cannot be justified, return unsupported or narrow scope rather than inventing a coupling.
- Register domain modules as reusable scientific operations and bounded state transitions. Start fixed stellar luminosity then bounded evolutionary changes if approved; use irradiance and orbit-derived flux with averaging method explicitly stated. Basic temperature/pressure/water results use declared assumptions; no universal Earth-like mapping.
- Extend scenario runtime for typed dependency ordering (parallel only independent) and explicit coupling (e.g. iterate climate/atmosphere/water within tolerance/iteration budget; stop/partial on non-convergence). One canonical time and appropriate domain substeps; do not use long aggregate steps for actual orbit integration. Preserve accounted inventories and accepted revisions.
- Reference fixtures: fixed values/analytic limiting cases for gravity/flux/pressure/equilibrium, variation with star distance/luminosity/albedo, no water/zero input and phase boundaries, mass/energy accounting where model defines it, timestep/refinement, convergence, invalid state and upper work bound. Avoid claiming habitability from temperature alone.
- Bench: selected target planet property editor, observed/calc radiation, temperature/pressure/water/ice charts vs age, compare reference and two scenarios, show model validity/uncertainty. No high-end terrain/atmosphere visuals required.
- Register new operations, plans, fixtures, reference suite and dashboard panels in common lifecycle. Direct operations remain bounded, scenario jobs background, no LLM requirement.

## Acceptance gate

- Accepted model equations/reference ranges and independent comparisons pass; flux/pressure/temperature/water trends and inventory closure as appropriate; coupling converges within cap or clearly reports unresolved; invariant/timestep checks and bounded cost recorded.
- Demonstrate variation of distance/luminosity or inventory with real science results and charts, not scripted outcomes. R5 state/replay and prior science regressions pass; complete current services launch with one command.
- Exact full planet/stellar evolution, escape, habitability and long-term capacity remain unproven.

In addition to the stage checks, follow the continuing launcher, evidence, regression and handoff requirements in the common contract. Record PASS/FAIL/BLOCKED/NOT RUN; do not hide failures. Stop for user review. No transition to next stage; no commit/push/merge without authorization.

## User-facing verification

Run `science-run.bat`, choose fixed-orbit planet scenario, vary irradiation or water inventory, inspect real temperature/pressure/water evolution and reference error. Run reference/coupling/scenario tests; stop.
