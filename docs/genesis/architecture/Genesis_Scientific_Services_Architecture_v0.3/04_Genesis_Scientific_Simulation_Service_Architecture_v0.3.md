# Genesis — Scientific Simulation Service Architecture
**Version:** 0.3 | **Date:** 31 December 2026 | **Status:** proposed technical architecture  
**Depends on:** [Umbrella](01_Genesis_Umbrella_Scientific_Service_Architecture_v0.3.md), [Foundation](02_Genesis_Scientific_Data_and_Mathematical_Foundation_v0.3.md), [Calculation Service](03_Genesis_Scientific_Calculation_Service_Architecture_v0.3.md)

## 1. Mission and distinction

The Simulation Service evolves a scientific world over an objective and time horizon. It resolves a relevant changing context, coordinates physical/chemical/environmental capabilities, selects validated representations, localizes events, accepts consistent state revisions and returns outcomes. It is not merely an input/output wrapper and not an LLM performing physical calculations. An optional internal Scientific Agent interprets natural language, discovers capabilities and proposes or revises a validated scientific plan. An accepted structured plan must run and be replayable without LLM inference.

One authoritative scientific timeline initially. Temporary experiments may run from an immutable context without committing changes. Saved alternate game timelines and intervention-to-branch UI belong to Genesis application policy later (six max, one active, inactive frozen, no merges). The science platform supplies identity, snapshot/epoch/event and future lineage provisions, not game saves.

## 2. Logical component model

```mermaid
flowchart TB
  Q["Structured scenario / natural language"] --> SM["Scenario manager and admission"]
  SM --> CH{"Accepted plan exists?"}
  CH -- "No / needs review" --> AG["Scientific Agent (R9)"]
  AG <--> CTX["Agent context manager"]
  AG --> DISC["Capability metadata"]
  AG --> PM["Plan validation / versioning"]
  CH -- Yes --> PM
  PM --> R["Simulation runtime"]
  R --> RS["Resolve consistent state and environment"]
  RS --> DEP["Dependency and fidelity selection"]
  DEP --> SCH["Multi-rate scheduler / event boundaries"]
  SCH --> MOD["Typed scientific operations / workers"]
  MOD --> COUP["Coupling, transfer, convergence and validity checks"]
  COUP --> CHECK{"Accept transition?"}
  CHECK -- "Refine / budget permits" --> SCH
  CHECK -- "Accept" --> PUB["Atomic accepted revision & ordered events"]
  PUB --> WS["World root / immutable snapshots"]
  WS --> R
  CHECK -- "Cannot resolve" --> HALT["Partial / failed / blocked / review"]
  R -. "Exceptional plan review" .-> AG
  R --> OUT["Scientific outcome / diagnostics / assessment"]
```

| ID | Component | Responsibility | Stage |
|---|---|---|---|
| S01 | Scenario manager | Objectives, subject/environment/world, constraints, horizon, ownership and budget | R0 semantics; R5 thin structured runtime |
| S02 | Scientific Agent | Clarify assumptions, propose investigation plan/tool calls, interpret outcomes; never directly publish state | R5 scripted stub; R9 agent |
| S03 | Agent context manager | Bounded context and history, plan version, capability discovery, assumptions; authoritative state stays outside prompt | R9 |
| S04 | Plan manager | Validate graph, read/write dependencies, operation/model versions, time boundaries, coupling, caps, permission, review points | R5 hand-authored plan; R9 validated agent plan |
| S05 | State evaluator/context resolver | Consistent immutable model inputs, dynamic scientific relevance; explicit or automatic context | R0 fixture; R2–R5 real |
| S06 | Scheduler | Canonical timeline, active/background, domain-specific clocks and event boundaries | R5 minimal, R6/R7 coupled |
| S07 | Fidelity manager | Model/representation selection, promotion/demotion, applicability and error bounds | Metadata R0; R3/R4 policy; R6/R7 |
| S08 | Worker execution | Bounded domain tasks, parallel only if dependencies permit, cancellation/deadlines, separate interactive capacity | R5 |
| S09 | Coupling manager | Explicit exchange and feedback rules, iteration limits, conservation, convergence, refinement or fail | R5 thin; R6/R7 |
| S10 | Event and intervention manager | Localize events in physical time; validate order and preconditions; common natural/player path | R4; R5 |
| S11 | Snapshot/publication | Base revision compare, validate read/write set and transfer, atomic accepted changes and ordered events | R5 in-memory; durable storage deferred |
| S12 | Outcome evaluator | Accepted state/history, event records, validity, scientific uncertainty and model-specific assessment | R5; R8 broader |
| S13 | Job lifecycle/diagnostics | Submit/status/cancel/result, measured bounds, checkpoints/replay, cleanup | R5; future durability |
| S14 | MCP adapter | Versioned authorized tools over same typed API; no bypass or arbitrary model invocation | R9 |

## 3. Scenario and execution plan

Illustrative scenario (structured; no need for LLM):

```json
{
  "scenarioId":"s-001",
  "objective":"Investigate consequences of an asteroid encounter",
  "initialContext":{"worldId":"w-001","timelineId":"t-001","snapshotId":"snap-0042","subjectIds":["planet-001"],"environmentEntityIds":["asteroid-001","star-001"],"mode":"hybrid"},
  "horizon":{"value":1000000,"unit":"year"},
  "requestedOutcomes":["orbital-state","material-inventory","atmospheric-persistence","climate","biotic-potential"],
  "interventions":[],
  "budgetPolicyId":"review-required"
}
```

Year conversion, epoch, supported models and resource caps require R0/stage decisions. A scenario may contain a hypothetical event assumption (forced impact) or predict an encounter, never conflate them. A new result may be a no-impact outcome. A typed plan contains scenario/base revision, objective, operations and model versions, prerequisite read sets, proposed write sets, scheduling windows, error/work limits, coupling groups and convergence rules, event/review boundaries, output and stop conditions. Graph is a DAG of acyclic tasks with explicitly bounded coupling groups—not arbitrary recursion. Dynamic refinement can add work/modify future plan only after validation at accepted boundaries; version every plan revision.

### Work package semantics
- Scenario/work package ID, base snapshot/revision, input validity interval, model/version/fidelity.
- Immutable resolved typed context, subject/environment, field/source selection and omitted influence declaration.
- Start/end scientific times, proposed local steps/events, allowed work/memory/latency limits, deterministic random seed/stream where applicable.
- Proposed outputs, states, transfer ledger, event candidates, diagnostics, error and coverage; workers return proposals, not independent world writes.
- Record actual counts, dependencies, model provenance and uncertainty. If stale revision or invalid context, reject/re-resolve with budget; no implied success.

## 4. Runtime algorithm (conceptual)

1. Validate initial context and plan; establish canonical time and accepted base revision.
2. Resolve relevant entities/representations at current time. Determine next safe boundary from requested horizon, model validity, dependency/synchronization requirements and event candidates. Do not advance all objects at the smallest timestep.
3. Execute approved tasks locally/co-located where needed. Parallel independent tasks only; preserve deterministic order where applicable. Evaluate prescribed backgrounds with declared validity; active strongly interacting contexts may require coupled integration.
4. Detect and localize events; if a model predicts an earlier boundary, refine/rollback speculative computation and stop at that boundary. Do not commit a state that jumps over a significant encounter.
5. Check coupling/convergence and scientific constraints. Convergent fixed-point iterations, operator splitting or a combined model may be candidates if scientifically validated; explicit lag approximation only if accuracy justified. Limit iterations and require quantified error or fail.
6. Validate related proposed state changes against base revision, transfer budgets, model validity and event ordering. Commit atomically or reject. Invalidate affected derived representations; preserve unaffected configurations.
7. Publish accepted state/event record, update clock at boundary, record diagnostics and checkpoint as appropriate. Repeat until objective/horizon, cancellation, blocked model, budget or review trigger.
8. Return complete or explicitly partial outcome with accepted time/state only. Subsequent plans continue from accepted revision, never from a canceled speculative result.

At R5 prove this with a small hand-authored scenario (e.g. advance bounded orbital encounter, apply supported impact, resume), not general multi-physics scheduling.

## 5. Multi-rate time, fidelity and scientific consistency

```text
Scientific chronology ───────────────────────────────────►
Stellar track      ●─────────────────────────────────────●
Stable orbit       ●──────●──────●─────────●─────────────●
Encounter                                 ●●●●●●
Climate             ●────────●─────────────●─────────────●
Interior            ●──────────────────────●─────────────●
```

Intervals are conceptual, not selected numeric durations. Different model clocks must synchronize at coupling/event boundaries. Long-term aggregate steps are not orbital integrator steps. Earlier 100,000-year default / 1,000–10 million-year range were product hypotheses, not universal timestep or tested performance. An impact can invalidate orbit, climate, atmospheric and interior history immediately; adjust affected models before accepting the new state. If background state validity insufficient, re-evaluate or block. Avoid single smallest-step global clock and avoid impossible exact billion-year chaotic predictions.

Fidelity decisions require scientific relevance, error, event risk, capability coverage and budget. Large fragments explicitly tracked; smaller fragments may become aggregate distributions with relevant mass, angular momentum, velocity/size distribution and uncertainty retained. Do not discard mass, create objects without accounting or assume reconstruction exact. Fluid/climate/geological zones do not become separate gravitational masses when included in planet mass. Cap active bodies, model evaluations, regional cells, species, jobs, payloads, iterations, work and horizon; actual thresholds approved after experiments. Low-level computational heuristics are deterministic validated policies, not agent decisions every step.

## 6. State and transfer ownership

The Simulation Service owns accepted scientific state publication. Domain modules own state semantics and model-local behavior. For ocean evaporation, debit ocean and credit atmosphere at the same scientific boundary, preserving mass of water for a closed transfer (allow physically documented sources/sinks/phase changes). Track energy/latent heat and species changes when model scope requires them. A worker may return proposed updates but cannot independently commit one side. The runtime must validate base revision, dependencies, ID uniqueness/lineage, event order, applicable invariants, and publish all accepted changes together. Stale concurrent results are rejected or recomputed. Initially in-memory atomic publication and replay; eventual durable checkpoints and idempotency are separate design work. Kubernetes pod restart does not establish scientific continuity or exactly-once effects.

## 7. Example scenario decomposition

```mermaid
flowchart TD
  I["Initial star, target planet, asteroid"] --> O["Orbit propagation and encounter detection"]
  O --> Q{"Encounter?"}
  Q -- No --> EV["Continue declared evolution"]
  Q -- Yes --> HIT["Localize impact / validated outcome"]
  HIT --> TR["Proposed mass, momentum, heat, debris transfers"]
  TR --> PUB["Accept event and state"]
  PUB --> G["Interior/geology"]
  PUB --> A["Atmosphere"]
  G --> A
  O --> R["Irradiation"]
  R --> A
  A <--> C["Climate"]
  C <--> H["Fluid and water inventories"]
  H <--> CH["Geochemistry"]
  CH --> A
  H --> B["Biochemical / habitability assessment"]
  C --> B
  CH --> B
  B --> OUT["Outcome at accepted horizon"]
  EV --> OUT
```

This is an illustration for later coupled stages. No unsupported impact, climate or abiogenesis is executed merely because a scenario mentions it. Astrobiology can execute low-frequency deeper analysis when a suitable reservoir, chemical change, environmental persistence window or player investigation triggers it. Assess historical context within valid snapshots/models; do not infer missing chemical history. Generalized biological profiles include known anaerobic and hypothetical non-water solvent chemistries. Detailed ensembles or abiogenesis hypotheses are bounded exploratory tasks, not facts or clinical biology. Full ecology/genetics outside Mode A.

## 8. Scientific Agent and future MCP

Agent input may be natural language; it retrieves capability metadata, asks for missing inputs or makes explicit reviewable assumptions, proposes typed work packages and plan graph. Validator checks scientific schemas, model ranges, resource/work budgets, allowed tools and dependencies, ownership, state revision and event semantics. Agent can request exceptional investigation/replanning at accepted state boundaries. It must not execute arbitrary generated code, infer authoritative state from prose, skip unknown constraints or directly publish world changes. Use bounded tool calls, structured schemas, allowed capabilities, audit plan versions and outputs. Routine accepted-plan evolution/replay remains LLM-independent. R5 scripted planner stub and invalid-plan tests; R9 actual model/MCP after typed API and model evidence stable. MCP is a tool interface, not scientific authority or required transport.

## 9. Job lifecycle, reliability and evaluation

Proposed lifecycle: accepted → queued → running → checkpoint/accepted progress → completed / partial / canceled / failed / blocked. Explicit time horizon and accepted revision vs wall progress. Cancel/timeout stops future work; preserve last accepted state and prove owned cleanup. No partial publication. Replay against recorded model versions, input snapshots, plan, seeds/event order; compare numerically within approved tolerances where floating behavior differs. Record separate uncertainty (parameter, model, numerical, stochastic) and supported regimes. Report evidence classification for hypothetical outcomes; biological suitability ≠ probability of origin of life. Separate game score from scientific outputs.

Capacity: reserve direct workload resources; bounded queue and backpressure; compare service responsiveness during simulation using representative workload. WSL/native worker and Docker parity first. Later decide queue/persistence/job IDs, authentication, retry/idempotency, storage, observability and scaling after measurements. No broker/database or Kubernetes dependency in R0/R5 prototypes.

## 10. Stages and acceptance

| Stage | Simulation contribution | Evidence |
|---|---|---|
| R0 | Context, snapshot, event/transfer and model metadata contracts; synthetic scenario | Immutable/read-only direct result; coherent refs, typed invalid cases |
| R1 | Recorded scenario history/trajectory in test bench | Play/pause/time/validity and inspect provenance |
| R2–R4 | Validated elementary domain capabilities; event boundary and intervention model | Independent references and adverse cases |
| R5 | Hand-authored small plan, job lifecycle, accepted revision/event publication, replay, cancellation, mixed-lane isolation | No stale/partial writes; event stop/resume; reference parity |
| R6 | Stellar plus climate/atmosphere/water aggregate coupling | Mass/energy accounting and convergence, candidate limits |
| R7 | Interior/geochemistry/magnetosphere/richer cycle interactions | Model regimes and bounded coupled feedback, performance observations |
| R8 | Outcome integration, assessment, later game timeline policy; generalized biological potential | Score evidence separated, comparable histories, branch cap only application |
| R9 | Agent and MCP POC | Plan approval/version, no invented values, budget, repeat without inference |

See [stage plan](06_Genesis_Science_Stagewise_Development_Plan_v0.2.md). These are design intentions, no implementation authorization.
