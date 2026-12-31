# Codex Prompt — R0-R Final Correction and Verification

**Project:** Exodus: Humanity / Exoplanet: Genesis — Mode A  
**Stage:** R0-R final correction, requalification and visual acceptance  
**Date:** 2026-12-31  
**Working branch:** `feasibility/science-r0-r`  
**Reviewed revision:** `1523dd2e8f3eb3f265cac2e995017eba0aa5eea9`  
**Scope:** Prototype scientific foundation only; no production migration or new physics engine.

## 1. Objective and acceptance boundary

Complete the outstanding R0-R review correction, prove that malformed scientific-context references are rejected without panic, and requalify the complete scientific foundation on the exact corrected source. Reconcile existing visual evidence with the user's manual review and establish explicit graphical verification requirements for subsequent stages.

The project owner has viewed the R0-R visual inspector manually. Their feedback is that visual output alone is insufficient to judge whether calculations are correct without meaningful graphical context such as moving objects and interception scenarios. This is not a claim that any scientific calculation has passed or failed, nor blanket sign-off of every visual checklist item.

R0 is a representation, mathematical and contract foundation. R0 playback is recorded analytical data, not a live scientific integrator. Do not introduce a production physics solver to make R0 visuals more impressive. R1 is the engineering visual test bench; R2 onwards supplies real calculated trajectories and event results. Treat the R1–R4 visual requirements below as a proposed plan addendum for Ari/user review, not authorization to implement later stages.

## 2. Read before editing

Inspect repository instructions, current branch/HEAD/status, upstream branch, and the stage manifest and suite registrations. If local HEAD has advanced, review the intervening changes rather than reverting or blindly applying line-number-specific changes. Preserve all user edits and evidence.

Read at least:

- `docs/genesis/development-plan/handoffs/R0_R_Progress_and_Acceptance_2026-12-31.md`
- `docs/genesis/development-plan/R0_Foundation_Promotion_Plan.md`
- `docs/genesis/decisions/R0_R_Hardening_Decisions.md`
- Active scientific foundation/data, calculation, simulation, domain and stagewise architecture documents; locate their current repo paths instead of creating duplicate authority documents.
- `prototypes/science-platform/foundation/src/effects.rs`, associated wire/context contracts, CLI/report logic, tests, `effects_generate.py`, `corpus_generate.py`, extension fixtures and harnesses.
- `prototypes/science-platform/manifest.json` and scripts in `scripts/feasibility/science/`.
- `docs/genesis/technical-research/visual-reviews/R0_R_Visual_Review_2026-12-31/R0_R_Visual_Overview.html`
- Same directory: `R0_R_Visual_Overview.pdf`, `R0_R_Visual_Test_Atlas.html`, associated screenshots, media, data, capture metadata and any generated checklists.

The earlier review found R0-F01 (reader parity/authority) and R0-F02 (math invariant hardening) closed in the inspected code; R0-F03 (effect/context accounting) substantially addressed, with the residual issue below. Independently verify these findings; this statement is not a substitute for execution.

## 3. Mandatory correction R0R-F01 — safe handling of invalid contributor references

### 3.1 Finding

In `foundation/src/effects.rs`, the `overlap` function indexes `parents[&b.entity_id]` and `parents[&a.entity_id]` (around lines 129–150 of the reviewed revision). In explicit mode the outer loop validates contributor `a` before comparing it against contributor `b`, whose validation may not yet have happened. In automatic and hybrid modes, candidate sorting accesses `parents[&map[s].entity_id].len()` (around lines 378–394) before the candidate is validated by `contributor(...)`.

A structurally valid v2 descriptor can contain a syntactically valid entity ID not present in the selected immutable world snapshot. These lookup paths can panic rather than return a typed `E_MISSING` rejection. This is a code-review finding; reproduce on the actual Rust build before claiming the pre-fix panic was observed. Python/.NET structural acceptance of such a DTO is valid: they are not the canonical scientific semantic validator.

### 3.2 Reproduce before fixing

Create isolated mutations from existing v2 cases, not edits to historical fixture files. Keep request shape, subject, scope, effect, units and other fields valid. Save input, expected rejection, actual output, exit status and source identity. Exercise direct Rust functions and real Rust CLI/validation paths. At minimum:

| Case | Mutation and purpose | Expected after fix |
|---|---|---|
| A | Explicit request with one referenced contribution whose entity ID is absent | Typed E_MISSING |
| B | Explicit same-effect pair, valid earlier-sorted contribution and invalid later-sorted contribution; e.g. mutate `star-gravity-copy.entity_id` in the appropriate existing duplicate case to a nonexistent ID | Typed E_MISSING; no panic before overlap |
| C | Automatic request with an otherwise eligible contributor referencing missing entity. Retain multiple candidates to force sorting | Typed E_MISSING; no panic |
| D | Hybrid request with valid explicit source and an invalid **non-explicit, non-excluded automatic candidate**, e.g. mutate an applicable `star-magnetic` or `moon-gravity` descriptor after checking selection | Typed E_MISSING; no panic during sorting |
| E | Repeat relevant cases with reordered input and different ID ordering | Deterministic typed rejection, no order-dependent panic |
| F | Excluded/unselected malformed descriptor and other relevant scope combinations | Explicitly documented, consistently enforced policy; no panic or silent acceptance if policy requires all references valid |
| G | Valid automatic, explicit and hybrid cases; legitimate same-effect duplicates/aggregate overlap; cross-effect descriptors and unknown metadata | Prior expected results, including E_DOUBLE_COUNT and other established diagnostics, unchanged |

Inspect exact canonical fixture IDs first; names above illustrate mutations. Ensure a missing entity, not an invalid source key or unrelated malformed field, drives the test. For hybrid, mutating only an explicit contributor would not exercise the automatic sort failure.

### 3.3 Correct source handling

- Validate all relevant source/entity references and snapshot membership before dereferencing, sorting, scoring or comparing coverage. Establish an explicit rule for the validation of excluded/unselected descriptors, consistent with existing documented scientific semantics. If existing policy is ambiguous, document and flag the smallest defensible decision; do not silently alter selection policy.
- Replace unchecked map lookups on paths reachable from untrusted inputs with checked access or a verified intermediate representation whose invariant is demonstrable. Use fallible preparation of sort keys before sorting where appropriate. Audit adjacent context resolver indexing for analogous defects.
- Preserve `E_MISSING` and useful diagnostic path/context for dangling entity references. No panic, unexpected termination, stack trace or fabricated fallback value. Do not hide errors using `catch_unwind`, unchecked default lookups, or broad exception suppression. Unknown data is not zero.
- Preserve the existing explicit/automatic/hybrid semantics, coverage, cross-effect handling, aggregate precedence, exclusions, deterministic ordering and immutable scope. No arbitrary scientific threshold changes.
- Add direct regression tests, including pairs in which a later contributor would previously have been accessed before validation. Add versioned negative cases to existing v2 and/or corpus generators as appropriate. Keep the original 41 v2 cases, original eight v1 fixtures and original 80 transport corpus inputs/expectations intact; additions must be distinguishable and justified. If regeneration is necessary, prove historical case content/expectations did not change.
- Rust semantic authority remains sole scientific validator. Python/.NET return structurally valid and scientifically NOT_EVALUATED for valid wire shapes, and reject structurally malformed shapes. No new duplicate semantic validators.
- For direct resolver tests expect E_MISSING. For an expected-success fixture deliberately mutated to fail, distinguish CLI fixture-expectation mismatch (possibly E_COMPARE with nested E_MISSING) from the underlying scientific error. For an intentionally negative fixture, harness PASS means expected scientific REJECTED_SEMANTICS, not successful calculation. Assert the appropriate response shape/status at each layer.

## 4. Environment and full requalification

Use current PREP/PREP-R launcher and environment configuration; no new installation, cluster, paid cloud or production deployment unless separately authorized. WSL Linux and Docker are required profiles. Kubernetes remains feasibility only; do not reopen cluster work for this bug. Resolve actual current command syntax from launchers and manifest; record any equivalent supported commands used.

### 4.1 Preflight

- Record branch/HEAD, dirty status, managed source count/digest, current native workspace pointer (`.local/science/bridge.json` if present), pinned versions and lockfiles, active Docker context/daemon health, and existing service instances/ports. Do not use stale locations from historical handoffs.
- Run `scripts\\feasibility\\science\\science-doctor.bat --sync` (from Windows repo root) or documented equivalent. Confirm sync safety, exact content identity and no destructive changes. Preserve native edits; never reset or clean to force sync.
- Reuse prior full evidence only as a baseline if its exact identity matches source. Original R0-R handoff reports dirty-source tests; capture receipts in visual review identify committed `1523dd2...`, managed source `fb0f1426947663030e89c44ad4c974da0dc7b7481399e2de4d254e9ce92b005d`, captured 2026-12-31T17:13:41.750Z. Those visual receipts do not by themselves prove complete post-commit WSL and Docker requalification. Do not equate different source hashes or normalize away changes.

### 4.2 Targeted tests first

Run the new direct Rust regressions and CLI/corpus reproductions, then the existing `contract`, `foundation-reference`, `hardening`, and `visual-fixture` suites through `science-test.bat --suite <name>` or their registered equivalents. Confirm Rust, Python, .NET and Node adapters execute where required. Run a direct container hardening suite using the supported profile launcher. Prove all negatives return bounded structured results and expected exit status. Preserve before/after receipts and logs.

### 4.3 Entire regression suite

After correction and final source changes, run from the same synced source:

```powershell
.\scripts\feasibility\science\science-doctor.bat --sync
.\scripts\feasibility\science\science-wsl.bat test --suite all
.\scripts\feasibility\science\science-docker.bat test --suite all
```

Report direct vs delegated checks, passed, failed, skipped, blocked, and total counts separately per execution profile. The earlier baseline reported 654 WSL checks and 588 container checks (497 direct + 91 delegated); compare against the prior receipts and explain any count changes, not merely insist on identical totals. Preserve nonempty required suites and all legacy regressions. Cross-language corpus, structural schema generation/check, mathematical boundaries/compile-fail tests, context tests, Node adapter, browser capture and evidence tool checks must remain included with new cases as applicable. No suppressed tests, fake outputs, test count inflation, weakened assertions or retries that conceal failure.

Record exact tested source identity. If changes are uncommitted, say so; do not call them post-commit qualified. Do not commit, merge, push, reset or clean without user authorization. Once an authorized commit is made, rerun doctor/sync and complete suites on that exact HEAD, unless existing receipts demonstrably cover that same committed source and the established policy permits reuse. If Docker/WSL is unavailable, document the exact blocker, commands, status and remediation; do not claim the blocked profile passed.

## 5. R0 visual verification and acceptance

The existing review overview presents 225 captured views, 300 screenshots, 113 canonical report checks and 80 transport corpus inputs; the atlas includes recorded orbit animation, actual screenshot evidence, numerical examples and a coverage map. Verify these against actual artifacts rather than treating counts as proof of correctness. Preserve the historical review directory and reports; do not overwrite them. Record supersession, if any, in a new dated/commit-identified evidence directory.

### 5.1 What to verify now

1. Open the existing HTML overview and atlas locally (and PDF companion as available); confirm screenshots, recorded media, data links and checklist coverage. Check actual viewer for any manually unresolved V01–V07 requirements, rather than inventing substitute checklist IDs.
2. Re-run headless browser tests/capture and a small current-source manual or interactive visual verification on the corrected source. Use the real foundation validation reports and recorded samples. Check console/network errors, selection/ID labels, units, raw state, frame changes, position projection, exact time, playback controls, unknown/missing data, deliberate diagnostics, and effect accounting. Report any limits such as exaggerated radius, off-scale placeholders and equal wall-clock cadence vs recorded scientific timestamp gaps.
3. Show correct typed invalid-context diagnostics where the existing read-only viewer/report adapter supports them; do not manufacture examples or change projection semantics. If not supported, show actual structured report evidence and document the viewer limitation.
4. Preserve automated reference checks as numerical evidence. Independent reference values, tolerances, error metrics and relevant test identifiers should be discoverable from the visual documentation. Screenshots alone cannot prove scientific validity.
5. If launching a viewer, give it a distinct recorded test instance, e.g. `r0r-final-visual` if supported; avoid existing sessions/ports, stop only owned instances, confirm teardown. Keep the user's normal test launchers usable.

### 5.2 Manual sign-off record

Record user feedback exactly in substance: **visuals viewed manually; scientific correctness not inferable without more meaningful graphical context, such as moving/intercepting objects.** This is not a blanket V01–V07 pass or a rejection of the underlying math.

Create a concise table for actual checklist V01–V07 using its original descriptions: requirement, current automated evidence (exact artifact/test link), actual user-observed evidence, status (`PASS_AUTOMATED`, `CONFIRMED_MANUALLY`, `MANUAL_PENDING`, `FAIL`, or `NOT_APPLICABLE` with rationale), remaining action. Separate the two evidence types if both exist. Only mark manual confirmation when the user's observation establishes that specific requirement. Do not ask the user to infer numerical accuracy by eye. If any manual checks still matter, give a short, practical list of the few unresolved appearance/interaction questions, with exact launcher and scenario. Existing acceptance/promotion policy is not silently waived by automated checks; propose any policy change explicitly for Ari/user approval.

## 6. Proposed R1–R4 graphical and quantitative verification plan

Prepare a concise addendum in the final handoff (and reference it from the stage plan if appropriate). This is a planning deliverable; no later-stage implementation now. Confirm stage names/responsibilities against the current development plan and map equivalent milestones if labels differ. Keep the visual bench an engineering tool, not the final Genesis game UI.

### 6.1 Common testing principle

The server provides authoritative scientific states and events; the renderer consumes results, animates/interpolates for display only and exposes exact underlying values. Do not make client extrapolation or a pretty animation the scientific oracle. Build independent reference cases before engine tests; overlay expected vs actual trajectories at matching scientific timestamps. Show measurable error against explicit tolerances, min separation, expected vs actual event type/time, and pass/fail. Use SI quantities and frame identifiers. Exaggerated markers must not be confused with collision radii. Support overview and encounter-local zoom, object tracking, trajectory trails, play/pause, step, reset, time scaling and actual simulation clock. Clearly label calculated, reference, recorded, and display-interpolated data. When a result is unavailable, say so instead of plotting a fabricated trajectory.

### 6.2 R1 — interactive test-bench and reference playback

Create reusable basic graphics, animation, calculation-result adapter and scenario controls, able to load deterministic recorded/reference trajectories before any live solver. Display two moving objects and relative motion, including hit/miss/grazing and between-sample contacts. Reference scenarios use purely prescribed motion, no gravity or collision response; analytical expected events are input fixtures for bench verification, not newly implemented collision physics. For example, let A be asteroid at `(-1000, 0, 0) m` with `v=(100,0,0) m/s`, B a stationary target at origin, summed physical radii `100 m` (synthetic spheres). Then:

| Reference case | Expected analytic result |
|---|---|
| Direct crossing (y=0) | First surface contact t=9 s, center alignment and closest approach t=10 s, separation 0 m |
| Near miss (y=150 m) | Closest approach t=10 s, 150 m separation, no contact |
| Grazing (y=100 m) | Tangency at t=10 s, 100 m separation |
| Moving target B, initially at origin, velocity `(20,0,0) m/s` | Relative speed 80 m/s, first contact 11.25 s, closest approach 12.5 s |
| Between-sample crossing, sample only t=8 s and t=12 s | Both endpoints outside 100 m radius, reference first contact t=9 s; show marker and distinguish sample/interpolation from event truth |

Render both orbits/trails or linear paths in the same frame, show physical radius separately from display marker, separation vs time plot, clock and event markers (contact and closest approach distinct), expected values and underlying sample table. Visual tests check display/replay only. Include at least one recorded circular/elliptic path and scope/frame transition. These synthetic small-scale examples are not realistic planet dimensions; scale may be switched later without changing fundamentals. Do not depict continued post-contact path as physical collision response; it is an explicitly labelled unconstrained reference trajectory.

### 6.3 R2 — actual gravity and trajectory integration

Use approved scientific kernel milestones to replace recorded playback for applicable scenarios with real server-calculated results. Run reference circular and eccentric two-body or test-particle cases, verify orbital radius/period, position/velocity error, conservation of applicable invariants and convergence as the time step changes. Overlay independent analytical/reference and actual paths, show residual plots and numerical status. Scope claims appropriately: fixed central mass vs coupled two-body, integrator and model assumptions, validity horizon. Do not use R0 saved points as if they were live results.

### 6.4 R3 — environmental and multiple-contributor calculations

Extend bench to star/planet/moon/asteroid configurations and multiple gravity contributions when that milestone is approved. Show per-source acceleration vectors, net acceleration, prescribed vs resolved state, source coverage and exclusions. Exercise automatic/explicit/hybrid context, unwanted duplicate source avoidance, frame changes and known unknowns. Compare to independent small-N reference or bounded convergence/invariant checks; do not imply all N-body trajectories have closed-form solutions. Measure calculation latency separately from rendering rate.

### 6.5 R4 — encounters, events and collision correctness

Apply actual event detection when approved. Reuse R1 linear fixtures as deterministic oracles, plus moving gravitational encounter cases using suitably independent references. Detect first contact and close approach, including grazing, near miss and high-speed crossings that discrete endpoint overlap misses. Report event detection time tolerance, physical radius, collision geometry/model assumptions and state/event publication timing. Test step refinement, no duplicate events, misses vs impact, and before/after states. Collision response, fragmentation and long-term simulation remain separately scoped; do not claim them from event detection alone.

For each later stage, require actual output artifacts: machine-verifiable result files and a visual playback/report, not just a screen recording. Plan cross-platform rendering inspection for appropriate milestones, but keep mobile/WebGPU/React Native production decisions outside R0-R. Visual requirements should continue into stellar, climate, geological, hydrology and astrobiology models (field maps, time-series, budgets, known uncertainties), not force those systems into rigid-body semantics. No LLM in immediate calculation path; simulation agents/orchestration deferred.

## 7. Deliverables and final gate

Produce a new scoped handoff under `docs/genesis/development-plan/handoffs/` named `R0_R_Final_Correction_and_Verification_<YYYY-MM-DD>.md` (use actual execution date; avoid overwriting a prior handoff). Include:

- Branch, baseline, exact final tested source/HEAD and dirty state, environment and current pointer, changed files and rationale.
- R0R-F01: before reproduction and after direct/CLI/cross-language evidence, explicit excluded/unselected policy, checked lookup audit and remaining limitations.
- Regression gate table: original and new tests, counts by actual profile/direct/delegated, command, exit code, source hashes, evidence paths, any blocker or skip; visual/browser capture provenance separately.
- Original V01–V07 checklist evidence and user feedback, any narrowly scoped remaining manual actions, new visual report paths if generated.
- Proposed R1–R4 graphical requirements and explicit distinction between reference playback, live scientific calculation and event detection.
- A clear decision: `TECHNICAL PASS`, `TECHNICAL FAIL` or `TECHNICAL BLOCKED`, plus separate manual and Ari/user acceptance states. Final R0-R accepted only when required technical and manual/approval gates are actually met. A successful technical run is not automatic approval to promote foundation packages or start R1.
- A short recommended next action: resolve residual gates if any; otherwise request Ari/user review to authorize the next stage and any separate promotion/migration prompt.

Update existing decision/promotion/plan references only where necessary; do not create a parallel architecture authority or relabel prototype as production ready. Keep evidence traceable and bounded (avoid dumping redundant large screenshot sets or transient secrets). Do not create unrelated production services, cluster resources, AWS spend, game features, live physics solvers, agent/MCP tooling, Godot or Unity integration. Preserve the flagship Exodus direction and Genesis Mode A baseline.

Stop after completing this stage and report what was actually executed, what remains unverified, exact handoff location and concise findings. Await user instructions for commit/push, R1, and promotion.
