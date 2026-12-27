# R7 — richer scientific coupling and long-term evolution

**Status:** draft for user-approved staged execution.  
**Prerequisites:** R6 accepted initial coupled environment and R5 runtime.

You are Codex working in the Exodus: Humanity repository. Execute only this stage. Read and apply `docs/genesis/development-plan/prompts/science/00_COMMON_EXECUTION_CONTRACT.md` in full (or the common execution contract supplied with this prompt), the architecture/plan and relevant prior handoff. Inspect live workspace first. Stop if approval or evidence is missing for a mandatory prerequisite.

## Objective

Incrementally extend model coverage and multi-timescale evolution without attempting a research-grade planetary simulator.

## Tasks

- Break this gate into separately reviewable sub-slices: (a) interior cooling/tidal heat and geology/outgassing; (b) atmosphere escape/replenishment plus contextual magnetic/stellar forcing; (c) selected geochemical reaction/inventory and environmental feedback; (d) aggregate long-term evolution, event aggregation and transitions. Before each, propose/approve equations, references, applicability, input/output units and budgets; do not implement unapproved models in bulk. Unsupported phenomena remain explicit. Magnetosphere is not universal protection; CO2 alone is not an energy fuel.
- Extend shared registry with independently testable capabilities; model coupling owns source/sink mass/element/energy flux where applicable. Implement only approved aggregate approximations; no detailed plate tectonics, research-grade CFD, genetics, ecosystems or civilization. Track uncertainty/model version and physical bounds.
- Extend runtime with controlled step adaptation based on model/event limits, time/event handling, aggregate minor impacts only with validated statistical assumptions. Localize significant events, accept checkpoint, interrupt, recalculate affected models and resume. Long chaotic orbital paths are not exact; use validated model regimes/horizon or refuse. Distinguish provisional 100k-year aggregate step from orbital substeps.
- Per sub-slice independent reference fixtures, limiting conditions, budget/finite units, sensitivity, conservation/closure, convergence under refinement, event sampling independence, coupled stress and non-convergence. Test post-impact before/after scenario and supported fallback/partial reporting. Test deterministic/reproducible seed streams and checkpoint resume.
- Bench incremental charts: heat/volcanism/inventory, gas/water/temperature, escape/radiation and selected geochemistry; model assumptions and uncertainty, event log and time scale. Compare state at same age. Preserve prior accepted test sources.
- Record representative CPU/memory/storage/payload, latency under mixed fast/scenario work and compute per simulated interval for tested workload. Do not claim 5Gyr target or cloud/player capacity; calculate only measured scoped work. Keep user-visible command and regression registry current. Stage may end in bounded accepted partial scope if user explicitly approves deferrals.

## Acceptance gate

- Each implemented sub-slice has reviewed independent test matrix and model restrictions; accepted long-term result is reproducible within specified tolerance with coherent events and accounted quantities, or stops honestly.
- Post-impact evolution demonstrates only supported linkages; charts show actual numerical results and uncertainty. Model validity and non-convergence paths tested.
- Parameterized measured workload report, no production/server-cost commitment. R6/R5/earlier regression and full-current-set launch pass. Unimplemented science explicitly cataloged, not claimed complete.

In addition to the stage checks, follow the continuing launcher, evidence, regression and handoff requirements in the common contract. Record PASS/FAIL/BLOCKED/NOT RUN; do not hide failures. Stop for user review. No transition to next stage; no commit/push/merge without authorization.

## User-facing verification

Run `science-run.bat`, choose approved coupled fixture, compare before/after an impact or changed stellar forcing over a bounded timescale; show states, inventory and errors. Execute all applicable reference/scenario/performance suites, stop.
