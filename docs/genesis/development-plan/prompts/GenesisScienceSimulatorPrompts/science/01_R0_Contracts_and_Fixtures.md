# R0 — minimal contracts, scientific baseline and fixtures

**Status:** draft for user-approved staged execution.  
**Prerequisites:** PREP accepted; native launcher and legacy smoke available.

You are Codex working in the Exodus: Humanity repository. Execute only this stage. Read and apply `docs/genesis/development-plan/prompts/science/00_COMMON_EXECUTION_CONTRACT.md` in full (or the common execution contract supplied with this prompt), the architecture/plan and relevant prior handoff. Inspect live workspace first. Stop if approval or evidence is missing for a mandatory prerequisite.

## Objective

Establish the minimal shared data contracts and independent verification inputs for early orbital POCs, without selecting final schemas/stack or implementing orbital algorithms.

## Tasks

- Inventory existing orbit fixture and API paths. Propose/obtain approval for SI quantities, time representation/epoch, inertial frame convention, reference transforms, precision choice, operation/model IDs and version strategy. Explicitly separate physical from display scale.
- Define typed request/result, capability descriptor, state snapshot, timestamped trajectory segment, valid-until, event candidate, diagnostics/error/unsupported and compute budget semantics. Separate immutable direct input/result from future scenario state revision. Avoid overbuilding future plan/checkpoint schema; record extension points.
- Build smallest schema/codec validation and fixture loader usable by Rust, API, Python reference and test bench; reject ambiguous units/frames, invalid field types, NaN/Inf, negative mass or invalid ranges where applicable, non-increasing time samples, over-budget requests and unsupported model IDs. Contract version check and round-trip tests across languages.
- Prepare versioned fixture catalog: static 3D bodies, recorded analytic circular/elliptical reference trajectories, basic known gravity cases, invalid/error fixtures and deliberately wrong result for comparator. Distinguish synthetic from independently derived references. Include reference provenance, equations, exact inputs and proposed scale-aware tolerances. Agree scientific thresholds before R2.
- Register fixture/schema/contract suites and a discoverable capability/fixture listing in PREP manifest. Maintain legacy smoke as labeled fixture. No requirement to implement final service registry graph, physics, agent or storage.

## Acceptance gate

- Same fixtures load in headless Rust/Python/host and bench adapter (if bench not yet exists, test its data adapter contract); matching units/time/frame and round-trip result.
- Negative cases report expected errors, no silent default/NaN; comparator detects injected mismatch.
- Accepted contract/fixture document and explicit R2 model/tolerance decisions or open-review list. Existing PREP launch/start/stop/regressions work.

In addition to the stage checks, follow the continuing launcher, evidence, regression and handoff requirements in the common contract. Record PASS/FAIL/BLOCKED/NOT RUN; do not hide failures. Stop for user review. No transition to next stage; no commit/push/merge without authorization.

## User-facing verification

Run `science-test.bat --suite contract` and `--suite reference`; show a fixture listing and one positive and negative typed result; start/status/stop via common lifecycle. No visual result is required until R1.
