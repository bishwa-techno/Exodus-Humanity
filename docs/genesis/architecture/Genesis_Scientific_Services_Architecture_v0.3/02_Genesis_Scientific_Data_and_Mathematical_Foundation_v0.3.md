# Genesis — Scientific Data Representation and Mathematical Foundation
**Version:** 0.3 | **Date:** 31 December 2026 | **Status:** R0 architecture review draft  
**Companion:** [Umbrella architecture](01_Genesis_Umbrella_Scientific_Service_Architecture_v0.3.md)

## 1. Purpose and design limits

R0 is a minimum interoperable scientific foundation, not a universal physics engine. It must represent discrete celestial bodies and composite/distributed scientific systems without imposing high-resolution data on every operation. Strong internal scientific types and descriptive boundary contracts are the preferred hybrid approach; actual implementation details require explicit R0 approval. Domain models remain typed, do not become arbitrary global dictionaries, and have separate versioned schemas.

## 2. Mathematical primitives and proposed conventions

| Concept | Proposal | Validation |
|---|---|---|
| Scalar | f64 finite scientific computations; higher precision only when justified | Reject NaN, Inf, overflow; detect domain invalidity; no silent clamping |
| SI quantities | Canonical SI internally, explicit input units and conversions | Dimensions and semantic type, finite/range constraints |
| Dimensions | Integer exponent vector (L,M,T,Θ,I,N,J) for the seven SI base dimensions | Add/sub same dimension and compatible semantics; mul/div add/sub exponents; checked exponent bounds |
| Quantity semantics | Distinguish energy vs torque, absolute temperature vs temperature difference, radians vs generic ratio | Boundary validation and typed internal representation |
| Vector/point | Generic 3D vector and typed Position, Displacement, Velocity, Acceleration, Force | Right-handed convention proposed, same frame/time, dimension and operation checks |
| Data arrays | Compact numeric arrays for solver working sets; array shape/stride/units/frame validated at boundary | No unbounded allocation or mixed-unit arrays |
| Time | Proposed signed integer seconds plus normalized fractional integer nanos relative to identified epoch and time scale | Compare/add/sub checked; exact integer strings at JSON boundary; reject overflow, ambiguous epoch |
| Tolerance | Absolute + relative tolerance, units compatible; scale-aware domain metrics | Validate nonnegative finite tolerances, expected value, error; vector norm/component/provenance as appropriate |

Dimension example: (L,M,T,Θ,I,N,J) = (1,1,-2,0,0,0,0) for force. Energy and torque share dimensional exponents but are not interchangeable semantic quantities. Temperature conversions need explicit offset semantics (absolute Celsius vs temperature difference). Use typed wrappers or evaluated scientific unit crates; avoid a generic runtime unit/string check in each numerical loop. Evaluate existing Rust vector/unit/serialization libraries with license, precision, build size and cross-language compatibility before choosing; minimal dependency-free primitives are acceptable if easier to verify. Not a mandate to implement symbolic algebra, arbitrary exponent algebra, PDE solvers, matrices or quaternions in R0.

### 2.1 Illustrative boundary quantities

```json
{"quantity":"mass","value":5.9722e24,"unit":"kg"}
```

Schema may optimize typed nested fields such as massKg if explicit units/semantics are documented; boundary format choice is still open. Avoid two representations of the same authoritative field. Strictly reject unknown units, implicit default frames, missing required fields, invalid type coercions and nonfinite numbers. Canonical SI is a proposal; agree it before code. Decimal strings for exact integral IDs/timestamps avoid JS number precision loss; predefine canonical serialization and rounding.

### 2.2 Precision and scientific coordinates

At ~1 AU (~1.5e11 m), adjacent f64 values are ~3.05e-5 m apart; f32 spacing ~16 km. At ~1 light-year f64 spacing ~2 m. This demonstrates why an arbitrary global position cannot support arbitrary local precision. f64 representation is not scientific accuracy. Use declared origins and reference frames with relative local calculation where needed. R0 initial simplest inertial 3D frame with origin and orientation convention; R0.2 approve frame IDs, transforms, units, validity and epoch alignment; do not imply planet-fixed rotating-frame acceleration terms are supported before physics validation. For client rendering, compute camera-relative coordinates and use independent display scales; no physical state mutations. The renderer must not interpret a displayed scale as a physical distance.

### 2.3 Scientific time

Canonical chronology is a *simulation coordinate time*, not an absolute physical universal time in relativity. Propose integer whole seconds + integer fractional nanoseconds [0,999,999,999] with explicit epoch/time scale; normalized negative times and checked overflow. A billion years is about 3.15e16 seconds; f64 spacing at that magnitude is 4 s. Numerical solvers can use relative f64 elapsed seconds within local intervals, not an absolute f64 age for millisecond events. R0.3 must settle calendar/year convention (e.g. defined Julian year only if agreed), negative offsets, rounding and exact integer serialization. Wall-clock job execution and visual playback are separate clocks. No full relativistic frame/time transform in R0.

## 3. Entity, system and representation model

A scientific entity is an identifiable physical object, system, region, material reservoir or population with one or more scientific representations. A logical registry may be in memory. IDs are stable within the declared universe namespace; the same entity may evolve through many immutable states. Parent/containment, spatial overlap, component-of, inhabits, orbits, connectivity, exchanges and dependencies are distinct typed relationships; not a forced tree. System boundary specifies included inventory and exchange surfaces, and may overlap unrelated analytical regions without double counting.

```mermaid
flowchart LR
  E["Entity ID / kind"] --> R["Typed relationships"]
  E --> P["Domain component definitions"]
  E --> M["Representation descriptors"]
  P --> S["Immutable domain state refs"]
  M --> S
  S --> W["Scientific snapshot / world view"]
  W --> V["Resolved domain-specific numerical view"]
```

| Representation | Example | R0 |
|---|---|---|
| Lumped/discrete | Point body, bulk ocean water inventory | Typed fixture |
| Composite/layered | Planet interior, ocean thermal layers | Descriptor + small fixture |
| Spatial field/grid/mesh | Thermal, pressure, velocity, concentration field | Domain/bounds/units/time/shape metadata only; uniform example |
| Population/distribution | Microbial population or asteroid debris | Descriptor only; no biological or statistical solver |
| Network | Ecological food web, rivers, material exchange | Typed relationships, no network evolution |

Representation ID/type, model ID/version, subject, state/dataset ref, spatial/temporal coverage, resolution, validity, approximation/error, dependency read set and provenance are explicit. Model metadata is separate from physical data. Avoid serializing a whole grid when only a mean mass is requested; future dataset refs must be immutable and scoped, not arbitrary untrusted filesystem paths. A derived aggregate must declare whether authoritative for a property or derived from a detailed representation; multiple views are not independent truth.

### 3.1 Illustrative entity and system contracts

```json
{
  "entityId": "planet-001",
  "entityType": "planet",
  "components": [
    {"type":"physical.mass","stateRef":"planet-mass-v1"},
    {"type":"kinematic.state","stateRef":"planet-motion-v10"},
    {"type":"geometry.sphere","stateRef":"planet-shape-v1"}
  ],
  "representations":[
    {"id":"planet-orbit","kind":"lumped","modelId":"point-body","modelVersion":"1","stateRef":"planet-motion-v10"},
    {"id":"planet-interior","kind":"layered","modelId":"interior-descriptor","modelVersion":"0","status":"descriptor-only"}
  ]
}
```

```json
{
  "entityId":"ocean-001",
  "entityType":"material-reservoir",
  "relationships":[{"type":"componentOf","targetEntityId":"planet-001"}],
  "components":[{"type":"material.inventory","stateRef":"ocean-inventory-v1"}],
  "representations":[
    {"id":"ocean-bulk","kind":"lumped","modelId":"reservoir-descriptor","stateRef":"ocean-inventory-v1"},
    {"id":"ocean-regional","kind":"spatial-field","modelId":"regional-descriptor","status":"descriptor-only"}
  ]
}
```

These are illustrative semantic envelopes, not available operations. Geometry radius defined once (no duplicated physical radius). Material composition needs basis (mass fraction, mole fraction or absolute inventory), species IDs, units, phase, temperature/pressure conditions, uncertainty and version. Fractions must be bounded and sum to unity within an approved tolerance or explicitly include unknown remainder. Distinguish elemental vs species inventory and avoid overlapping totals. Do not require water or oxygen in generic fluid/chemical contracts.

## 4. World states, chronology and snapshots

Separate WorldDefinition (objects, systems, relationships, model descriptors), WorldState (accepted physical conditions at a scientific time), and WorldEvolution (model/event transitions). One authoritative world's scientific timeline initially. Entity histories may be sparse; an individual prediction is temporary and cannot create a saved branch. Application owns saved branches later, with basic universe/timeline/entity/snapshot/revision/event identities now. No timeline store, copy-on-write system, game save or merging in R0.

A snapshot is an immutable, coherent view identified by world/timeline/time/revision, not a synchronous recalculation or materialization of every object's values. Snapshot points to versioned state records for required components. Some records apply exactly at the timestamp; others carry approved evaluated validity. If required data cannot be evaluated to the requested time, return missing/expired context, not last value pretending current. Actual physical interpolation/evaluation is a model capability with bounds; R0 implements lookup/exact or synthetic valid uniform fields only.

```json
{
  "worldId":"world-001",
  "timelineId":"timeline-001",
  "snapshotId":"snap-0042",
  "revision":"42",
  "time":{"epochId":"epoch-0","wholeSeconds":"31557600","nanoseconds":0},
  "stateRefs":[
    {"entityId":"star-001","component":"kinematic","stateId":"star-k-1"},
    {"entityId":"planet-001","component":"kinematic","stateId":"planet-k-42"},
    {"entityId":"ocean-001","component":"inventory","stateId":"ocean-i-5"}
  ]
}
```

Every reference resolves to immutable data with time validity, version, frame where relevant, model/source provenance. Revisions are versions, not proof of timestamp coherence. Distinguish authoritative accepted, derived/cache, predicted/proposed, and fixture/synthetic. Scientific calculation service never commits its result. The state publication boundary (R5) validates base revision, dependencies, event time/order, coupled transfer invariants; accepts related updates atomically or rejects without partial state. Necessary future lineage reference can identify parent snapshot/event; no need to implement branching in R0.

## 5. Environmental context and field contracts

Each request can carry explicit subject objects and environment objects/field descriptors, use automatic registry discovery, or hybrid overrides. Explicit standalone requests must not depend on Genesis database. Context binds a validated immutable read set, roles, time, frame, representation, coverage, assumptions and exclusions. Roles active/resolved, prescribed background, aggregated or excluded are operation-specific, not permanent object properties. Missing field is unknown, not zero. Source attribution prevents duplicate treatment (planet bulk mass + atmosphere component; resolved gravity + same source's background field). Uniform field descriptor can carry scalar/vector value in a domain/frame/interval. Distributed models later add grid, function or dataset descriptor with units, shape, schema, sampling/interpolation and validity. A sampled acceleration at one time/location cannot stand for a future trajectory unless a model declares applicability.

## 6. Dependencies, fidelity and computational budgets

A representation/capability declares dependency selectors and resolved immutable read set. A derived result becomes stale when an input state/model version/time/coverage changes; unaffected views remain usable. No uncontrolled recursive invalidation; loops are scientific coupling cases. A hierarchy of scientific systems and roles reduces work via compact numerical views. Promotion/demotion must preserve declared relevant mass, species, energy/momentum and uncertainty; detail loss is explicit. No promise of reconstructing original microscale state. Model selection based on regime, event risk, cumulative approximation error, latency and work budget; no arbitrary global radius or silent fidelity degradation.

Budget descriptors: horizon, model work/evaluation count, active-body/field/cell/array limits, payload size, memory/time bounds, error requirements. R0 validates positive/bounded structured values and provenance; actual resource enforcement evolves R2/R5. Separate accuracy from resource cap: if unavailable, return typed partial/unsupported with valid interval and reason.

## 7. Model and scientific evidence abstractions

Recognize analytical, evolution, field, equilibrium, interaction/transfer, event, statistical, tabulated and coupled capabilities. Do not build a base class forcing all into one integrator. Each descriptor includes stable operation/model/version/schema, input/output quantities and components, valid physical regimes, assumptions, dependency/field selection, proposed error measures and compute bounds, provenance and evidence status (observed/validated in stated regime, theoretical, extrapolated, hypothetical, unknown). Numerical error and uncertainty in scientific model/inputs are separate. A claim of "validated" must reference actual scientific tests. Known chemistry does not validate a hypothetical life pathway. Unknown is a distinct state.

## 8. Validation and independent fixtures

| Fixture | Purpose |
|---|---|
| Minimal star/three planets/moon/asteroid | Unique IDs, mass/position/velocity, geometry and context resolution |
| Planet/ocean/atmosphere/region/ecosystem descriptor | Composite graph, shared material inventory/phase, representation references without executing ecology |
| Analytic circular/elliptical references | Timestamped trajectories from independently derived equations; no production orbital solver |
| Uniform scalar/vector field | Frame, units, validity, source attribution |
| Synthetic paired water transfer | Validate typed balance and atomic proposal semantics; no actual hydrology/scenario runtime |
| Deliberately wrong and invalid fixture | Comparator mismatch; malformed/duplicate IDs, missing refs, units, time/frames, expired context, nonfinite, out-of-bounds limits |

Comparison baseline: |actual−reference| ≤ absoluteTolerance + relativeTolerance·|reference|; units and scale explicit; near-zero cases, vector metrics, event time and invariants when applicable. Do not invent universal scientific thresholds. Exact identity/schema round trips distinct from numerical tolerances. Reference fixtures include independent derivation, assumptions, inputs, model/source version; synthetic fixtures only exercise contracts, not scientific correctness.

## 9. R0 deliverables and decision gate

R0.1 agree arithmetic/quantity semantics, type strategy, scientific entity/system/context/representation boundaries. R0.2 settle reference frames and transformation semantics. R0.3 settle epoch/time and exact serialization. R0.4 seal minimal typed contracts and interoperable codecs (Rust, .NET host, Python, R1 bench adapter). R0.5 build fixture catalog, independent comparator; R0.6 register contract/reference suites and final regression. Lightweight in-memory registry and exact fixture lookup are acceptable; no database, dependency executor, dynamic multi-rate runtime, full fields, biological model, production scientific API, branching or agent. Do not adopt all illustrative schema field names without review. See [stage plan](06_Genesis_Science_Stagewise_Development_Plan_v0.2.md).
