# Exoplanet: Genesis — scientific services incremental development and test plan

**Version:** 0.1 · 27 December 2026  
**Status:** Proposed plan for architecture review; no production coding or environment changes authorized.  
**Inputs:** Genesis Mode A product baseline v1.0; Scientific Services Architecture v0.2; Architecture Diagrams v0.2; accepted bounded platform/WSL feasibility 01B (branch `feasibility/01b-linux`, reviewed commit `29e570bec4e22c0ed25b690b4ce612ef02abd8bb`).  
**Suggested destination after approval:** `docs/genesis/development-plan/03_Genesis_Science_Incremental_Development_Plan.md`. No repository changes made by this planning exercise.

## 1. Strategy: build and test vertical slices, not entire science engines

The architecture contains two paths with different execution guarantees:

- **Scientific Calculation Service (fast):** typed, bounded operations; no agent or scenario orchestration; no implicit timeline mutation; independent interactive capacity.
- **Scientific Simulation Service (stateful):** validated execution plans, canonical time, coupling, versioned state, events and checkpointing. The internal Scientific Agent plans/reviews when necessary; ordinary execution and replay do not depend on an LLM.
- Both use the same registered, scientifically validated capabilities and numerical kernels. Do not duplicate formulas or implement every science discipline as a network microservice.

Develop reusable test components first, then deliver thin end-to-end slices. Every slice must be independently calculable, reference-testable, visually inspectable where relevant, and executable against the server when the API is applicable. A successful visual demonstration does not prove scientific correctness; a numerical unit test does not prove visual or server behavior.

**First milestone:** the user can configure a simple star and orbiting body in a reusable test bench, request bounded propagation from a real WSL calculation service, see the authoritative path animate, inspect timestamps/errors and compare it with an independent reference. Next expand to a small multi-body system and encounters. No polished game UI, full planet simulation or LLM required for this milestone.

```mermaid
flowchart LR
  F["Fixtures and scenario editor"] --> API["Science facade / test host"]
  API --> C["Calculation Service"]
  API --> S["Simulation Service (later in same bench)"]
  C --> D["Registered science capabilities"]
  S --> D
  R["Analytic / Python reference runner"] --> V["Numerical comparator"]
  D --> V
  C --> P["Trajectory / event playback"]
  S --> P
  F -. Recorded mock data .-> P
  P --> G["Graphics test viewer"]
  V --> T["Diagnostics / evidence dashboard"]
  P --> T
  API --> T
```

## 2. Reusable test platform / components

Priorities: P0 = immediate foundation or first vertical slice; P1 = required before coupled science; P2 = subsequent platform/agent maturity. A P0 item means the smallest useful version, not the finished product. Build the physical viewer and fixtures concurrently with the headless work where practical.

| ID | Component | Priority | Minimum deliverable | Later extensions / boundaries |
|---|---|---|---|---|
| TB-01 | Basic Graphics Test Viewer | P0 | Reuse the React/WebGPU and Rust/wgpu/WASM feasibility scene where practical. Star/planet/moon/asteroid markers or spheres, 3D camera orbit/zoom/pan, orbit lines, scale and axes, object selection and diagnostic panel. | Planet surface, atmospheres, regional overlays, charts. Physical vs display scale clearly labeled. No production assets or mobile polish. |
| TB-02 | Basic Calculation Component / numerical lab | P0 | CLI and small web form or API client for a named capability, input parameters/units, JSON result, runtime/errors, reference comparison; test directly and through the API. Start with a known analytic gravity/orbit case. | Capability registry driven inputs, parameter sweeps, error curves; no duplicate client-side authoritative equations. |
| TB-03 | Basic Animation / trajectory player | P0 | Recorded timestamped positions, segment sampling/interpolation, play/pause/scrub/speed, event markers, stop at valid-until time. Independent of GPU and numerical rate; then connect to TB-01. | Segment buffering, boundary discontinuities, revision changes, reconnect, collision visualization. No physics extrapolation past an accepted segment. |
| TB-04 | WSL / container server test environment | P0 | Reuse dedicated Ubuntu WSL2 and existing Rust/.NET fixture; repeat smoke on native Linux filesystem, start/stop script, health and API smoke. Add a single minimal container image/profile after the native path works and container runtime is approved. | Container vs native parity, controlled multi-worker lanes, quotas, observability. No AWS, Kubernetes, mandatory broker or Docker Desktop assumption. |
| TB-05 | Scientific Reference and Verification Lab | P0 | Python/SciPy/analytic reference fixtures with provenance, pinned versions, input/output snapshots, numerical error, invariants and convergence reports. | Independent N-body reference tool evaluation, uncertainty and sensitivity analyses. Never derive the only golden results from the same production implementation. |
| TB-06 | Scenario / Fixture Editor and Catalog | P0 | Versioned typed fixture files and small parameter editor: entities, masses, radius, position/velocity, frame/time, seed, interval, model and budget. Fixed known cases with file import/export. | Intervention editor, planet inventories, scenario comparison; explicit invalid-input and unsupported cases. |
| TB-07 | Contract and Integration Test Harness | P0 | Minimal versioned requests/results, capability descriptors, trajectory/event payloads, mocks, schema/units tests and API end-to-end checks. | Work package, state transition, checkpoints, jobs, agent tools, compatibility/migration tests. |
| TB-08 | Diagnostics / Performance / Fault Harness | P0 | Numerical trace, test status, operation duration, queue/service/round-trip time, request/response bytes; CPU/RSS and sample environment. Reuse 01B caps, cancellation and process cleanup checks. | Percentile/throughput runs, mixed-lane load, latency isolation, faults, persistence recovery, frame-time samples. Keep measurements scoped to workload and hardware. |
| TB-09 | Scenario Runtime Test Driver | P1 | Hand-authored minimal execution plan, submit/status/result/cancel, time interval, accepted revision, event and outcome. Run directly or via API; no LLM. | Coupled models, retries/idempotency, checkpoints/replay, agent review triggers, durable jobs. |
| TB-10 | Scientific State and History Inspector | P1 | View state revisions, event timestamps, accepted changes and model versions; export/checkpoint/reload. | Timeline tree, six-way comparable-age comparison, lineage and replay validation. |
| TB-11 | Agent / MCP Test Harness | P2 (contract/stub P1) | Scripted planner stub for valid, missing-input, invalid and review cases; plan validation and replay first. Then a bounded real-agent POC and optional external MCP adapter. | Tool traces, authorization and budget checks, latency isolation, refusal/partial results, human-readable assumptions and outcome explanations. |
| TB-12 | Repeatable Test Runner and Evidence Index | P0 | One documented command per suite (kernel, reference, contract, API, viewer, server) and a consolidated dated report with commit, configuration, logs and pass/fail/skip/blocked results. | CI gates, container-image identities, automated comparison against prior accepted results, performance trend tracking. |

### 2.1 One reusable test application: Science Test Bench

**Recommendation:** TB-01/02/03/06/07/08 present a common browser-hosted test bench rather than twelve unrelated test UIs. Keep reference runner and automated suites headless. A minimal screen can contain:

- Left: scenario/fixture selector, entity parameters, model, requested horizon, tolerances and intervention controls.
- Center: 3D scene with selectable bodies, orbit/trajectory segments, event markers, actual vs reference overlay.
- Bottom: physical time, playback controls, valid-until timestamp and timeline scrubber.
- Right: direct calculation input/results or simulation job status, numerical error, invariant diagnostics, server latency, event log and export.
- Data source switch: **Recorded fixture / Real server / Reference overlay**; always label which is shown. Synthetic fixtures prove the viewer/contract, not physics. A deliberately incorrect fixture proves the comparator rejects errors.

Use the browser first because existing rendering POCs are available; preserve mobile/tablet targets and run representative-device playback later. Android RN remains deferred by user. Keep debug visual layers separate from production UX.

### 2.2 Initial test server

```mermaid
flowchart TB
  B["Science Test Bench / CLI on Windows"] --> A["Loopback-bound Science API in WSL"]
  A --> F["Fast calculation lane / reserved capacity"]
  A --> J["Simulation job lane (enable incrementally)"]
  F --> K["Shared Rust scientific capability libraries"]
  J --> K
  J --> S["Local test state / checkpoint repository"]
  A --> E["Test logs, timings, health, evidence"]
  P["Python reference runner"] --> E
```

1. Verify current repository status and 01B evidence, toolchain pins and running WSL distro. Do not reinstall working tools or disturb other distros.
2. WSL native first: run locked builds and smoke tests, facade, calculation worker and reference comparison. Document endpoint, local access, health and controlled shutdown. Keep test endpoint local; do not expose the machine publicly.
3. Container profile second: inspect existing runtime/availability (e.g. Linux-native Docker/Podman within WSL if approved). Define locked build input and image identity, minimal non-root service, explicit ports/volumes, resource limit plan, health checks, logs, graceful stop and deletion only of owned containers. Prefer one minimal API/worker deployment profile with logical service boundaries; no orchestration platform required.
4. Run the same reference/contract/server suite natively and in container. Verify numerical equivalence within declared tolerances, status semantics and timeout/cancellation/restart behavior, then compare latency/CPU/memory. Do not equate a container smoke with cgroup/resource-enforcement qualification. WSL-native remains a valid fallback if container setup is blocked.
5. Before overload or resource policy tests, agree worker limits and available host capacity. Measure mixed workloads when both lanes exist; retain the previously deferred blocked-stdin and aggregate resource isolation qualification items.

## 3. Prioritized work package sequence

IDs are **planning work packages**, not approved Codex prompts. Retain main feasibility POC numbers (02 orbital, 03 coupled evolution, 04 integration, 05 branching). R0–R9 below are proposed release/review gates, not dates or commitments. A gate may split into multiple sessions. No need to implement all capabilities of one domain before starting the next.

| Gate / package | Priority | Build in scope | Dependencies | Demonstration / acceptance focus |
|---|---|---|---|---|
| R0 / 02-F0: contracts and baseline | P0 | Model/operation IDs; SI and reference-frame conventions; scenario, calculation result, timestamped segment/event and diagnostics envelopes; approved fixture set and tolerances. Inventory existing code and harnesses. | 01B + architecture review | Same fixtures load in CLI, viewer, reference runner. Invalid units/bounds rejected; expected and observed values machine-readable. No final API format or database required. |
| R1 / 02-F1: test bench & local deployment | P0 | TB-01–08/12 minimum; build a simple multi-body scene, animate recorded reference trajectories, calculation query form, WSL service health and small typed operation; container profile after native passes. | R0 | User can start bench, select fixture, see movement with play/pause and inspect output/errors. Fault fixture fails as expected; health and clean stop. Native/conditional container parity report. |
| R2 / 02-A: elementary orbital vertical slice | P0 | Gravity acceleration, vector/state conventions, orbital elements where supported, two-body propagation in vacuum; direct Calculation Service. Independent analytic and numerical reference. | R0, R1 | Real server trajectory replaces fixture in same viewer; circular/elliptical cases, conservation where applicable, convergence on refinement, timing, malformed bounds, no agent/implicit state write. |
| R3 / 02-B: small multi-body dynamics | P0 | 3D mutual gravity for bounded system; compare numerical methods; perturbation, closest approach, regime validity, prediction horizon. Star + three planets + moon + minor body as kickoff case. | R2 | Headless independent reference plus visible N-body trajectories. Translation/frame tests, energy/momentum, convergence, close approach and declared prediction limit. Budget cap; no exact billion-year paths. |
| R4 / 02-C: event and intervention proof | P0 | Swept/continuous encounter candidates and time-of-impact localization; event stop; parameterized impact outcome limited to stated model; four agreed interventions; natural/command event consistency. | R3 | Hit, near miss, grazing, high-speed between-samples crossing; no tunnelling within supported cases. Animate event at physical time, never beyond valid segment. Show all four interventions and allow non-collision. Account for external command impulses/removal; check invariants only where appropriate. |
| R5 / 04-A: thin deterministic scenario runtime | P1 | TB-09/10; scenario state, one validated hand-authored plan, time boundary, events, revision-checked commit, job/status/cancel/checkpoint. Agent stub/contract only. | R4 | Submit multi-body scenario → stop at encounter → apply supported outcome → resume; recorded events and accepted states replay. No partial-state publication on timeout/cancel; direct requests responsive while scenario running. |
| R6 / 03-A: stellar + basic planetary environment | P1 | Stellar irradiation / bounded evolution model, orbit-derived flux, basic planetary mass/radius/gravity, simple atmosphere pressure and climate energy balance, water phase/inventory. First coupled aggregate step. | R3; R5 runtime | Hold orbit constant and vary luminosity, distance or inventory. Compare analytic/independent cases; view temperature, pressure, water/ice vs age. Test coupling convergence and conservation of relevant inventories. |
| R7 / 03-B: richer coupled evolution | P1 | Interior cooling/tidal heat, outgassing, atmosphere escape, magnetic effects, water/climate/geochemistry interactions as model evidence supports. Long-term clock, aggregate minor events, multiple fidelity modes where justified. | R6 | Reference limiting cases, valid ranges and uncertainty, feedback convergence, timestep refinement and material/energy accounting; compare evolution before/after impact. Measure representative CPU/memory/storage costs before any cloud sizing. |
| R8 / 04-B and 05: integration, branching, assessment | P1 | Full result projection to viewer, checkpoint/resume, bounded simulation lane, six timeline policy, branch/replay and multidimensional assessment; selected astrobiology/geochemistry as evidence permits. | R5–R7 (early branching skeleton after R5) | Six timelines max including original, one active, inactive frozen, no merge; branch from accepted checkpoint, shared history and comparable-age charts. Validate no silent drift, reproducible applicable RNG streams and storage/cost evidence. |
| R9 / Agent + MCP POC | P2 (can begin after R5 in parallel with R6–R8) | Internal Scientific Agent + context manager + validated plan manager; small scientific tool catalog; bounded review/re-plan; optional external MCP adapter, no LLM in calculation path. | Stable R5 contract and selected R2–R4 capabilities; full domain coverage not required | Natural language objective → explicit assumptions → validated plan → scientific outcome. Replay without LLM; invalid plan/missing data denied or clarified; budget enforced; direct calculation remains responsive during inference. |

### Dependency map

```mermaid
flowchart TD
  P["01 platform feasibility accepted in scope"] --> F0["R0 minimal contracts / fixtures"]
  F0 --> F1["R1 test bench + native/container server"]
  F0 --> A["R2 elementary physics"]
  F1 --> A
  A --> B["R3 small multi-body dynamics"]
  B --> C["R4 collision/event/interventions"]
  C --> R["R5 thin scenario runtime"]
  B --> E["R6 stellar / environment"]
  R --> E
  E --> L["R7 coupled evolution"]
  L --> I["R8 integration / assessment / branching"]
  R --> I
  R --> AG["R9 agent + MCP"]
```

R1 viewer can work from fixtures while R2 numerical kernels are designed or tested; connect at the R2 gate. R1 minimal server is required to prove the endpoint; container completion is a desirable R1 sub-gate, not a blocker for native WSL science if a runtime is unavailable. Review R2–R4 before expanding science scope. R5 is an intentionally early integration slice of POC 04; complete POC 04 after POC 03, not a claim of full integration. Likewise, R9 can prove the agent on orbital cases without waiting for all planetary science.

## 4. Scientific capability backlog — implement smallest useful parts first

| Service / module | P0 — immediate | P1 — next useful capability | P2 — later or conditional | Test examples / observable output |
|---|---|---|---|---|
| Mathematical foundation | SI quantities, f64 candidate, vectors, frames/time, finite validation, numerical reference interface | Solver selection, root finding, adaptive control, RNG streams and numerical diagnostics | More advanced integrators/optimizations only when benchmarked | Units/dimensional and transform tests, precision/finite results, convergence |
| Celestial mechanics | Acceleration, two-body and bounded N-body propagation, closest approach, valid interval (R2–R3) | Hybrid analytical/secular propagation with validated switching, longer bounded horizons | Additional regimes/object classes based on product needs | Orbit path overlay, error/invariant plots, near-encounter timing |
| Impact & collision | Candidate/event localization, contact timestamp, minimal parameterized collision response and command effects (R4) | Bounded ejecta/material/thermal deposition, subsequent impacts and planet changes | Detailed fragmentation/atmospheric entry only if justified, not hydrocode | Hit/miss/graze/tunnelling fixtures, event marker, momentum and material balance |
| Stellar evolution | Fixed reference star for fixture; supplied luminosity | Model-specific age/luminosity/radiation and habitable-zone-related flux estimates (R6) | More stages/events and calibrated datasets | Fixed luminosity/distance flux, evolutionary track reference, age/flux graph |
| Planetary geophysics / geology | Mass, radius, surface gravity supplied or calculated for fixture | Interior heat, tidal heat approximation, outgassing and surface inventories (R6–R7) | Coarse spatial evolution if product needs it; no detailed plate tectonics | Gravity analytic cases, thermal cooling / inventory conservation |
| Atmospheric science | Supplied test pressures/temperature, no authoritative evolution | Simple pressure and gas inventory; greenhouse interface; model-specific escape and replenishment (R6–R7) | Additional species and scenario-specific regimes | Pressure/column mass, zero-input limit, conservation, escape trends |
| Climate / thermodynamics | Supplied flux and temperature fixtures | Global energy balance, albedo/greenhouse approximation, feedback coupling (R6) | Regional cells, seasons, greater fidelity if justified | Analytic equilibrium case, sensitivity to luminosity/albedo, converged temperature |
| Hydrology | Supplied water inventory fixture | Water/ice/vapour partition and conservation, evaporation/condensation coupling (R6) | Coarse spatial redistribution as justified | Mass closure and phase boundary, inventory charts |
| Magnetosphere | No implementation at P0 | Model validity and simple contextual stellar/planetary interactions (R7) | Calibrated extensions; not a universal radiation shield | Known limiting regimes, uncertainty, sensitivity |
| Geochemistry | No implementation at P0 | Selected inventories, reactions and chemical energy gradients (R7–R8) | Expanded pathways only after scientific validation | Element/charge conservation where applicable, known limiting cases |
| Astrobiology & scorecard | No implementation at P0 | Derived potential niche indicators with declared inputs/limits (R8) | Alternative biochemical archetypes, discovery atlas | Known vs extrapolated vs hypothetical labels; no abiogenesis probability; multi-dimensional model indices |
| System generation | Hand-authored deterministic fixtures (R0) | Bounded seeded parameter generation and validation | More varied system generation after models proven | Repeat seeds, invalid systems, physical ranges; never mask instability |

For scientific models beyond the orbital POC, identify equations, independent reference/edition, validity range, assumptions and test criteria **before** implementation. The services named above are logical capabilities, not evidence of a scientifically validated solution.

## 5. First test case ladder (R0–R4)

| Case | Direct calculation | Scientific test | What the user sees |
|---|---|---|---|
| T01 static scene | None, supplied state | Correct frame/units and scale transform | Star, planet, moon, camera and selection |
| T02 recorded orbit | Fixture only | Timestamp ordering, interpolation endpoint and valid-until | Smooth orbit; speed / scrub / pause |
| T03 known gravity | Acceleration/force on object | Analytical value and sign/vector behavior | Force vector and calculated result |
| T04 analytic two-body orbit | Bounded trajectory | Compare reference state, period, conservation and convergence | Actual vs reference path; error graph |
| T05 two-body elliptical / inclined | Propagation | Eccentricity, orientation, sampled positions, invalid input | 3D elliptical path and plane |
| T06 small N-body | Mutual interactions | Independent reference, conservation, bounded horizon | Visible perturbation with planet/moon/minor body |
| T07 near encounter / miss | Closest approach | Time/distance relative to high-resolution reference | Closest approach marker |
| T08 swept collision | Event localization | Contact timestamp/position, high speed between-sample crossing; no false event on miss | Asteroid stops at contact; event details |
| T09 intervention sequence | Recalculate four commands | Command preconditions, invalidate obsolete path, event and state consistency | Deflect asteroid, alter planet/moon trajectory, remove body, create comet; effects not guaranteed |
| T10 bounded impact | Impact outcome | Appropriate conservation/accounting under selected model; stop if unsupported | Collision event and supported resulting objects/state |
| T11 server failure / overload | Timeout/cancel/invalid inputs | No leaked worker, stale result or implicit timeline write | Visible error/stale status; no fabricated playback |

Reference comparisons should use time-aligned states rather than visual similarity. Invariants depend on the modeled system and interventions (e.g., do not demand unchanged momentum after an externally imposed impulse). Test playback independently for dropped, out-of-order or invalid segments, authoritative revision change, boundary jumps and buffering.

## 6. Test strategy and gate criteria

Every package has a small checklist with **expected vs observed** results. The following classes of evidence are mandatory where applicable:

| Test layer | Method | Evidence |
|---|---|---|
| Scientific correctness | Analytic, published or independently implemented references; SI, model bounds, invariants, convergence and uncertainty | Fixture IDs, equations/model/source/version, numerical errors, tolerances, accepted/unsupported cases |
| Contract / service | Unit, schema, direct-vs-host integration, event timestamps and status, version/revision handling, capability ID validation | Repeatable tests, request/response logs (no secrets), failure/cleanup records |
| Rendering / animation | Recorded and real segments through same playback interface; camera movement, event timing, timeline scrub, frame timing and discontinuities | User screen/demo; diagnostics; screenshot or trace tied to fixture; manual review not a substitute for numerical tests |
| Runtime / deployment | WSL-native reproduction; container parity when configured; launch/stop, failure recovery, quotas, throughput, mixed-lane p95/p99 responsiveness | Tool/kernel/image/source identities, CPU/RSS and timings, test report/data |
| Scenario integrity (R5+) | Approved plans, time/ordered events, checkpoint/replay, cancel-wins, revision validation, branching | Accepted state history and replay comparison; model/plan version, seed and event identity |
| Agent (R9) | Fixed plan generation test set, malformed/untrusted tool requests, missing data, bounded calls/replans, cost/latency, non-agent replay | Tool trace and validated plan; numerical result is from runtime; no agent authority to publish state |

**Before coding each science work package:** approve test fixtures, supported model regime, absolute/relative and event-time tolerances, convergence rule, applicable conservation bounds, maximum time/steps/body count and work budget. Absolute and relative tolerances must be scale-aware, including near-zero quantities. Set alert/acceptance thresholds from scientific adequacy and benchmark evidence; do not simply reuse the earlier single-orbit thresholds. Propose p50/p95/p99 targets by workload once baseline timings exist, not as unvalidated SLA. Where the device target is applicable, measure FPS/frame-time distributions and memory after a warmup across representative conditions; the prior product 30/60 FPS, <200 ms response, <500 MB and 5 Gyr <10s are **hypotheses**, not accepted guarantees.

**Review gate exit:**
- Every agreed mandatory test passed; failed/blocked/deferred tests explicitly identified with scope and reason. No hidden failures or skipped safety/correctness gates.
- Evidence includes reproducible inputs, environment, source SHA/dirty state, model version, fixture ID, commands, expected/observed results, time/CPU/memory scope, limitations. Keep prior failed runs.
- Test bench exposes a working slice to the user, tied to the same source/evidence; synthetic and real results clearly distinguished.
- No unauthorized installation, cloud, global WSL policy changes, unrelated cleanup or production deployment. No unreviewed changes affecting reference fixtures.
- User and architecture review accept scope before the next package. If scientific requirements fail, remediate that slice; if deployment-only work is blocked, retain WSL control and explicitly defer container qualification.
- No final-stack selection follows from an isolated POC.

## 7. Suggested responsibility and workflow

| Actor | Responsibility |
|---|---|
| Bishwaroop | Approve science requirements, fidelity/compute trade-offs and gates; review test bench scenario behavior; approve environment/third-party model choices, commits and merges when required. |
| Ari (architecture) | Define boundaries, model acceptance criteria, test scenarios and work package brief; review Codex evidence, document accepted/deferred decisions and refine next package. |
| Codex (implementation, after approval) | Inspect existing repo and tools, reuse feasibility work, implement only approved slice, run headless and interactive test workflows, record evidence, prepare handoff and report limitations. |

Suggested repo approach: begin a separate science feasibility branch from the reviewed Linux baseline after confirming live branch/HEAD and user merge preference. Preserve existing POCs and failed evidence. Candidate test harness folder `prototypes/science-test-bench/` and scientific reference fixtures/evidence under existing conventions; validate repository structure before adding new directories. Do not create a second copy of the earlier platform runtime if it can be adapted safely. Keep architecture and decision records separate from disposable prototypes. Exact branch names, dependency choices and commit policy are open.

## 8. Immediate next architecture discussion

Review R0 and R1 scope first: minimal contract data (state, units/frame/epoch, trajectory segment, boundary event, error/validity metadata), fixture schema, service descriptors, test bench layout, WSL/container profile and first reference tests. Then approve a small Codex prompt for **R0/R1 test foundation**, followed by **R2 elementary orbital calculation**. Do not combine all work packages into one implementation prompt. The first integrated working demonstration after R2 is a stronger milestone than dozens of independent unfinished science modules.

This plan does not authorize or perform installation, production implementation, provisioning or repository writes. Preserve Exodus's eventual persistent colony and progression architecture independently of Genesis Mode A scheduling and timeline rules.
