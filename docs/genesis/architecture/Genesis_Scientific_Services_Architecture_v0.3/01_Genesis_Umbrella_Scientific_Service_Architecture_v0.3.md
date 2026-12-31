# Genesis — Umbrella Scientific Service Architecture
**Version:** 0.3 | **Date:** 31 December 2026 | **Status:** architecture review draft  
**Project:** Exodus: Humanity / Exoplanet: Genesis — Mode A  
**Audience:** product owner, architect, Codex and future scientific reviewers

## 1. Purpose and scope

The umbrella service exposes a reusable scientific platform to Genesis, future Exodus, other applications and eventually agent/MCP consumers. It receives a scientific problem, resolves a suitable context, and invokes independently validated scientific capabilities. The platform is server authoritative. The client owns presentation, input and clearly marked previews; it must not silently amend authoritative scientific state.

Genesis starts with one stellar system and one detailed target planet. The product baseline (1 December 2026) remains the controlling product scope: four core interventions (deflect an asteroid, alter a planet/moon trajectory, remove a body, introduce a comet), observe consequences, compare discoveries; outcomes are calculated, not guaranteed. Preserve the original Exodus flagship vision independently. Mode A is not a research-grade universe, fluid, ecology, genetics or civilization simulator. Broader biochemistry and higher-fidelity astrobiological **assessment** are a design direction, not approval for a full biology engine. Six saved timelines including the original, one active, frozen inactive, no merge, remain later game-layer rules; scientific work initially uses one authoritative timeline.

### 1.1 Design status

| Decision | Status / scope |
|---|---|
| Scientific calculation vs longer scientific simulation are separate logical paths | Agreed |
| Internal Scientific Agent (LLM) belongs to Simulation Service; no inference in direct calculation or routine accepted-plan execution | Agreed |
| Domain capabilities share reusable mathematical and data libraries; not all domains require network services | Agreed |
| Explicit, automatic and hybrid environmental context, including caller-supplied objects and resolved immutable state | Agreed |
| Hybrid world model: stable entity IDs, typed domain state, system/relationship graph, computational views | Agreed |
| Complex entities/systems may have lumped, layered, regional, field or statistical representations | Agreed |
| Single scientific chronology initially; local predictions are not saved timelines | Agreed |
| Adaptive fidelity, bounded workload, sparse/multi-rate evaluation and event-aware changes | Agreed direction; exact algorithms/open thresholds |
| Astrobiology considers non-Earth-like hypotheses, sustained chemical/energy conditions, evidence/uncertainty, low-frequency deeper analysis | Agreed direction; detailed models not validated |
| SI canonical units, f64, right-handed 3D frames, split integer clock, versioned JSON, exact schema/library selection | Proposals for approval in R0.1–R0.4; not final |
| Rust kernel, Python independent reference, ASP.NET Core API/worker, React/WebGPU + Rust/wgpu/WASM | Candidate stack based on POCs, not a final production commitment |
| WSL default, Docker parity, Kubernetes optional | Accepted feasibility direction; K runtime is blocked |
| Storage, broker, API protocol, authorization, distributed scheduling, production performance/cost, model equations/ranges/tolerances | Open decisions, stage gated |

## 2. System context

```mermaid
flowchart TB
  G["Genesis / future Exodus"] --> F["Umbrella Science API / facade"]
  APP["Independent scientific application"] --> F
  X["External agents (future)"] --> MCP["Validated MCP adapter · R9"]
  MCP --> F
  F --> C["Scientific Calculation Service · fast bounded path"]
  F --> S["Scientific Simulation Service · scenario path"]
  S --> AG["Internal Scientific Agent · plan/review when needed"]
  AG --> PM["Execution plan manager"]
  S --> PM
  PM --> RT["Simulation runtime · time, coupling, events"]
  C --> CT["Scientific Context Resolver"]
  RT --> CT
  CT --> ST["World context: entity, state, models, fields, events"]
  CT --> REG["Capability registry / model selection"]
  REG --> D["Domain capabilities · physics, stellar, environmental, biology"]
  D --> K["Shared mathematical and data foundation"]
  D --> C
  D --> RT
  RT --> PUB["Validate accepted state transition"]
  PUB --> ST
  C --> OUT["Results / valid trajectories / diagnostics"]
  RT --> OUT
  OUT --> G
```

The facade provides a single external vocabulary and dispatches to the two paths. It is not an LLM router for every request. An external agent can use future MCP tools but cannot bypass validation, budgets, authorization or state publication. The internal agent is a distinct planning capability. An accepted structured plan runs without a language model.

## 3. Component architecture and ownership

| ID | Component | Responsibility / ownership | First implementation |
|---|---|---|---|
| U01 | Science facade | Routing, request identity, version negotiation, authorization placeholder, scope and size validation | R0 contracts; R1 minimal test host |
| U02 | Calculation Service | Bounded read-only scientific operations, independently reserved interactive work, typed results | R2 first real science |
| U03 | Simulation Service | Scenario lifecycle, canonical scientific time, plan execution and publication | R5 thin runtime |
| U04 | Capability registry | Discoverable operation/model IDs, supported input/output, validity, fidelity, accuracy & costs | R0 fixture registry |
| U05 | Scientific Context Resolver | Explicit/automatic/hybrid sources; resolve coherent context and dependency read set | R0 deterministic fixture resolution; R3+ domain strategies |
| U06 | State evaluation | Obtain states/fields at requested time from valid snapshots/evaluators; never silently extrapolate | R0 lookup fixture, R2+ real propagation |
| U07 | Scientific representation/fidelity policy | Choose applicable representation within declared accuracy and budget; record exclusions and promotion/demotion | R0 metadata; R3/R4 bounded policies |
| U08 | Budget/admission policy | Validate work caps, classify interactive vs job; later enforce resource/time limits | R0 metadata, R2/R5 enforcement |
| U09 | World state registry | Stable identity, typed domain components, relationships, versioned snapshots; domain semantics owned by domains | R0 memory-only fixture |
| U10 | Scientific dependency graph | Explicit dependencies, validity and stale-state detection; future coupling plans | R0 descriptors; R5 scheduling |
| U11 | Event & transfer model | Time-stamped event candidates, interventions, proposed changes, conservation accounting | R0 contracts; R4 event resolution; R5 atomic publication |
| U12 | Simulation planning / agent | Structured plans first, agent only when interpretation or revision needed; tool allowlist | R5 scripted stub; R9 real agent/MCP POC |
| U13 | Reference and diagnostics | Independent fixtures, comparator, provenance and telemetry | R0; R1 bench; each scientific stage |
| U14 | Deployment/lifecycle | Continuing common launcher, manifest, profiles, evidence, ownership | PREP/PREP-R; extended every stage |

## 4. Shared context versus execution lane

### 4.1 Context resolution

The public contract preserves environmental objects. A caller can provide objects/states and fields explicitly (independent scientific tool), request discovery from an identified immutable world view, or combine these modes with explicit inclusion/exclusion constraints. Every resolved context lists subject, active, prescribed background, aggregate and excluded influences with source lineage, time/frame, models and assumptions. Caller exclusions are clearly labelled as controlled experiments. A missing state is not zero.

Context resolver stages: validate request → select matching snapshot/epoch → resolve immutable entities and states → evaluate relevant environmental influences → select compatible models and representation → validate coverage and error/work budget → materialize compact domain-specific work package. For orbital work, relevance depends on mass/distance, aggregate omitted influence and encounter risk, not a fixed radius alone. Each domain supplies its own policy. Context discovery must not occur at every numerical substep.

### 4.2 State ownership

The scientific world is one logical authoritative chronology, not a gigantic synchronized object or a mandatory database. Domain owners define typed components and propose changes. The Simulation Service runtime validates and publishes accepted revisions. A calculation result, speculative preview, LLM text, cached estimate or unaccepted job result cannot write the world. The registry can hold sparse state/evaluator references, provided required inputs can be evaluated consistently at the target time and validity. Cross-domain transfers (mass, species, energy, momentum) are coordinated at accepted time boundaries; internal transfers must not be counted twice. Full event sourcing/persistence and branching are future decisions.

### 4.3 Scientific representation and scalability

A planet may be a point mass for orbital work, a sphere for encounter detection, a layered system for thermal evolution and a regional domain for climate/fluids. Identity does not imply one universal computational representation. Aggregate debris must preserve relevant budgets and distributions; demotion may irreversibly discard detail, so promotion is a new approximate reconstruction unless original data retained. The resolver and runtime use domain-specific fidelity/validity policy, not unqualified LLM judgment. Separate active and background dynamics, sparse checkpoints/on-demand evaluation, event detection, bounded substeps and reduced-order models. No mandatory global time-step update of all entities.

For 53 resolved gravitating bodies, direct pair evaluations per force computation are 53×52/2 = 1,378 versus 6 for four; planetary zones are not additional gravitational masses unless explicitly represented without double-counting. Work scales with interactions, steps, cells, species and coupling iterations. The product's earlier caps (~64 bodies, ~1,000 cells, etc.) are hypotheses, not approved scientific limits or measured capacity. No promise of arbitrary billion-year trajectory accuracy.

## 5. External and internal contracts

These are semantic envelopes, not committed HTTP routes or JSON schema.

| Contract | Required semantics |
|---|---|
| CapabilityDescriptor | Capability/operation/model/version, schemas, quantity semantics, input coverage, supported regime, accuracy/error budget, fidelity, work bounds, provenance, available profiles |
| WorldReference | Universe ID, scientific timeline ID, immutable snapshot or explicit context, accepted revision where applicable, time/frame and source identity |
| ScientificContext | Subject IDs or supplied entities, environmental objects/fields, roles, dependency revisions, context policy and explicit overrides |
| CalculationRequest | Operation, context, requested time/interval, inputs, model preference, error/work budget |
| CalculationResult | Typed value/state/trajectory, model and input provenance, computed/valid interval, events, status, limitations, diagnostics |
| ScenarioSpecification | Objective, initial context, horizon, constraints, interventions, requested outcomes, model preferences and budget |
| ExecutionPlan | Versioned graph of work packages, model versions, read/write sets, temporal boundaries, coupling and event rules, review triggers |
| StateTransition | Base revision, affected states, time, exchanges, event IDs, conservation and error evidence, provenance |
| Assessment | Model-specific metrics, unknowns, uncertainty, evidence classification; game score is separate |

Success is scoped to the declared model. Partial results explicitly state coverage and valid-until; unsupported/regime/budget/missing-context errors cannot be represented as successful default values. Contract versions must be explicit; unknown model versions or units fail closed.

## 6. Dependency and coupling examples

```mermaid
flowchart LR
  O["Orbital mechanics"] --> R["Stellar irradiation"]
  S["Stellar evolution"] --> R
  R --> C["Climate"]
  R --> A["Atmosphere / escape"]
  G["Interior and geology"] --> A
  G --> M["Magnetosphere"]
  M -. "Model-dependent coupling" .-> A
  A <--> C
  C <--> H["Fluid / material cycles"]
  H <--> Q["Geochemistry"]
  Q <--> A
  C --> B["Astrobiological assessment"]
  H --> B
  Q --> B
  G --> B
  B -. "Later hypothetical biosphere" .-> E["Population/ecology (deferred)"]
```

Arrows represent data/model dependencies, not mandatory RPC calls. Reciprocal arrows mean bounded iterative coupling or explicit time-lag approximation, scientifically justified—not a recursive call cycle. No forced monotonic relationship for magnetic shielding, giant planets, climate or habitability. Some pathways are unsupported until model validation.

## 7. Deployment model

```text
React / WebGPU or future client
         | typed service boundary
Application API / umbrella facade (ASP.NET candidate)
         |                                |
Direct bounded execution           Scenario job lane
         |                                |
  co-located Rust kernels        bounded workers / shared Rust kernels
         |                                |
                   immutable world context
      Python/reference tools run separately for verification
```

Initially native WSL and Docker, logical isolation before network splitting. Avoid network/MCP calls per substep. Use one core runtime/fixture composition initially, with separate capacity reservations when both lanes exist. Future Kubernetes: Deployment/ClusterIP for stateless direct API where proven; durable scenario state, queues, checkpoint/replay/idempotency before worker scaling; finite jobs only when suitable. Kubernetes is optional, not state consistency or a science scheduler. PREP-R branch `feasibility/science-prep-r` commit `173502622fdbd02c74632e3f9a56918bf69a30e2` reviewed; recorded 79 native checks, 51 direct Docker checks plus 54 delegated native checks; 58 Python tests independently run; post-commit native/Docker rerun still required. Kubernetes single-node kind was Ready internally but Windows TLS interception blocked app deployment, no parity claim. Do not bypass trust; revisit R1 or later. No AWS or paid infrastructure now. Godot excluded; Unity future PC/console only; Android RN deferred.

## 8. Quality attributes and tests

| Attribute | Architecture response | Evidence gate |
|---|---|---|
| Correctness | Units/frames/time/model checks; independent reference, invariant/limiting cases | R0 and each solver stage |
| Latency | Context preparation outside hot loop, abort/shorter validity, dedicated capacity | R2/R5 representative tests |
| Scalability | Active views, aggregate/sparse state, model-specific time, work cap | R3–R8 measured, not assumed |
| Reproducibility | Immutable read set, versions, seeds, model/fixture hashes, stable order where applicable | R0/R5 |
| State consistency | Validated atomic transition against base revision, no direct writes | R5 |
| Agent safety | Structured capabilities, plan validation, bounded tools, explicit assumptions | R9 |
| Resilience | Managed launcher ownership, deadlines, cancellation, no partial state publication | PREP-R, R5 |
| Visualization | Server result, timestamped validity, interpolation not physics extrapolation, local rendering | R1/R2/R4 |
| Scientific honesty | Model regime, provenance, evidence classification, uncertainty, no false probabilities | All stages |

## 9. Documentation map and review gates

- [Scientific data and mathematical foundation](02_Genesis_Scientific_Data_and_Mathematical_Foundation_v0.3.md)
- [Calculation Service](03_Genesis_Scientific_Calculation_Service_Architecture_v0.3.md)
- [Simulation Service](04_Genesis_Scientific_Simulation_Service_Architecture_v0.3.md)
- [Domain capabilities catalogue](05_Genesis_Scientific_Domain_Service_Architectures_v0.3.md)
- [Stage-wise development and verification plan](06_Genesis_Science_Stagewise_Development_Plan_v0.2.md)

These documents are architecture discussion drafts derived from prior v0.2 and the 31 December discussions. The product baseline controls feature scope. The stage plan governs sequencing, not authorization to code. No production application, agent, database or infrastructure implementation is authorized by this document. Obtain R0 data/time/frame/codec approval and close PREP-R post-commit verification before development.
