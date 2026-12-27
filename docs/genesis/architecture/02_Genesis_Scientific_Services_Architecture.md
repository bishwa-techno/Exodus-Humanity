# Exodus: Humanity — Genesis scientific services architecture

**Version:** 0.1 · architecture discussion draft · 27 December 2026  
**Scope:** Genesis Mode A; reusable science platform for future Exodus and agent consumers.  
**Status:** Proposed architecture for review, not an implementation authorization.

## 1. Design decisions and evidence

| Classification | Position |
|---|---|
| Agreed product direction | Server-authoritative science; mobile/tablet client visualization; one detailed target planet per timeline; six timelines including original, one active, inactive frozen, no merging. Preserve Exodus persistent progression separately. |
| Agreed functional direction | Separate fast bounded calculations from longer scientific scenarios; access individual science capabilities independently; support future agent-driven investigation. |
| Initial platform evidence | Linux/WSL 01B accepted within scope: Rust + ASP.NET worker fixture, numerical consistency and bounded jobs demonstrated. Client smoke compatibility accepted; deeper qualifications deferred/open. |
| Proposed architecture | Logical service modules, CPU-first kernels, scenario runtime, typed capability registry, optional agent and MCP adapter, bounded process workers. |
| Open | Exact equations, supported physical regimes, coupling method, event accuracy, latency and cost budgets, API format, persistence technology, deployment topology, final framework choice. |

No production performance, full physics correctness, full science fidelity or cloud capacity is established by the platform tests.

## 2. System context and service access

```mermaid
flowchart TB
  G["Genesis / Exodus application"] --> API["Science Service facade · typed API"]
  E["External scientific application"] --> API
  A["External AI agents"] --> M["MCP adapter · validated tools"] --> API
  N["Natural-language scenario"] --> L["Optional scientific reasoning agent"] --> API
  API --> C["Direct calculation access"]
  API --> S["Scenario execution runtime"]
  C --> R["Capability registry / domain dispatch"]
  S --> R
  R --> D["Independent scientific domain modules"]
  D --> K["Shared mathematical and numerical kernels"]
  S <--> ST["Authoritative scenario state / event history"]
  C --> API
  S --> API
  API --> V["Client playback · trajectories, events, snapshots"]
```

**Science Service** is the public umbrella and discovery surface, not a single scientific algorithm. The agent is an optional consumer of the same authorized interfaces, never the sole orchestrator or a dependency of direct calculations. The facade routes bounded operations and scenario jobs; authenticated application policy and simulation admission remain outside domain equations.

## 3. Scientific capability and module structure

```mermaid
flowchart TB
  R["Registry: operation IDs, schemas, model versions, validity, cost"] --> P["Physics · celestial mechanics, impact, regime/force composition"]
  R --> S["Stellar science · evolution, irradiation"]
  R --> G["Planetary science · geophysics, geology, magnetosphere"]
  R --> E["Environmental science · atmosphere, climate, hydrology, geochemistry"]
  R --> B["Astrobiology · potential niches and assessment inputs"]
  P --> K["Numerics: integration, root finding, vectors, units, RNG"]
  S --> K
  G --> K
  E --> K
  B --> K
```

Use logical bounded contexts with published contracts, not one network endpoint per elementary formula. Every domain may expose elementary operations, bounded propagation and/or event candidates where scientifically meaningful. System generation supplies initial conditions; scorecards are derived game-model indices, not scientific probabilities. Models are interchangeable only within compatible semantics and validated ranges.

| Domain | Key inputs → outputs |
|---|---|
| Celestial mechanics | Mass, positions, velocities, frame → acceleration, states, trajectory segments, close encounters |
| Impact | Encounter state, sizes, material properties → parameterized outcome, mass/energy/momentum transfer and event records |
| Stellar evolution | Stellar mass, age, composition/model → luminosity, radiation and stellar state |
| Geophysics/geology | Interior, rotation, tides and inventory → heat, outgassing, gravity and surface-related quantities |
| Magnetosphere | Rotation/interior and stellar forcing → modelled shielding/interaction conditions (not a universal bonus) |
| Atmosphere/climate/hydrology | Gas/water inventories, radiation, heat → pressure, temperature, escape and phase distribution; coupled iteratively |
| Geochemistry | Inventories, energy, environment → selected reactions and material budgets |
| Astrobiology | Environment and energy/chemical gradients → potential niches, assumptions and uncertainty; no probability of abiogenesis |

## 4. Fast physical calculation and visualization

```mermaid
flowchart LR
  I["Typed request: state, interval, tolerances"] --> V["Validate units, frame, bounds"]
  V --> R["Select applicable physical regime / forces"]
  R --> N["Integrate / propagate with adaptive control"]
  N --> E{"Event or regime boundary?"}
  E -- Yes --> B["Localize boundary; stop and return event"]
  E -- No --> C["Check errors / applicable invariants"]
  C --> O["Return state, valid trajectory, diagnostics"]
  B --> O
  O --> P["Client buffer and interpolation"]
  P --> D["WebGPU render at independent frame rate"]
```

**Fast path:** bounded execution, no LLM, no network calls per integration substep. A service can internally call its own kernels and other approved co-located capabilities. An external direct calculation returns a result, not a write to a timeline. A scene preview is not authoritative. Requests that cannot meet the compute budget return a typed partial result / unsupported or offer a scenario job; never silently omit important forces.

- Select models by physical regime and error budget: gravity in vacuum; drag/heating when atmospheric entry is in scope; buoyancy only where fluid effects apply. State model applicability explicitly; unsupported regimes fail or degrade transparently.
- Use continuous/swept encounter candidates and event localization where the model permits, adaptive integration and convergence/invariant checks. Instantaneous acceleration and bounded propagation are separate operations.
- Scientific coordinates use suitable precision and declared reference frames; render local/camera-relative coordinates. Interpolation respects event boundaries, does not advance beyond the valid trajectory, and distinguishes preview from confirmed results.
- Target low-latency bounded calls, not mandatory network requests at 30/60 Hz. Measure p50/p95/p99, CPU, memory, cancellation and error jointly on realistic workloads. No final latency numbers are approved.

## 5. Scientific simulation execution

```mermaid
flowchart TB
  S["Scenario definition / selected timeline"] --> V["Validate inputs, assumptions, objectives, budget"]
  V --> P["Resolve capability dependencies / versioned execution plan"]
  P --> T["Choose next time boundary"]
  ST[("Authoritative state revision + RNG + events")] --> T
  T --> D["Dispatch typed work packages to domain modules"]
  D --> C["Couple models · iterate / refine within budget"]
  C --> Q{"Converged, valid, or event localized?"}
  Q -- Refine --> T
  Q -- Accept --> W["Atomic commit of state + ordered events"]
  W --> ST
  W --> H{"Objective / horizon reached?"}
  H -- No --> T
  H -- Yes --> O["Outcome, checkpoints, scorecards, uncertainty"]
  Q -- Cannot resolve --> F["Stop / unsupported / bounded partial result"]
```

Scenario interpretation, classification and planning produce a typed, validated execution graph. Independent operations may run in parallel; ordering is determined by dependencies. Feedback loops require explicit coupling strategies, convergence criteria and iteration caps, not unchecked recursion or an arbitrary service execution order.

Example: an altered orbit changes irradiation; climate, water and atmosphere exchange quantities in a coupled step; selected geochemistry and habitability assessment consume the resulting validated state. During an encounter, localize the event, stop at the event boundary, run the impact model, commit the result and re-plan affected dependencies. If the event or model cannot be resolved within declared tolerances, return a safe partial/unsupported result. Interventions use the same event pathway as natural events.

Use a single canonical scenario time with model-specific substeps, event resolution, long-term aggregate evolution and a separate visualization clock. A 100,000-year aggregate step is a provisional hypothesis, never a physics integration step. Long chaotic trajectories cannot be promised; hybrid and statistical regimes need validation.

## 6. State ownership and contracts

| Concept | Minimal semantic contract (proposal, not a schema) |
|---|---|
| Capability descriptor | Service/operation ID, model/version, typed inputs/outputs, units/frame, validity range, dependencies, expected error and work limits |
| Calculation request/result | Input state and reference time, requested operation/interval, tolerance and compute limit → derived result, valid-until time, event candidates, error diagnostics, status |
| Scenario specification | Entities, initial conditions, interventions, objectives, horizon, assumptions, seed, fidelity and work budget |
| Work package | Scenario/timeline ID, base state revision, read set, model version, time interval, execution budget |
| State transition | Proposed domain updates, inventory changes, diagnostics, events and provenance; never uncoordinated writes |
| Event | Event ID, scientific epoch, category, affected entities, preconditions, payload and model version |
| Checkpoint | State revision, scientific time, model versions, RNG state/streams, event cursor, lineage |
| Scenario outcome | Status, accepted state/history, diagnostics, assumptions, uncertainty, assessment and visualization projection |

Domain services own scientific rules and model-local calculations. The runtime owns canonical scenario state and publication. Pass typed immutable snapshots or controlled views, and accept validated proposed changes only once against the expected revision. Units, vector frames, time scales and precision must be explicit. Reserve deterministic ordering and random streams; compare numerical results within declared tolerances. Cancellation and timeout cannot publish incomplete state. Keep timeline rules in Genesis application policy, not in reusable physics.

## 7. Optional scientific agent and MCP

```mermaid
flowchart LR
  U["Natural-language scientific objective"] --> A["Reasoning agent: clarify / plan / interpret"]
  A --> REG["Capability metadata"]
  A --> P["Typed scenario or direct tool request"]
  X["External agent"] --> M["MCP adapter"]
  M --> P
  G["Genesis structured UI"] --> P
  P --> V["Validate inputs, models, permissions, budget"]
  V --> C["Bounded calculation"]
  V --> S["Scenario runtime"]
  C --> O["Results + evidence + limits"]
  S --> O
  O --> A
  O --> G
```

Expose meaningful tools (e.g. `propagate_orbit`, `estimate_atmospheric_escape`, `validate_scenario`, `submit_simulation`, `get_status`, `get_result`, `cancel_job`, `compare_timelines`) rather than every elementary kernel. Agent may propose revised scenarios, surface missing inputs or interpret results; the runtime checks scientific dependencies and handles routine events without an LLM per step. Save validated plans, model versions, assumptions and seeds for independent replay. Natural-language claims must not overwrite scientific results. Apply authentication, ownership, authorization and compute caps to MCP just as to standard APIs.

## 8. Initial deployment and evolution

```mermaid
flowchart TB
  U["Mobile/web client"] --> API["ASP.NET Core candidate facade"]
  M["Optional MCP adapter / agent"] --> API
  API --> C["Bounded low-latency calculation lane"]
  API --> Q["Bounded scenario job queue"]
  C --> W["Rust compute workers · co-located domain libraries"]
  Q --> W
  W --> P["State/checkpoint repository + event history"]
  W --> API
  P --> API
  API --> U
```

This is a logical deployment proposal, not a selected runtime or database. Start with local WSL development, shared Rust libraries and separate bounded process workers where useful (building on 01B). Keep fast and long-running admission queues separate with shared limits and capacity reservation; avoid starvation and do not assume one new process per hot-path calculation will meet latency targets. Compare persistent workers and local in-process calls on measured POCs. Persist only accepted state/checkpoints; durable queue and storage selection remain open. Production Linux qualification, aggregate OS quotas, retries/idempotency, authentication, observability, deployment/release and representative capacity remain open. Distribute individual scientific services only when measurements justify that boundary.

## 9. Proposed next decisions (before any implementation)

1. Agree logical domain-service boundaries and operation versus transition contracts.
2. Define the celestial mechanics POC: supported bodies/regimes, units, frames, reference integrator and error/event targets; exercise the four agreed interventions.
3. Compare bounded analytical/numerical methods and validated hybrid transitions; measure fast-path latency and model error together, including against close-encounter references.
4. Design coupling/time/event/state semantics for the planetary POC and independently review model references. Then integrate snapshots/trajectories with playback and finally branch/replay.
5. Derive an agent/MCP feasibility study from stable typed capabilities; do not place an LLM in the core numerical execution path.

Preserve the original Exodus flagship separate from Genesis rules. The preceding service decomposition and deployment choices are recommendations for architecture review; no production work or new Codex implementation prompt is authorized by this draft.
