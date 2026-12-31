# Genesis — Scientific Calculation Service Architecture
**Version:** 0.3 | **Date:** 31 December 2026 | **Status:** proposed technical architecture  
**Depends on:** [Umbrella](01_Genesis_Umbrella_Scientific_Service_Architecture_v0.3.md), [Scientific foundation](02_Genesis_Scientific_Data_and_Mathematical_Foundation_v0.3.md)

## 1. Mission and boundary

The Calculation Service serves typed, bounded, low-latency scientific operations. It answers the immediate physical question, e.g. compute acceleration, determine the next trajectory segment, calculate incident radiation, evaluate pressure or chemical equilibrium within a small supported model. It does not require an LLM, a scenario plan, game-world persistence or full world evolution. It never implicitly modifies an authoritative timeline. It may accept an independent caller-supplied context without a Genesis registry. The same validated kernels can be used by the Simulation Service.

Not every calculation must finish within a graphics frame. The design provides bounded prediction segments buffered by the renderer, quick admission, separate capacity, predictable errors and a valid-until handoff. Latency targets, entity limits, solver method and accuracy are not yet approved. No scientific guarantee for out-of-regime input or arbitrary horizons.

## 2. Component and sequence view

```mermaid
flowchart LR
  I["Typed request"] --> VAL["Contract and admission validator"]
  VAL --> RES["Context resolver"]
  RES --> WP["Immutable domain work package"]
  WP --> D["Capability dispatcher · pinned operation/model"]
  D --> K["Co-located kernel"]
  K --> E["Event & validity assessment"]
  E --> V["Result validation / diagnostics"]
  V --> O["Typed response or partial / unsupported"]
  O --> B["Client buffer / animation"]
```

| ID | Component | Responsibility | Stage |
|---|---|---|---|
| C01 | API and request validator | Validate version, operation, inputs, finite/unit/frame/time/ID semantics, payload caps | R0 contract; R1 host adapter |
| C02 | Context preparation | Explicit/auto/hybrid inputs; resolve consistent snapshots, dependency versions and environment representation; no LLM | R0 fixture resolver; R2/R3 real |
| C03 | Dispatcher | Stable capability ID → registered typed domain operation/model/version | R0 descriptor fixture; R2 real |
| C04 | Bounded execution | Work caps, deadline/cancel, preallocated/compact views as justified, no RPC per integration step | R2/R3 |
| C05 | Numerical computation | Domain math and model regime, independent reference evidence | R2+ |
| C06 | Event assessment | Candidate, localization/valid-until; stop at event/regime boundary | R2 validity; R4 detailed event |
| C07 | Result validation | Finite outputs, model-specific errors, ordered time samples, required provenance, coverage, status | R0 contracts; R2+ |
| C08 | Metrics / isolation | Queue vs execution vs transport time, CPU/RSS, work/payload, cancellation; reserve capacity separate from simulation | R2; R5 mixed workload |
| C09 | Test/visual adapter | Fixture/live/reference provenance, no authority over physics; render interpolation within valid interval | R1/R2 |

## 3. Request and response semantics

Illustrative JSON, not a finalized API or claim of current capability:

```json
{
  "contractVersion": "0.1-proposed",
  "requestId": "calc-100",
  "operationId":"physics.predict-trajectory",
  "modelPreference":"newtonian-point-body",
  "context":{
    "mode":"hybrid",
    "worldId":"world-001",
    "timelineId":"timeline-001",
    "snapshotId":"snap-0042",
    "subjectIds":["asteroid-001"],
    "environmentEntityIds":["star-001","planet-001"],
    "externalFieldRefs":[],
    "allowAdditionalSources":true
  },
  "interval":{"duration":{"value":3600,"unit":"s"}},
  "requirements":{"eventCandidates":true,"accuracyPolicyId":"review-required"},
  "budget":{"maxModelEvaluations":10000}
}
```

The explicit list is retained even when a resolver supplies further context; exact fields, time representation and caps require R0 approval. An explicit standalone mode can carry immutable state objects/fields inline instead of world IDs. The resolver selects additional scientific influences only according to a declared policy, not an opaque heuristic. Resolved state read set and source roles must be included in provenance (or immutable reference); reject conflicts, duplicate influences and expired fields. A world lookup cannot silently move the query to a newer snapshot.

| Response component | Required meaning |
|---|---|
| Identity | Request, contract/model/version, source snapshot and read-set provenance |
| Scientific result | Quantity, vector, state transition proposal or bounded trajectory; typed units, frame/time |
| Validity | Computed interval, valid-until and reason for bound or event stop |
| Events | Candidate times/bounds, affected IDs, type, method, error; not an accepted event |
| Diagnostics | Numerical error estimate where supported; limitations, approximations/exclusions, actual resource use, warnings |
| Status | Success in supported regime, partial, unsupported, invalid input, missing/expired context, budget exceeded, canceled or internal failure; no fake numeric response |

For partial trajectories, samples must be finite and monotonically ordered; valid-until cannot imply unsupported interpolation beyond last valid interval. If an event occurs inside a requested interval, stop at it or explicitly return a bounded pre-event result. Work budgets never justify silent removal of essential physical effects.

## 4. Domain operation classes

| Operation kind | Sample capability | Computation |
|---|---|---|
| Direct | Compute acceleration, radiation flux, hydrostatic estimate | Analytical / algebraic |
| Bounded propagation | Predict next orbital segment | Numerical ODE or valid analytic propagator |
| Field | Query gravitational or thermal field at position/time | Evaluate approved source/model, sample declared field |
| Equilibrium | Chemical speciation or phase balance | Bounded solve if supported; otherwise submit job |
| Event candidate | Swept encounter, threshold crossing | Event detection, root localization with declared accuracy |
| Lookup | Star age/property interpolation | Versioned dataset within range |
| Assessment | Selected simple compatibility or inventory checks | Typed deterministic evaluation, not LLM |

Detailed astrobiology, large reaction networks, large PDE meshes, coupled long-term evolution and ensembles generally use the Simulation Service lane, not interactive direct execution. The registry advertises which capability/operation is actually available.

## 5. First vertical slice: Newtonian orbital calculation

Use only after scientific approval (R2). For positions in the same inertial frame and time, point masses under Newtonian gravity:

```text
a_i = G Σ_(j≠i) m_j (r_j − r_i) / ||r_j − r_i||³
dr_i/dt = v_i; dv_i/dt = a_i
```

This is instantaneous acceleration and the governing evolution equation—not a trajectory solution. Handle overlapping/singular sources only via an approved regime/event model; do not silently soften gravity. R2 begins with bounded central/two-body vacuum examples, supported initial conditions, independent analytic references. R3 introduces small multi-body coupled sources. R4 localizes significant encounters (including crossings between samples), then validated impact outcomes. Distinguish active mutual dynamics from prescribed background ephemerides and negligible-backreaction test particles. Note those approximations in results and applicable invariants. Do not count internal planetary components twice.

Evaluate numerical integration options (e.g. suitable symplectic or adaptive methods) with a model-specific review of long-term error, conservation, convergence, close encounters, cost and supported regimes. No preselection of solver, timestep or universal tolerance. For a direct request beyond valid fidelity/horizon, return shorter valid segment, explicit partial/unsupported or propose a longer job without implicitly starting it.

## 6. Environmental context and force completeness

Physics context may include gravitational source states, atmosphere/fluid field, magnetic/radiation forcing or other validated effects when in model scope. Gravity alone is not a physically complete model in all environments. Drag/buoyancy may matter when fluid model applies; rotation/frame transformations carry appropriate inertial terms, not an ad hoc extra vector. Do not apply buoyancy in vacuum or add the same source via field and body. Each operation declares its applicable force set and omitted effects. Arrival near a new regime invalidates the trajectory or requires a new context. A user-requested simplified experiment is valid only within stated assumptions.

## 7. Execution, isolation and failure handling

- Validate before expensive allocation; use payload caps and bounded model work.
- Separate admission/context/queue/compute metrics; make no unqualified low-latency claims. Use co-located typed Rust kernels, compact arrays/views and reuse of approved immutable context where useful. Avoid database/network or LLM per inner step.
- Deadline and cancellation return explicit status; only completed, validated portions may be returned as partial results, with validity and coverage. Never publish unaccepted world state.
- Cache only by complete dependency set, model versions, time/frame/coverage and accuracy policy; invalidate on change/expiry. Performance claims need measured realistic workloads.
- Test direct execution and API/worker boundary independently. WSL default, Docker parity with same source/artifacts; K optional, no implicit runtime fallback.
- Maintain PREP source policy, runner, read-only doctor, owned lifecycle and evidence. No new scientific component launcher per module.

## 8. Verification gates and planned implementation

| Stage | Slice | Verification |
|---|---|---|
| R0 | Typed math/data/context and result envelope; registry stub, fixture catalog | Cross-language codec, malformed data, unsupported model, finite/units/frames/time, comparator mismatch |
| R1 | Test bench uses recorded/reference results, bounded test adapter | Timeline playback and valid-until behavior, source labelling, no false scientific result |
| R2 | Elementary gravity and orbital propagation | Analytic circle/ellipse, convergence, supported invariants, errors, work limit, real service/visual parity |
| R3 | Multi-source and small N-body | Independent reference, active/background distinction, translation/frame and perturbation tests, performance scope |
| R4 | Collision/encounter and interventions | Between-samples crossing, graze/near miss, exact boundary semantics, intervention impulse/accounting |
| R5 | Coexistence with scenario execution | Interactive response during bounded job, separate cancellation/ownership and no scenario writes |
| R6–R8 | Expand bounded environmental direct operations | Model-specific independent reference; only available supported operations registered |
| R9 | External MCP wrapper over direct API | Same validation and budgets; LLM not in execution path |

R0 initially develops the contract/test library, not a production API or gravity algorithm. See [stage plan](06_Genesis_Science_Stagewise_Development_Plan_v0.2.md).
