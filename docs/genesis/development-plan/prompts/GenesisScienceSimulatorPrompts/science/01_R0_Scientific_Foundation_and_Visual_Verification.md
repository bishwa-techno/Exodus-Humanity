# Codex execution prompt — R0: Scientific Data, Mathematical Foundation and Visual Verification

**Project:** Exodus: Humanity / Exoplanet: Genesis — Mode A  
**Date:** 31 December 2026 | **Revision:** 0.2 | **Status:** Ready for user-authorized R0 execution  
**Suggested repository destination:** `docs/genesis/development-plan/prompts/GenesisScienceSimulatorPrompts/science/01_R0_Scientific_Foundation_and_Visual_Verification.md`

## 1. Mission and boundaries

You are Codex working in the existing Exodus-Humanity repository. Implement the R0 scientific foundation in incremental, reviewable work packages R0.1–R0.6. Deliver a working, tested common mathematical/data library, versioned scientific data contracts, independent numerical reference fixtures and a small **visual foundation verification tool**. Do not implement R1's full graphics/animation test bench, R2's production orbital solver, later scientific services or production game code.

The user wants substantial R0 progress, not another architecture-only report. Start with a short design decision record, then implement and verify the bounded work packages in order. Proposed defaults in this prompt are the working defaults for this execution; document them and justify any alternatives. Stop for a decision only when a material conflict with the agreed architecture, an unapproved dependency/platform change, an unsafe operation, or a mandatory preflight failure prevents progress. Do not skip a failed gate or silently change earlier stages' acceptance criteria.

### Required inputs

Locate the latest versions in the checkout or the user-provided architecture package. Read the repository's AGENTS.md and common execution contract, then:

- `01_Exodus_Master_Vision.md`, `02_Genesis_Mode_A_Baseline.md`, `03_Genesis_Architecture_Kickoff.md`.
- `01_Genesis_Umbrella_Scientific_Service_Architecture_v0.3.md`
- `02_Genesis_Scientific_Data_and_Mathematical_Foundation_v0.3.md`
- `03_Genesis_Scientific_Calculation_Service_Architecture_v0.3.md`
- `04_Genesis_Scientific_Simulation_Service_Architecture_v0.3.md`
- `05_Genesis_Scientific_Domain_Service_Architectures_v0.3.md` (domain boundaries; no domain solver implementation).
- `06_Genesis_Science_Stagewise_Development_Plan_v0.2.md` (R0.1–R0.6, F01–F12).
- Existing PREP-R handoff, remediation evidence and Kubernetes ADR; original `01_R0_Contracts_and_Fixtures.md` and R1 prompt if present.

If newer approved architecture versions exist, reconcile the differences. Record actual paths and versions. If the v0.3 package is not in the repository, ask the user to supply/import it rather than guessing its contents. Preserve the original R0 prompt as history; this prompt supersedes it for this execution. **Explicit scope revision:** a small read-only reference/fixture viewer is now part of R0. The previous R0 acceptance statement “no visual result required until R1” remains historical. Full WebGPU graphics, live scientific API consumption and production animation remain subsequent work.

### Architectural invariants

- Separate the low-latency calculation lane from the longer-running simulation lane. No LLM or agent in R0 or the direct numerical path.
- Use shared scientific primitives and versioned typed domain contracts; do not build a monolithic universal scientific object or arbitrary dictionary-based solver.
- Scientific calculations are server authoritative; the client only renders data, presents diagnostics and interpolates within explicitly valid recorded playback intervals.
- One scientific chronology and immutable snapshots now; future lineage identifiers are permitted, saved-game branching/persistence is not.
- Explicit, automatic and hybrid environmental context are supported as contract modes. Missing environmental data is unknown, not zero.
- Discrete bodies and compound systems are first-class descriptions; only required numerical views need materialization. No universal per-tick recomputation.
- Keep evidence classes distinct: analytical reference, synthetic fixture, legacy feasibility endpoint, actual implementation. No claimed scientific model validation from visual appearance or synthetic examples.
- No Godot. Unity deferred; Android native feasibility deferred. No AWS provisioning. WSL and Docker are the local verification platforms; Kubernetes remains optional and blocked pending its existing TLS issue resolution.

## 2. Preflight (mandatory, before editing)

Inspect current git branch, commit, dirty files, upstream and tool versions. The previously reviewed remote PREP-R baseline was `feasibility/science-prep-r`, commit `173502622fdbd02c74632e3f9a56918bf69a30e2`; verify ancestry and actual current head rather than blindly resetting or checking out a historical hash. Suggested working branch: `feasibility/science-r0` based on the approved PREP-R source. Preserve user changes, do not merge/push/commit without explicit authorization. If branch creation is not appropriate, report the intended branch and work on the authorized checkout.

Inspect:
- `prototypes/science-platform/manifest.json`, its declared managed source roots/extensions, suites, build inputs, profiles and components.
- `scripts/feasibility/science/` (controller, bridge, runtime, suites, profile dispatch, snapshot/export, Docker, Kubernetes, safe start/stop, recovery tests).
- Legacy Rust orbit worker and Python reference in `prototypes/platform-feasibility/science/`, .NET host in `prototypes/platform-feasibility/host/`.
- Existing browser rendering POC, its launcher and pinned Node/toolchain if present; do not assume renderer portability.

From Windows repository root use the supported existing commands (confirm CLI help/source):

```powershell
.\scripts\feasibility\science\science-doctor.bat --sync
.\scripts\feasibility\science\science-wsl.bat test --suite all
.\scripts\feasibility\science\science-docker.bat test --suite all
```

Capture outputs, actual exit codes, source/config identity, artifact hashes and current-run evidence export. Previously pinned Rust 1.91.1, .NET 10.0.401 and Python >=3.12 are reference pins, not permission to upgrade. Use the installed environment. Verify WSL/Docker parity according to actual declared profiles and identify host-delegated checks. If mandatory preflight fails, preserve evidence and stop for remediation. Do not disturb the existing user instance/port 5091 or unrelated processes. Kubernetes TLS blocker is out of scope; do not disable security or alter trust.

## 3. Proposed implementation layout and dependency rule

Use existing repository conventions; candidate location `prototypes/science-platform/foundation/` for shared Rust library, versioned schemas, reference fixtures and codecs/tests. A small read-only viewer can live under an equally managed `prototypes/science-platform/visual-foundation/` location. Keep separate from legacy feasibility code; avoid cloning its existing physics algorithms as the new foundation. Prefer the existing Rust toolchain for canonical numerical types, Python for independent references, .NET for API-boundary codec verification and browser-JavaScript for fixture consumption. Do not create four independent physics implementations.

Evaluate reuse or small implementations of vector/unit/serialization libraries on license, locked build reproducibility, semantics, numeric behavior and availability; record decision. Prefer already available dependencies. New dependencies must be pinned with lockfiles, checked for compatible license and reviewed if they require a new toolchain, paid service or security/environment change. Maintain all existing baseline lockfiles unless a justified change is required.

## 4. Work packages (implement, test, record evidence after each)

### R0.1 — Quantities, scalar and vector mathematics

Create DEC-01 before coding; agree via documented working defaults:

- Canonical internal SI, finite f64; explicit unit and quantity semantics at boundary. Seven SI base-dimension exponents with named order; checked exponents and compatible addition/subtraction, multiplication/division with derived dimensions. Keep energy vs torque and absolute vs differential temperature distinct; document supported operation set, reject unsupported conversions. No unrestricted symbolic algebra.
- Typed Position, Displacement, Velocity, Acceleration, Force or equivalent dimension/semantic wrappers. Minimal vector operations: addition/subtraction where meaningful, scalar scaling, dot/cross product, norm, guarded normalization. Point minus point gives displacement; point plus displacement gives point; point plus point invalid. Validate finite results (including overflow), zero division/zero norm and domain-specific sign constraints (e.g. positive physical mass). Negative coordinate components are valid.
- Define dimensionless values, angle semantics, absolute/delta Celsius conversions, and at least common SI conversions (km/m, kg/g, s/min/h; astronomical unit only if documented exactly). Unknown units and invalid quantity semantics reject; do not silently accept "kg" as force or clamp values.
- Specify domain metadata, scientific system representation and world/context contracts at design level; implement their storage contracts later in R0.4.
- Define a stable, machine-readable error vocabulary with path/code/context, and test boundary rejection, arithmetic and conversions. Example exact/near-exact checks: 1 km = 1000 m; 0 °C absolute = 273.15 K; delta 10 °C = 10 K difference; cross of x and y unit vectors gives +z; 3-4-5 norm. Document floating-point comparison and representability bounds.

**Exit:** type/unit tests, invalid inputs, dimensional semantics and decision notes. No physics solver.

### R0.2 — Spatial reference frames and rendering projection

- DEC-02: initial right-handed Cartesian inertial frames, explicit identifiers/origin and orientation conventions, canonical meters. Implement only supported static translations (and rotation only if explicitly justified and tested); reject unsupported time-dependent/rotating-frame dynamics, unknown frames, mismatched frame/time operations. Positions are not vectors anchored at the origin by default.
- Relative coordinates, validated frame transform contract, reversible supported transform. Separate camera-relative/render projection units and physical positions. No cast to f32 global coordinates before subtracting local origin; provide a fixture and tests demonstrating lost detail with naive f32 and the correct supported relative projection. f64 also has finite resolution; do not promise arbitrary precision. No relativity.
- Test translated origin, known axes, round-trip, large coordinate vs small separation within representable range, frame mismatch, immutable source state after display projection.

**Exit:** frame and projection math/tests; initial visual fixture view can now be previewed.

### R0.3 — Scientific time

- DEC-03: a documented simulation epoch and time scale, signed integer whole seconds + normalized integer nanos [0,999999999], checked duration arithmetic and comparison. Exact integer seconds encoded as canonical decimal strings for JavaScript-safe transport. Use checked ranges; explicitly support or reject negative epochs and pre-epoch timestamps according to the documented convention. Reject noncanonical/malformed integer representations, mixed epochs/time scales, overflow and invalid fractions. Do not equate simulated coordinate time with absolute relativistic time.
- Local elapsed f64 seconds only within documented representable range; never subtract large absolute ages as f64. Define Julian-year convention only if required (365.25 days) and distinguish wall, scientific and playback clocks.
- Test large epoch (e.g. 1 billion Julian years = 31557600000000000 seconds) + 1 ns / 1 ms survives JSON and subtraction exactly; ordering, carry/borrow, negatives if supported, max/min overflow, time mismatch. Test Rust/Python/.NET/browser parsing for exact string preservation; browser may use BigInt or explicit exact string handling.

**Exit:** time tests and portable timestamp fixtures; playback can inspect exact timestamps without rounding them to JS Number.

### R0.4 — Typed scientific contracts and fixture-backed context

Implement minimal DEC-04 schema/codec and bounded in-memory registry; small enough to review. Version immutable IDs and schema evolution. Do not introduce DB, production HTTP scientific API, service scheduler or universal base class.

1. Entities: stable universe/world/entity/kind references, component state references; physical properties, kinematics, size/shape and material inventory (basis, units, phase and unknown remainder). One authority for each property.
2. Systems: typed containment/component/orbit/dependency relationships; layered, lumped, spatial-field and population/network representation descriptors. Small synthetic planet/ocean/atmosphere/geological region/six-zone descriptors; ecology or methane-based system may be a hypothetical descriptor only. No climatic, ecological or biological algorithm. No large field allocations.
3. State: world definition vs immutable coherent scientific snapshot, world/timeline/revision/time/frame and versioned state references, validity intervals, provenance, exact/fixture lookup. Reject expired/missing components; no stale state masquerading as current. Future branch lineage optional, no saving/branching.
4. Environment/context: explicit subject and background entities/fields; automatic selection from fixture registry via a simple documented deterministic selector; hybrid overrides with documented precedence. Required dependency/source IDs, inclusion/exclusion and reasons, roles, validity/frame/coverage. Static uniform vector/scalar fixture field only. Reject ambiguous override, duplicate physical source or double-counting a parent aggregate and child inventory; distinguish unknown from zero. Do not infer real gravitational fields from synthetic data.
5. Thin direct calculation/scenario contracts: typed operations/model/version, input/result, trajectory samples, valid-until, event candidate, proposed transfers, diagnostic/evidence status, compute bounds, result status (unsupported/invalid/partial as applicable). Budget fields are validated descriptors, not a live scheduler. Preserve immutable input/base revision; no result may commit state. Unsupported science explicitly reports unavailable. Minimal model descriptor carries assumptions, regimes, fidelity, units/frames, error/budget and provenance.
6. Schema version and explicit unknown field compatibility policy; required fields, type/range constraints, sizes and reference integrity. Bounds checks before allocations; typed errors for invalid or unsupported requests. Implement codecs for Rust, Python and .NET; browser reads the same catalog. Test independently using the same canonical on-disk JSON and expected semantics. Don't merely echo strings in a round-trip or run all parsers through a single implementation. Canonical semantic equality vs byte identity must be documented.

**Exit:** F04–F10 positive/negative tests, codecs agree semantically; no scientific simulation or calculation endpoint claims.

### R0.5 — Independent reference data, comparator, and visual fixture inspector

DEC-05: reference derivation, metadata, supported regime, units/frame/time, exact inputs, expected outputs and tolerances. Pure reference generation is allowed; a reference script must not import or call the implementation under test to generate its own expected outputs. Retain existing SciPy/legacy reference unchanged. Document sources, formulas and assumptions; no downloading unapproved scientific data.

Provide versioned catalog (stable IDs, schema, evidence class, provenance):

- **S01 Solar system:** star, three planets, moon and asteroid, explicit masses/positions/velocity/size and IDs. Synthetic arrangement, not a prediction.
- **S02 Frame precision:** local landmark offsets, translated origin, large coordinate and camera-relative view; expected coordinates from independent arithmetic.
- **S03 Time:** large epoch and fine increments, invalid malformed/overflow pair.
- **S04 Composite planet:** atmosphere/ocean zones and land/geological regions, material inventory, bounded synthetic scalar/vector field and relationship graph. No climate or habitability score.
- **S05 Reference trajectory:** analytic circular and elliptical sample data with timestamped position/velocity, source inputs and valid interval. Derive independently (e.g. parameterize ellipse by eccentric anomaly E, x=a(cos E-e), y=a sqrt(1-e²) sin E; t from Kepler's equation with specified mu; choose explicit E samples, no implemented propagation solver). Circle is e=0. Include known simple gravitational acceleration reference, G/m/r assumptions; label reference only.
- **S06 Environmental context:** explicit/automatic/hybrid resolved source set, uniform synthetic acceleration vectors with listed source; missing/excluded/expired/duplicate cases.
- **S07 Negative and comparison trials:** malformed/unit/frame/time/ID cases, non-monotonic samples, deliberate numeric mismatch, unknown model and rejected budget. Valid/invalid status expected independently.
- **S08 Transfer proposal:** synthetic material transfer pair with balanced inventory and rejected imbalance; no hydrology execution.

Use scale-aware comparator |actual - reference| <= absTol + relTol*|reference|, with finite nonnegative tolerances, compatible units and finite operands; protect arithmetic against overflow, reject invalid tolerances. Use exact comparison for IDs/integers, documented norm/component checks for vectors and a near-zero case. Thresholds here are fixture-specific test values, not final physics quality thresholds; R2 approves its own model accuracy/work budget.

#### Visual foundation tool (required R0 revision)

Build a small, read-only **R0 Scientific Foundation Inspector**. Prefer reuse of the existing browser POC where it is straightforward; otherwise plain browser HTML/Canvas/JavaScript with existing local toolchain, no new GPU requirement or frontend framework. Visual correctness is a distinct layer of test evidence, not scientific validation. Deliver a single locally accessible UI (loopback only), showing input values and evidence class prominently.

Required panels:
- **Object explorer:** selectable S01 bodies, 2D XY projection (XZ optional), axes, legend, body IDs, physical position/velocity/mass/units, declared frame and exact epoch, zoom/pan or fixed clear scale. Separate true distance scale from exaggerated display marker size; no decorative textures required.
- **Frame view:** origin/relative coordinate display and identical physical offset shown under supported translated coordinates; show expected vs computed coordinates, identify display scaling. Scientific data immutable when zooming or changing view.
- **Reference trajectory player:** plot samples of circle/ellipse; play/pause, step/scrub and selected time. Optional simple piecewise linear display interpolation inside a valid segment only; never extrapolate or imply that interpolation is a physics solution. Exact sample/timestamp view and end-of-validity stop. Display large time fixture separately if necessary.
- **Environment view:** toggle explicit/automatic/hybrid fixtures, list participating and excluded source IDs + motives, draw synthetic vector arrows and numerical components. Show unknown/expired/invalid state visibly, not zero arrows or fabricated result.
- **System explorer:** hierarchical/relationship inspection of planet, atmosphere, ocean zones and land regions, with selected material/physical data and field values. A schematic colored region view/table is sufficient; do not simulate weather, water or life.
- **Validation/comparator panel:** load valid and deliberately invalid fixture cases, show typed error and per-check expected/actual, tolerance and PASS/FAIL; deliberate mismatch red/clear, never hide it under overall success. “Expected rejection” is a passing test, not a scientific result.

Data path: use real foundation-generated validation/comparison reports and the same versioned fixtures/codecs, not a disconnected hard-coded demo, fake success button or duplicate JavaScript physics implementation. UI may compute display projection only; if inspecting invalid fixtures, show actual validator results (a regenerated report is sufficient; clearly label recorded vs live). Provide source/config/catalog hash or version in UI, same as headless run. Do not label any data LIVE PHYSICS. Data-only playback, no actual gravitational integration.

Visual evidence:
- Automated headless tests of the catalog adapter, mapping, projection, exact timestamp handling, playback boundary and invalid/comparator status. If existing browser automation is available, smoke test the UI; otherwise use existing JS test runner or minimal deterministic test mechanism and record manual UI inspection separately.
- Launch browser for real manual verification on target hardware; capture screenshots of object/frame view, reference trajectory, context, composite systems, and invalid/mismatch diagnostics. Confirm no console/network errors, labels/units visible, resize appropriate, no external network dependency.
- If no interactive browser in Codex environment, document actual limitation, runnable commands and manual checklist; visual manual acceptance remains NOT RUN pending user verification, not a pass. No fake screenshots.

**Exit:** inspectable fixture/reference data, comparator detects deliberate fail; repeatable visual launch and headless visual adapter test, explicit manual result.

### R0.6 — Integrate launcher, suites, regression, and handoff

Extend existing PREP-R manifest/controller/suite registry rather than inventing another production orchestration system. Keep existing lifecycle and source identity, capability/unsupported status, artifact fingerprint, timeout, isolated ports, recovery, and evidence export guarantees. Add every new managed source root/extension/filename/build input (including schema, fixture, browser JS/HTML/CSS and lockfiles) to snapshot/fingerprint and applicable container staging. Verify mutation of a fixture or viewer source changes identity and stale artifacts cannot be falsely qualified. Preserve offline builds and existing regression suites.

Register contract suite — available only once real checks are wired; required in `all` for applicable profiles. Add R0 reference tests without replacing old reference suite. Register a headless visual-data/adapter suite (e.g. `visual-fixture`, required for supported local profile); keep manual interactive browser launch separate. Explicitly represent unsupported R1 live/production graphics, R5 scenario, R9 agent, and Kubernetes as unavailable. If adjusting existing `visual` manifest route, document scope as R0 fixture-only; do not advertise full R1 capability. Validate actual dispatch, nonzero failure codes, explicit allowed profile and evidence export. Never allow empty test success or silent delegated tests.

Provide simple existing-style commands, final spelling verified against real implementation. Target usage from Windows repo root:

```powershell
.\scripts\feasibility\science\science-doctor.bat --sync
.\scripts\feasibility\science\science-test.bat --suite contract
.\scripts\feasibility\science\science-test.bat --suite reference
.\scripts\feasibility\science\science-test.bat --suite visual-fixture
.\scripts\feasibility\science\science-visual.bat --source fixture --instance r0-visual
.\scripts\feasibility\science\science-status.bat --instance r0-visual
.\scripts\feasibility\science\science-stop.bat --instance r0-visual
.\scripts\feasibility\science\science-wsl.bat test --suite all
.\scripts\feasibility\science\science-docker.bat test --suite all
```

These are target commands, not claims that the new suites work today. Adapt to actual profile CLI while keeping one-command visual startup: start required fixture-serving component(s) in background, return and print URL and identity, optionally open default browser where supported. Use explicit instance ownership, loopback, managed isolated port, readiness, safe status/stop and bounded logs. No orphan processes, unmanaged persistent web server, user-instance termination or external binding. Pure static fixture host or managed local adapter acceptable; no new production host required. If container visual UI support is deferred, explicitly document which headless checks are executed directly in Docker versus delegated to WSL and why, and ensure canonical fixture/code/artifact parity. Do not claim full Docker runtime verification from native-only tests. Do not modify Kubernetes trust or deploy cluster.

## 5. Acceptance checklist (expected, not pre-passed)

| Gate | Required evidence |
|---|---|
| F01 | Quantity/dimension arithmetic, valid conversions, incompatible semantics/units rejected |
| F02 | Finite vector math, point vs displacement, frame mismatch, invalid ranges |
| F03 | Large epoch + tiny delta exact, normalization/overflow and all boundary codecs |
| F04 | Stable entity/state/representation IDs; composite relationships; duplicate/missing refs rejected |
| F05 | Coherent time/validity; stale or missing state explicit error |
| F06 | Explicit/auto/hybrid sources, exclusions/overrides, duplicate and double-count rejection |
| F07 | Version, regime, supported units/frames, fidelity, work/evidence metadata; models unavailable when unimplemented |
| F08 | Immutable request/result, balanced synthetic transfer, no mutation/commit |
| F09 | Ordered reference samples, valid-until, nonmonotonic rejected |
| F10 | Composite system/material/phase descriptors with evidence labels, not live ecology |
| F11 | Independent references, exact/scale-aware comparator, mismatch/invalid tolerances detected |
| F12 | Required manifest suites execute actual checks, prior PREP/legacy regressions retained, valid source identity, safe lifecycle and WSL/Docker profile evidence |
| V01 | Body positions/axes/scales, selected raw SI values, fixture identification and frame/time |
| V02 | Frame translation evidence and unchanged underlying physical state |
| V03 | Reference motion plays/scrubs inside interval; stops at limit, exact labels |
| V04 | Context sources and exclusions, vector directions, invalid/unknown visible |
| V05 | Composite planet system inspection and correct values/relationships |
| V06 | Deliberate mismatch visibly fails; invalid input shows real reason; no fake live data |
| V07 | Visual adapter automated verification; actual browser inspection/screenshots or clearly pending user check; launch/status/stop isolated |

For every gate report test ID, expected/observed values, status PASS/FAIL/BLOCKED/NOT RUN (NOT APPLICABLE only with reason), source/fixture/version, command, actual exit code, evidence location. Negative cases pass only if the actual rejection/failure matches expected. Add deterministic boundary/property cases and test repeatability. Record baseline/final check counts, elapsed times, representative payload sizes and validation timing with machine context; no production latency or GPU target claims.

## 6. Deliverables and review stop

- Implemented bounded source and tests; versioned data contract/catalog, independent reference generation and comparator.
- Decision records DEC-01 through DEC-05, explicit assumptions, supported ranges and deferred decisions; document all changes to R0 scope and repository layout, including early fixture viewer.
- User README with working one-command setup/start/test/visual/stop shortcuts, screenshots/manual checklist, how to add a new fixture, expected outputs, source identity and troubleshooting.
- Update relevant architecture text/plan only to reflect actual decisions and the R0 fixture viewer; preserve history and other stage gates. Suggested handoff: `docs/genesis/development-plan/handoffs/R0_Progress_and_Review_YYYY-MM-DD.md` using actual date. Include repository commit/branch/diff identity (dirty source fingerprint if uncommitted), test logs, build/runtime versions, timings, test matrix, discrepancies, unresolved risks, and exact user reproduction steps.
- State what was done for each R0.1–R0.6 gate and what was not. Propose R1 next steps: replace/extend fixture inspector with Rust/WebGPU-ready visualization test bench, deeper UI and animation, common viewer adapter; R2 begins real elementary gravity after model approval. No automatic transition.

Finish with a concise Codex summary: implementation paths, passed/failed/blocked test counts by profile, visual launch URL/command and manual results, outstanding issues, and readiness recommendation. Stop for user/Ari review. Do not claim that R0 passed if mandatory tests or manual acceptance remain outstanding. Do not commit, push, merge, provision cloud infrastructure or begin R1/R2 without explicit authorization.
