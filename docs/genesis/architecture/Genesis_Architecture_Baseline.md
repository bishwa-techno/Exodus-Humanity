# Genesis Mode A — Preliminary architecture baseline
Version 0.1 | 2 December 2026 | Feasibility input, not production approval

## References and scope
Read `docs/exodus/Master_Vision.md`, `docs/genesis/Product_Baseline.md`, `docs/genesis/Architecture_Kickoff.md` and root `AGENTS.md`. These remain authoritative for agreed scope. This document consolidates the architecture discussion; proposals below are not approved technology selections.

Genesis is a mobile/tablet scientific sandbox: configure a stellar system, select a target planet, observe evolution, intervene and compare outcomes. One detailed planet per timeline; six timelines maximum including original, one active at a time, inactive timelines frozen, no merging. Four core interventions: deflect asteroid, alter planet/moon trajectory, remove object, create comet with position and velocity. Outcomes follow the model, not scripted success. No civilization or population simulation, research-grade CFD or genetics. Astrobiology assesses potential niches, not probability of abiogenesis. Exodus remains separate: persistent offline evolution, coexisting colonies, inherited technology/biology and interstellar expansion; Genesis caps and scheduling must not be embedded in reusable science modules.

## Logical architecture
```
Client: UI / input / visualization / local cache
        rendering core / animation / visual clock
        | commands, job progress, states, events |
Application server: validation / ownership / experiment manager
        timeline manager / job manager
        |
Scientific runtime: orchestrator / scientific time / event handling
        stellar / orbital / planetary / astrobiology / assessment
        |
Persistence: versioned checkpoints / lineage / events / metadata
```
These are logical boundaries, not mandated services. The runtime should run headlessly without HTTP, database or graphics dependencies. The application layer controls job lifecycle; persistence adapters store results. Initial deployment candidate: modular API and bounded CPU workers, no mandatory broker or microservices. Client draws frames locally; server never streams rendered video. Offline cached viewing is possible; authoritative advancement requires server connectivity.

| Engine | Responsibility | Output examples |
|---|---|---|
| Stellar | Generate coherent initial conditions; stellar evolution | luminosity, age, radiation |
| Orbital | Propagation, perturbations, encounter detection, interventions | trajectories, impact events, tides |
| Planetary | Coupled internal heat, geology, atmosphere, escape, climate, water, magnetism, chemistry | physical state, coarse maps |
| Time/event | Coordinate model-specific time steps and event boundaries | ordered events, scientific time |
| Astrobiology | Assess energy gradients, solvents, niches, plausible pathways | categorized potentials, evidence/uncertainty |
| Assessment | Multidimensional indices, not Earth-likeness or validated probabilities | scorecard and discovery metadata |
| Rendering | Procedural surfaces, atmosphere, orbit views, camera and overlays | local frames, visual interpolation |
| Timeline | Shared immutable history, checkpoints, branching and comparisons | lineage and saved states |

## Scientific execution proposal
Use analytical/secular propagation where valid, numerical integration for bounded encounters, empirical and aggregate planetary models, statistically aggregated minor impacts. Separate physical orbit, long-term scientific and visual clocks. A 100,000-year default aggregate step and 1,000–10 million-year adaptive normal range are hypotheses, not orbital integration steps. Interrupt at scheduled/detected events; define regime-switch validation and model limits. Do not claim exact chaotic trajectories over billions of years. Coupling must preserve conservation where applicable and avoid timestep-dependent event sampling. Detailed engine interaction and equations remain open. Prefer deterministic seeds per process, stable event ordering and versioned models; compare within declared numerical tolerances rather than promise bitwise cross-platform identity.

## Proposed contract principles (not final schemas)
Use explicit SI units and declared reference frames; scientific timestamps separate from wall-clock and visual time. Keep physical radius/distances separate from display scales. State envelopes carry schema/model version, experiment/timeline identity, checkpoint lineage, revision, seed metadata and scientific time. Commands carry expected revision and idempotency identity; validate ownership, ranges and job limits. Events carry time, type, provenance and state revision. Jobs expose queued/running/completed/failed/cancelled status; define atomic checkpoint publication and cancellation semantics. Send compact states, events, trajectories, coarse maps and procedural seeds rather than frames. Use f64 or appropriate precision for science; camera-relative/scaled rendering coordinates are non-authoritative.

## Decision register
| ID | Direction | Status |
|---|---|---|
| A01 | Mobile/tablet, server-authoritative science, local rendering | Agreed |
| A02 | Six timelines, one active, inactive frozen | Agreed |
| A03 | Rust/WebGPU rendering; Godot excluded; Unity future only | Preferred / excluded / deferred respectively |
| A04 | React Native UI; web-first React/WASM prototype | Candidate / proposed |
| A05 | Rust scientific runtime; Python/SciPy/REBOUND references | Proposed |
| A06 | ASP.NET Core or Axum API; Rust worker process vs native FFI | Open |
| A07 | PostgreSQL metadata, binary snapshots/object storage | Candidate |
| A08 | REST plus SSE or WebSocket; Linux containers | Proposed |
| A09 | On-demand jobs, no idle Genesis simulation; reusable scheduling boundary | Proposed |
| A10 | Hybrid orbital models, CPU-first, modular runtime | Proposed |
| A11 | Exact equations, versions, licenses, supported devices, costs, quotas | Open |

## Feasibility sequence and provisional budgets
1. Rendering: shared Rust/wgpu core in browser/WASM and native Android; investigate iOS Metal and React Native integration. Use existing React/WebGPU POC if supplied, Python/Ursina for reference only. Compare Dawn-based RN WebGPU as alternative, not equivalent proof of Rust reuse.
2. Orbit: reference integration, four interventions, conservation, encounter detection, horizon and runtime.
3. Planet evolution: irradiation, heat, atmosphere, escape, water/ice; convergence and reference cases.
4. Integration: bounded server job, interruption, progress, cancellation, local playback.
5. Branching: six timelines, shared history, reproducibility, storage and comparisons.

Hypotheses: sustained 30 FPS midrange mobile, up to 60 FPS high-end, local response <200 ms, client memory <500 MB; aggregate 5 Gyr <10 s excluding detailed encounters; roughly 64 bodies total, one detailed encounter at a time; 50–150 global variables, up to ~1,000 cells, 8–12 gases, 10–20 pathway/archetypes, 500–1,000 checkpoints per timeline. These are not validated or approved gates. No benchmark or platform test has been run. The initial Codex task is toolchain and platform feasibility only; full scientific POCs follow separate approval.
