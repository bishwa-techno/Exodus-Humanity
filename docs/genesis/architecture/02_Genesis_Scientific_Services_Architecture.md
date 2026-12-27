# Exodus: Humanity — Genesis scientific services architecture

**Version:** 0.2 · architecture discussion draft · 27 December 2026  
**Scope:** Genesis Mode A; reusable science platform for future Exodus and agent consumers.  
**Status:** Proposed architecture for review, not an implementation authorization.

**Revision 0.2:** Makes the internal Scientific Agent, context/plan management, simulation runtime and independent low-latency Calculation Service explicit in all relevant views.

## 1. Design decisions and evidence

| Classification | Position |
|---|---|
| Agreed product direction | Server-authoritative science; mobile/tablet client visualization; one detailed target planet per timeline; six timelines including original, one active, inactive frozen, no merging. Preserve Exodus persistent progression separately. |
| Agreed functional direction | Separate fast bounded calculations from longer scientific scenarios; access individual science capabilities independently; make the internal Scientific Agent a first-class simulation capability, without requiring an LLM for direct calls or routine execution. |
| Initial platform evidence | Linux/WSL 01B accepted within scope: Rust + ASP.NET worker fixture, numerical consistency and bounded jobs demonstrated. Client smoke compatibility accepted; deeper qualifications deferred/open. |
| Proposed architecture | Logical service modules, CPU-first kernels, Scientific Calculation Service, Scientific Simulation Service with internal agent, context/plan managers and runtime, typed capability registry, external MCP adapter, bounded process workers. |
| Open | Exact equations, supported physical regimes, coupling method, event accuracy, latency and cost budgets, API format, persistence technology, deployment topology, final framework choice. |

No production performance, full physics correctness, full science fidelity or cloud capacity is established by the platform tests.

## 2. System context and service access

```mermaid
flowchart TB
  G["Genesis / Exodus application"] --> API["Science Service facade · typed API"]
  E["External scientific application"] --> API
  A["External AI agents"] --> M["MCP adapter · validated tools"] --> API
  N["Natural-language scenario"] --> API
  subgraph SCI["Umbrella Scientific Service"]
    API --> CV
    API --> SM
    subgraph CALC["Scientific Calculation Service · fast path"]
      CV["Request validator"] --> CD["Operation dispatcher"]
    end
    subgraph SIM["Scientific Simulation Service · agentic path"]
      SM["Scenario manager"] --> ROUTE{"Accepted plan available?"}
      ROUTE -- No / exploration --> AG["Internal Scientific Agent (LLM)"]
      AG --> PM["Execution plan manager · validate and version"]
      ROUTE -- Yes --> PM
      PM --> RT["Simulation runtime · time, coupling, events"]
      RT -. Results / exceptional review .-> AG
      RT <--> ST[("Authoritative scenario state and events")]
    end
    CD --> R["Scientific capability registry / domain dispatch"]
    AG -. Discover model metadata .-> R
    RT --> R
    R --> D["Independent scientific domain modules"]
    D --> K["Shared mathematical and numerical kernels"]
  end
  CD --> V["Client outputs · computed results / valid trajectories"]
  RT --> V
```

**Umbrella Scientific Service** is the public science boundary. The **Scientific Calculation Service** and **Scientific Simulation Service** are separate logical execution paths using the same scientific capability catalog. The Scientific Agent is an internal component of the Simulation Service, not merely an external MCP consumer. Agent-mediated exploration is a supported execution mode; direct calculations and runtime execution of an already validated plan bypass the LLM.

| Concern | Scientific Calculation Service | Scientific Simulation Service |
|---|---|---|
| Input | Typed operation and bounded parameters | Natural-language objective or structured scenario |
| Admission | Latency-oriented validation and bounded work | Scenario validation, objectives, budget and ownership |
| Orchestration | Request validator and operation dispatcher | Scenario manager, internal agent, context and execution plan manager, runtime |
| LLM | Never in the calculation execution path | Used when interpretation, planning or exceptional re-planning is needed |
| State | No implicit timeline writes | Versioned authoritative scenario state |
| Outcome | Computed quantity, bounded state transition or trajectory | Scientific states, events, analysis, assessment and uncertainty |
| Resources | Reserved capacity for interactive calls | Bounded jobs, separate queue and resource budget |

An external AI agent can use the MCP adapter to invoke either interface, but does not replace the internal Scientific Agent. Authorization, scientific input validation, admission and publishing constraints apply to both. The boundary is logical; it does not mandate separate network deployment.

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

**Scientific Calculation Service fast path:** request validator → operation dispatcher → domain operation → validated result. Bounded execution, no LLM, no scenario manager or execution-plan generation, and no network calls per integration substep. A service can internally call its own kernels and other approved co-located capabilities. An external direct calculation returns a result, not a write to a timeline. A scene preview is not authoritative. Requests that cannot meet the compute budget return a typed partial result / unsupported or offer a scenario job; never silently omit important forces.

- Select models by physical regime and error budget: gravity in vacuum; drag/heating when atmospheric entry is in scope; buoyancy only where fluid effects apply. State model applicability explicitly; unsupported regimes fail or degrade transparently.
- Use continuous/swept encounter candidates and event localization where the model permits, adaptive integration and convergence/invariant checks. Instantaneous acceleration and bounded propagation are separate operations.
- Scientific coordinates use suitable precision and declared reference frames; render local/camera-relative coordinates. Interpolation respects event boundaries, does not advance beyond the valid trajectory, and distinguishes preview from confirmed results.
- Target low-latency bounded calls, not mandatory network requests at 30/60 Hz. Measure p50/p95/p99, CPU, memory, cancellation and error jointly on realistic workloads. No final latency numbers are approved.

## 5. Scientific simulation execution

```mermaid
flowchart TB
  S["Scenario definition / selected timeline"] --> V["Scenario manager · validate inputs, assumptions, objectives, budget"]
  V --> A{"Planning required?"}
  A -- Yes --> AG["Internal Scientific Agent · consult capabilities"]
  AG --> P["Execution plan manager · validate and version plan"]
  A -- No / accepted plan --> P
  P --> T["Choose next time boundary"]
  ST[("Authoritative state revision + RNG + events")] --> T
  T --> D["Dispatch typed work packages to domain modules"]
  D --> C["Couple models · iterate / refine within budget"]
  C --> Q{"Converged, valid, or event localized?"}
  Q -- Refine --> T
  Q -- Accept --> W["Atomic commit of state + ordered events"]
  W --> ST
  W --> H{"Objective / horizon reached?"}
  H -- No / routine --> T
  H -- Exceptional review --> AG
  H -- Yes --> O["Outcome, checkpoints, scorecards, uncertainty"]
  Q -- Cannot resolve --> F["Stop / unsupported / bounded partial result"]
```

The Simulation Service separates agent-driven planning from deterministic or numerically controlled execution. Scenario interpretation and classification produce a typed, validated execution graph; the plan manager verifies dependencies, model validity, permitted tools, constraints and budgets before runtime admission. A structured request with an already accepted plan can skip agent planning. The runtime reports intermediate outcomes to the agent at defined review boundaries when scientific investigation or plan revision is needed, not at every substep. A revised plan is checked and versioned before continuing from accepted state. Independent operations may run in parallel; ordering is determined by dependencies. Feedback loops require explicit coupling strategies, convergence criteria and iteration caps, not unchecked recursion or an arbitrary service execution order.

Example: an altered orbit changes irradiation; climate, water and atmosphere exchange quantities in a coupled step; selected geochemistry and habitability assessment consume the resulting validated state. During an encounter, localize the event, stop at the event boundary, run the impact model, commit the result and re-plan affected dependencies. If the event or model cannot be resolved within declared tolerances, return a safe partial/unsupported result. Interventions use the same event pathway as natural events.

Use a single canonical scenario time with model-specific substeps, event resolution, long-term aggregate evolution and a separate visualization clock. A 100,000-year aggregate step is a provisional hypothesis, never a physics integration step. Long chaotic trajectories cannot be promised; hybrid and statistical regimes need validation.

## 6. State ownership and contracts

| Concept | Minimal semantic contract (proposal, not a schema) |
|---|---|
| Capability descriptor | Service/operation ID, model/version, typed inputs/outputs, units/frame, validity range, dependencies, expected error and work limits |
| Calculation request/result | Input state and reference time, requested operation/interval, tolerance and compute limit → derived result, valid-until time, event candidates, error diagnostics, status |
| Scenario specification | Entities, initial conditions, interventions, objectives, horizon, assumptions, seed, fidelity and work budget |
| Execution plan | Scenario revision, objectives, operation graph, capability/model versions, ordering/coupling, review triggers, resource limits and validation status |
| Agent context | Objective, explicit assumptions, permitted capability metadata, approved plan version and selected intermediate summaries; never authoritative scientific state |
| Work package | Scenario/timeline ID, base state revision, read set, model version, time interval, execution budget |
| State transition | Proposed domain updates, inventory changes, diagnostics, events and provenance; never uncoordinated writes |
| Event | Event ID, scientific epoch, category, affected entities, preconditions, payload and model version |
| Checkpoint | State revision, scientific time, model versions, RNG state/streams, event cursor, lineage |
| Scenario outcome | Status, accepted state/history, diagnostics, assumptions, uncertainty, assessment and visualization projection |

Domain services own scientific rules and model-local calculations. The runtime owns canonical scenario state and publication. Pass typed immutable snapshots or controlled views, and accept validated proposed changes only once against the expected revision. Units, vector frames, time scales and precision must be explicit. Reserve deterministic ordering and random streams; compare numerical results within declared tolerances. Cancellation and timeout cannot publish incomplete state. Keep timeline rules in Genesis application policy, not in reusable physics.

## 7. Internal Scientific Agent and external MCP

```mermaid
flowchart TB
  N["Natural-language objective / exploratory scenario"] --> SM["Scenario manager"]
  G["Genesis structured scenario"] --> SM
  X["External agent"] --> M["MCP adapter / facade"]
  M --> SM
  M --> FC["Direct Calculation Service · no internal LLM"]
  subgraph SIM["Scientific Simulation Service"]
    SM --> ROUTE{"Need a new or revised plan?"}
    ROUTE -- Yes --> AG["Scientific Agent (LLM)"]
    AG <--> CTX["Agent context manager"]
    AG <--> C["Capability discovery"]
    AG --> P["Execution plan manager"]
    ROUTE -- No / accepted plan --> P
    P --> V["Validate / authorize / version plan"]
    V --> RT["Simulation runtime"]
    RT --> REV{"Exceptional review needed?"}
    REV -- Yes / summarize --> CTX
    REV -- No / routine --> RT
    RT --> O["Scenario results and diagnostics"]
    O --> EV["Outcome evaluator"]
    EV -. Interpret / investigate if requested .-> AG
  end
  C <--> REG["Scientific capability registry"]
  RT --> D["Scientific domain services"]
  FC --> D
```

| Internal component | Responsibilities |
|---|---|
| Scenario manager | Receive and classify natural-language or structured requests, establish objectives, constraints, initial conditions and selected timeline |
| Scientific Agent (LLM) | Clarify missing conditions, propose scientific capability calls and plans, interpret intermediate outcomes, propose further investigation or a revised plan |
| Agent context manager | Maintain bounded context, assumptions, current plan, tool metadata, results and review summaries; no authority to modify scientific state |
| Capability discovery | Read published operation descriptors, model validity/versions and permitted dependencies |
| Execution plan manager | Turn proposed actions into typed execution plans; validate dependencies, authorization, constraints, resource caps and models; version approved plans and revisions |
| Simulation runtime | Execute accepted operations, coordinate model-specific time steps, coupling and events, validate and publish state, return diagnostics; no LLM requirement in the hot path |
| Outcome evaluator | Produce computed history, scorecards, limits and uncertainty; optionally request agent interpretation without changing canonical scientific results |

**Agentic execution:** an agent can generate bounded tool requests or a composed execution plan from a plain-English objective. It can ask for missing facts or surface explicit assumptions instead of inventing physical inputs. If intermediate outcomes create an unhandled dependency, a model becomes invalid, an intervention changes the objective, or the user requests further investigation, the runtime may pause at an accepted state and request agent review. The next plan must be validated and versioned. Routine scientific events, convergence loops and numerical substeps remain deterministic/controlled runtime responsibilities. An agent cannot publish state, authorize unrestricted tools or change numeric results.

**Non-agent execution:** structured scenario requests using a validated plan may be executed or replayed without an LLM; fast direct requests always bypass the internal agent. The agentic mode is an integral platform capability, not a mandatory runtime dependency.

**External MCP:** expose meaningful tools (e.g. `propagate_orbit`, `estimate_atmospheric_escape`, `validate_scenario`, `submit_simulation`, `get_status`, `get_result`, `cancel_job`, `compare_timelines`) rather than every elementary kernel. External agents can use either the direct Calculation Service or the Simulation Service. Apply authentication, ownership, authorization, schema validation and compute caps to MCP just as to standard APIs. Store validated plans, model versions, assumptions, input states and seeds for independent replay; natural-language claims must not overwrite scientific results. LLM model/provider, planner implementation, tool schema and exact review triggers remain open.

## 8. Initial deployment and evolution

```mermaid
flowchart TB
  U["Mobile/web client"] --> API["ASP.NET Core candidate facade"]
  M["External MCP adapter"] --> API
  API --> C["Calculation Service · reserved low-latency lane"]
  API --> Q["Simulation Service · bounded scenario admission"]
  Q --> SM["Scenario manager"]
  SM --> AG["Internal Scientific Agent · optional planning/review"]
  SM --> PM["Execution plan manager"]
  AG --> PM
  PM --> RT["Simulation runtime · bounded job lane"]
  RT -. Review .-> AG
  C --> W["Rust compute workers · co-located domain libraries"]
  RT --> W
  RT <--> P["State/checkpoint repository + event history"]
  W --> C
  W --> RT
  C --> API
  RT --> API
```

This is a logical deployment proposal, not a selected runtime, LLM provider or database. Start with local WSL development, shared Rust libraries and separate bounded process workers where useful (building on 01B). Co-locate domain operations inside workers; avoid network and MCP calls per numerical operation. The Simulation Service's agent and planning/control components are isolated from the calculation execution lane. Separate fast and long-running admission queues with capacity reservation and shared limits; isolate LLM inference waits from worker slots, cancellation and time-critical work. Do not assume one new process per hot-path calculation meets latency goals. Compare persistent workers and local in-process calls on measured POCs. Persist only accepted state/checkpoints; durable queue and storage selection remain open. Production Linux qualification, aggregate OS quotas, retries/idempotency, authentication, observability, deployment/release and representative capacity remain open. Distribute scientific services only when measurements justify that boundary.

## 9. Proposed next decisions (before any implementation)

1. Agree logical domain-service boundaries and operation versus transition contracts.
2. Define the celestial mechanics POC: supported bodies/regimes, units, frames, reference integrator and error/event targets; exercise the four agreed interventions.
3. Compare bounded analytical/numerical methods and validated hybrid transitions; measure fast-path latency and model error together, including against close-encounter references.
4. Design coupling/time/event/state semantics for the planetary POC and independently review model references. Then integrate snapshots/trajectories with playback and finally branch/replay.
5. Derive an internal Scientific Agent planning/review POC and external MCP feasibility study from stable typed capabilities. Test plan validation, replay without the LLM, bounded re-planning and fast-lane isolation before accepting agent integration.

Preserve the original Exodus flagship separate from Genesis rules. The preceding service decomposition and deployment choices are recommendations for architecture review; no production work or new Codex implementation prompt is authorized by this draft.
