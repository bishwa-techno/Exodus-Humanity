# Genesis — Scientific Services Stage-wise Development and Verification Plan
**Version:** 0.2 | **Date:** 31 December 2026 | **Status:** proposed updated plan for review, not a Codex execution prompt  
**Scope:** R0 through R9; retains original incremental gate numbers. Architecture details live in companion documents. Later optional capabilities are not required to close Genesis Mode A.

## 1. Starting point and guiding strategy

The user approved the separation of immediate calculations and scientific simulations, hybrid scientific context, typed hybrid world state, composite/distributed representations, a single scientific chronology initially, adaptive fidelity and bounded workloads, and generalized biological potential assessment. No new scientific solver or R0 implementation has yet been approved. Candidate physical units, exact time/frame, cross-language schema and library selection remain R0 design decisions. Preserve original vision of Exodus and Genesis baseline, with Mode A one detailed planet per timeline, four core interventions and eventual six-timeline application rule.

Do not create one full science service at a time. Deliver thin, independently testable vertical slices, each adding exactly the domain capabilities needed to prove the next milestone. Work packages are review gates, not dates or automatic authorization. Use scientific reference and visual evidence separately. All new models must be approved before implementation: equations/source, physical regimes, assumptions, parameters, supported bounds, error/work acceptance, reference independence.

## 2. PREP closure and R0 preflight

- Repo [Exodus-Humanity](https://github.com/bishwa-techno/Exodus-Humanity); reviewed baseline branch `feasibility/science-prep-r`, commit `173502622fdbd02c74632e3f9a56918bf69a30e2`. Recheck current branch and dirty work, not blind checkout. PREP-R acceptance recommended; all five findings closed in observed tests. Recorded 79 native checks passed, 51 direct Docker checks and 54 delegated native passed, 25 expected command outcomes passed; Ari independently ran 58 Python infrastructure tests. All 59 managed source files matched allowing Git line endings. Full post-commit Windows/WSL/Docker rerun still required.
- [PREP-R handoff](https://github.com/bishwa-techno/Exodus-Humanity/blob/feasibility/science-prep-r/docs/genesis/development-plan/handoffs/PREP_R_Progress_and_Review_2026-12-28.md), [remediation report](https://github.com/bishwa-techno/Exodus-Humanity/blob/feasibility/science-prep-r/docs/genesis/technical-research/PREP_R_Remediation_Report.md), [Kubernetes ADR](https://github.com/bishwa-techno/Exodus-Humanity/blob/feasibility/science-prep-r/docs/genesis/technical-research/PREP_R_Kubernetes_Feasibility_and_ADR.md).
- R0 preflight commands run from agreed clean/identified checkout:

```powershell
.\scripts\feasibility\science\science-doctor.bat --sync
.\scripts\feasibility\science\science-wsl.bat test --suite all
.\scripts\feasibility\science\science-docker.bat test --suite all
```

Confirm current source/artifact identity and export evidence. Older native `user` instance on 5091 was deliberately preserved; use isolated test instances instead of terminating user services. If mandatory baseline fails, stop and request review. WSL default, Docker explicit; Kubernetes optional and currently blocked (Norton Windows TLS interception; node Ready internally, application not tested, cluster removed). Do not change trust or provision AWS. Android deferred. No reinstall of known pinned working tools without justified review. Godot excluded.

## 3. Work packages and dependencies

```mermaid
flowchart TD
  P["PREP-R post-commit verification"] --> R0["R0: contracts and fixtures"]
  R0 --> R1["R1: visual test bench"]
  R0 --> R2["R2: elementary orbit"]
  R1 --> R2
  R2 --> R3["R3: multi-body"]
  R3 --> R4["R4: events and interventions"]
  R4 --> R5["R5: thin scenario runtime"]
  R3 --> R6["R6: stellar + planetary environment"]
  R5 --> R6
  R6 --> R7["R7: richer coupled evolution"]
  R5 --> R8["R8: outcome, branch policy, biological assessment"]
  R7 --> R8
  R5 --> R9["R9: agent and MCP"]
  R2 --> R9
  R8 -. "Separate product review" .-> L["Later: nebula formation, ecology, advanced fields"]
```

R1 recorded-fixture viewer can be built while R2 model planning occurs. R9 prototype may begin after stable R5 contracts and selected R2–R4 models (not all domains required) on separately approved work; do not block R6–R8. Maintain gate order for dependent integration. No automatic transition.

## 4. R0: mathematical and scientific data foundation, phased

The previous [R0 prompt](https://github.com/bishwa-techno/Exodus-Humanity/blob/feasibility/science-prep-r/docs/genesis/development-plan/prompts/GenesisScienceSimulatorPrompts/science/01_R0_Contracts_and_Fixtures.md) remains a historical draft. Update/supplement only after review of the expanded scope below. Complete R0 incrementally rather than producing an all-science implementation prompt.

| Substage | Scope | Practical deliverable | Review/acceptance |
|---|---|---|---|
| R0.1 | Quantities/dimensions/scalars/vector semantic types; entity/system and representation principles; world/context invariants | Foundation decision note; smallest Rust/math implementation and tests after approved design; type/library inventory | Agree SI/typed approach/finite semantics, no silent conversion errors, strong typing, dimensions and point/vector behavior |
| R0.2 | Spatial frames, coordinate origins, relative coordinates, transform contracts | Initial right-handed inertial frame, typed positions/displacements and frame validation | Frame mismatch rejected; translation/round-trip tests; physical vs display scale separate; no unsupported rotating/relativistic dynamics |
| R0.3 | Scientific time, epoch and duration | Exact proposed split integer timestamp, normalization, checked arithmetic and local elapsed-time interface | Fine time increment at long epoch preserved; negatives/overflow/mismatches rejected; JSON integer string interop |
| R0.4 | Entity, typed domain state components, representation and relationship refs, single chronology, snapshot, environment/field/context and capability metadata; minimal calculation/scenario/result/trajectory/event/transfer/budget envelopes | In-memory collection; deterministic exact or synthetic uniform field and context resolution; Rust/Python/.NET codec/loader, bench data adapter contract | Valid IDs/ref integrity, coherent time/frame, explicit/auto/hybrid inputs, no duplicate source or implicit commit, unknown/unsupported/invalid represented; no full world persistence or scenario executor |
| R0.5 | Reference fixture catalog, validation and numerical comparator | Analytic circle/ellipse and known gravity reference values, stellar system fixture; synthetic planet/ocean/atmosphere/ecosystem descriptors, deliberate mismatch, invalid request cases | Independent provenance, exact inputs, model/range, scale-aware comparator detects mismatch, cross-language round trip; no orbital or bio algorithm |
| R0.6 | Integrate PREP launcher/test manifest and regression | Register real contract/schema/fixture tests; include in all applicable profiles, update docs/export handoff | Full headless unit/reference/contract/legacy regression WSL + Docker parity according to profile, no silent skip; R1 visual unavailable as expected |

R0.1 decision note should record user-agreed concepts and engineering choices not yet accepted. Actual codecs/frames/time formats, library dependencies, exact schemas, science thresholds, immutable reference strategy and owner of each canonical property to be approved in appropriate substages; avoid speculative universal base classes. Use proposed directory under approved managed source roots, update PREP source whitelist when adding files/dependencies (including schemas, fixtures and build inputs). Do not accidentally place new tests outside source fingerprints. No R0 scientific solver (not even a production gravity endpoint), persistent registry, scientific workflow executor, model-coupling solver, full fidelity manager, saved game, LLM, cloud or graphical bench.

### R0 acceptance matrix

| Test ID | Expected result |
|---|---|
| F01 | SI quantities/dimension arithmetic, valid conversions; incompatible semantics/units rejected |
| F02 | Finite vector arithmetic, position vs displacement; frame mismatch, invalid size/bounds rejected |
| F03 | Long epoch + short delta preserved, ordering and overflow checked, Rust/Python/.NET JSON round trip |
| F04 | Stable entity/state/representation refs, composite graph relationships, duplicate/missing refs invalid |
| F05 | Snapshot at coherent time; expired/missing state reports explicit error, no stale value pretending current |
| F06 | Explicit/automatic/hybrid fixture resolution, included/excluded sources and dependency IDs; duplicate parent/child mass or duplicate field source rejected |
| F07 | Model descriptors include availability, supported units/frames, regime, model version, fidelity, work and evidence; unavailable science never PASS through stub |
| F08 | Immutable calculation input/result, synthetic proposed transfer balance; no authoritative mutation |
| F09 | Ordered timestamped reference trajectory, valid-until/error; invalid nonmonotonic samples rejected |
| F10 | Synthetic planetary subsystem and material/phase inventory with evidence classification, no bio/ecology result |
| F11 | Independent positive fixtures and deliberate numerical mismatch detected; exact schema/method separately tested |
| F12 | Contract suite directly callable and included in profile-aware all; no zero-check success; prior regressions, actual source/evidence and safe start/stop |

All acceptance fixtures must distinguish implemented calculation, independent reference and synthetic test. Scientific thresholds for R2 and later require explicit approval. Some R0.4 concepts may be descriptor only, not generalized framework (no advanced arrays/meshes, automatic scheduler, persistence). Keep implementation small and reviewable.

## 5. Stage-wise component and science delivery

| Gate | Umbrella / infrastructure | Calculation path | Simulation path | Domain model delivery | User demonstration / acceptance |
|---|---|---|---|---|---|
| R0 | U04–U11 metadata/fixture, required contracts; U13 reference and U14 continuing manifest | C01/02/03/07 contracts only | S01/S04/S05/S11/S13 contracts or synthetic descriptors | D01/D02 fixtures; D03–D12 descriptor provisions as needed | Headless contract positive/negative, same fixtures in Rust/Python/.NET/bench adapter, no fake live |
| R1 | TB-01–08/12 minimum test bench; API fixture adapter; WSL/Docker | C09 recorded/reference data, request/response form | Recorded scenario/event inspection only | No new physical solver | Load star/planet fixture, display axes/scale, play/pause/scrub/valid-until; comparator failure, live readiness, safe stop |
| R2 | Model registry and approved operation, budgets and evidence | C01–08 minimal bounded real API, elementary gravity and propagation | No runtime | D01 central/two-body vacuum | Live scientific trajectory in same bench, analytic reference, finite/invalid cases, convergence and applicable invariants; latency sample |
| R3 | Context relevance, active/background roles/fidelity policy, compact computational views | Small N-body, perturbation, encounter proximity and prediction horizon | Thin capability only | D01 multi-body | Star/3 planets/moon/minor body, independent reference, close approach, error/step/work budgets and visual comparison |
| R4 | Event/transfer contracts expanded, representation policy | Swept encounter, localize event and supported impact proposal | Intervention/event handler capability (not full runtime) | D01 events, D02 impact/scaling/fragment representation | Hit/near miss/grazing/between-sample crossing; four interventions, physically justified mass/momentum/energy budget |
| R5 | U03/U10/U11 runtime, separate lane capacity | Keep direct calls bounded while jobs run | S01/S04–S13 minimum structured plan, job submit/status/result/cancel, exact boundary, propose/accept/replay one scenario | D01/D02 integrated | Scenario at encounter → impact → accepted revision → resume; stale proposal/cancel/timeout rejected, no partial publication, direct lane responsive |
| R6 | Coupled task/field/transfer registration, model validity and simple time boundaries | Bounded flux, gravity, pressure, equilibrium/phase operations if approved | First aggregate climate/atmosphere/water coupled execution | D03 stellar track/flux; D05 bulk; D06 basic pressure; D07 0D and candidate zones; D08 water reservoirs | Variation in star distance/luminosity/composition/inventory; independent limiting cases, conservation and convergence; compare measured time/CPU |
| R7 | More cross-domain coupling, time/fidelity and invalidation policies | Selected bounded thermal, chemistry, radiation/field quantities | Layered/regional/coarse aggregate models, event feedback | D05 thermal/outgassing; D06 selected escape; D07 climate feedback; D08 richer cycles; D09 conditional magnetosphere; D10 selected chemistry | Before/after impact, thermal/atmosphere/water state history; valid regimes, energy/species budgets, bounded iteration, representative load |
| R8 | Integration, scientific assessment and application-level saved timeline policy | Expose validated assessment queries where cheap | Long-term histories; low-frequency deeper astrobiology; branch/replay only in game layer with approved scientific identity/checkpoint support | D11 F0–F2 and conditional F3; D12 assessment-only, no population engine | Compare scientific outcomes at same age, evidence-qualified known vs hypothetical profiles, unknown necessary condition, six timelines max/one active/inactive frozen/no merge (when implemented) |
| R9 | External MCP facade, permission/budget/trace | Same direct typed tools, no agent in execution | S02/S03 internal agent, plan validation/review with context; replay accepted plan without LLM | Existing validated subset only | Natural language → typed bounded plan, invalid/missing info/unsupported blocked, no fake scientific outcome, direct path responsive |
| Later | Separate scope/market/capacity decision | New validated operations | More advanced workers/models | D04 formation, D12 ecology/biology, advanced fluids/geology, speculative abiogenesis | Independent scientific and product review; no automatic promotion |

U/C/S/D IDs refer to matching companion documents. R6–R8 proposed scientific ordering, not promise that all models can be completed in one session. Each domain has specific inputs, equations and tests in [the catalogue](05_Genesis_Scientific_Domain_Service_Architectures_v0.3.md).

## 6. Reusable test platform and launcher progression

Proposed graphical/quantitative addendum: [R0-R final correction handoff](handoffs/R0_R_Final_Correction_and_Verification_2026-12-31.md), section “Proposed R1–R4 graphical and quantitative verification.” It maps the existing stage names to prescribed two-object reference playback and analytic hit/miss/grazing/contact oracles (R1), actual approved elementary gravity/convergence (R2), multiple-contributor context and independent small-N references (R3), and actual encounter/event/intervention correctness (R4). Server results remain authoritative; renderer interpolation is display-only. This is a proposal for Ari/user review, not authorization to implement R1–R4 or to waive the current R0 manual/approval gate.

| Component | Initial gate | Continuing behavior |
|---|---|---|
| TB-01 Graphics viewer | R1 | Existing React/WebGPU + Rust/WASM candidates, selectable bodies, local camera origin, diagnostics; no physics in renderer |
| TB-02 Calculation lab | R1 fixture, R2 live | Typed form/CLI, raw results, model/validity/warnings, actual/reference comparison |
| TB-03 Trajectory player | R1 | Timestamped interpolation only inside valid segment, event stops and replay |
| TB-04 Server deployment | PREP | WSL default, Docker parity, optional K when unblocked; no silent fallback |
| TB-05 Independent scientific reference | R0 | Provenance, analytic/independent implementation and tolerance review |
| TB-06 Fixture catalog | R0 | Celestial and composite systems, invalid cases, import/export |
| TB-07 Contract/API harness | R0 | Typed schemas/codec, model/version/ref validation and cross-language; R1+ API |
| TB-08 Diagnostics/perf/fault | PREP/R0 | Work, payload, timings, CPU/RSS, expected vs actual, cleanup and fault evidence |
| TB-09 Scenario driver | R5 | Structured plan and submit/status/cancel/results, later agent |
| TB-10 State/history inspector | R5/R8 | Accepted revision and events, history and comparable-age branch inspection |
| TB-11 Agent/MCP harness | R5 stub, R9 actual | Capability trace, invalid plan, budgets, replay without agent |
| TB-12 Repeatable runner/evidence | PREP | Every stage updates manifest, actual supported suite/profile, export documentation |

Keep one common launcher under `scripts/feasibility/science/`: doctor/start/status/stop/test/run/logs/visual, optional shortcuts for wsl/container/kubernetes. New services register in manifest, not another manually managed launcher. Pure unit/reference tests offline where possible; integration tests isolated. Use actual available profile and include new required suite in all; unavailable future visual/agent/contract features never reported as passing until implemented. Docker delegation must be explicit; scientific runtime parity on the same tested artifacts when applicable. Kubernetes live blocker not an R0 dependency.

## 7. Performance and fidelity verification roadmap

| Stage | Measure (scope, actual numbers only) |
|---|---|
| R0 | Contract payload and fixture/validation bounds, exact source/evidence |
| R1 | Load/playback/resize, low-level client responsiveness and GPU device evidence; no science accuracy inferred |
| R2 | Direct kernel vs context/API round-trip, sample count/median/tail, CPU/RSS and numerical error |
| R3/R4 | Body count vs pair/model work, active subset and omitted-error policy, close-encounter event time and fragment cap |
| R5 | Mixed lane direct responsiveness while simulation runs, queue/admission/cancel, no result publication on failure |
| R6/R7 | Model/coupling cost, aggregate horizon, cells/species/iteration count, error and convergence, memory/CPU and independent checks |
| R8 | Assessment cost and history cache, branch workload, generative hypotheses uncertainty; no cost extrapolation from smoke |
| R9 | Tool/plan latency and cost separately from scientific work; inference independent fast path |

Prior provisional product targets (30/60 FPS, <200 ms response, ideally <10 s aggregate 5 Gyr, roughly 64 bodies) are hypotheses not acceptance thresholds. Require model-specific accuracy/work budgets and real hardware observations before committing to numbers. Cloud cost, persistence and production scaling deferred; no AWS.

## 8. Open architecture decisions and review checklist

| ID | Decision needed | Gate |
|---|---|---|
| DEC-01 | Unit/quantity type strategy, canonical serialization, scientific library choice, semantics and validation | R0.1 |
| DEC-02 | Inertial frame/coordinate hierarchy and precision, transformations, display projection | R0.2 |
| DEC-03 | Epoch/time scale, integer normalization and year definition, time comparison | R0.3 |
| DEC-04 | Entity/component state ownership, references/schema IDs, snapshots/context modes and minimal graph | R0.4 |
| DEC-05 | Reference fixture sources, comparator, approved scientific tolerance method | R0.5; model-specific at R2+ |
| DEC-06 | Solver/model equations, physical regimes, event accuracy and work cap | R2–R4 preflight |
| DEC-07 | State revision/transition, coupling, job lifecycle and acceptance/replay details | R5+ |
| DEC-08 | Specific stellar datasets, thermal/atmosphere/region/chemical parameterizations and independent references | R6/R7 |
| DEC-09 | Astrobiology evidence rubric, required criteria, profiles/unknowns, persistence/history, optional deeper model budget, game scoring distinction | R8 |
| DEC-10 | Storage, branch persistence, cloud, service topology and cost, security & capacity | After measured workloads; branching as game feature |
| DEC-11 | Agent model/tool schemas, permissions, validation and bounded inference | R9 |

Each accepted gate produces dated report, source/artifact IDs, expected vs observed tests, actual commands/versions, model assumptions, performance/correctness evidence, preserved failures, explicit open risks and next step. No commit/push/merge or production coding without user authorization. The user has requested architecture documentation; this document does not automatically authorize R0 development.

## 9. Reference study plan (candidate tools, not adopted)

R0-R review record (31 December 2026): [execution addendum](R0_R_Execution_Addendum_2026-12-31.md), [acceptance handoff](handoffs/R0_R_Progress_and_Acceptance_2026-12-31.md) and [proposed foundation promotion plan](R0_Foundation_Promotion_Plan.md). These preserve this stage plan and reserve its DEC-06–11 identifiers. R0-R manual/user acceptance and post-commit qualification remain separate gates; the proposal authorizes no promotion or R1/R2 work.

- R2/R3 analytical two-body and independent numerical reference; compare existing legacy fixture without changing its thresholds.
- R4 impact scaling literature and reference test cases; inspect supported regimes.
- R6/R7 evaluate VPLanet for coupled planetary evolution, MESA stellar track data, Climlab energy balance, PHREEQC aqueous geochemistry. Pin data/code and confirm license and applicability, not necessarily runtime dependencies.
- R8 independently review alternative-solvent biochemistry and energy/kinetics profiles; separate known vs hypothetical and missing scientific evidence. Avoid unverified universal abiogenesis formula.
- Later assess field/formation/population models only after product and compute review.

See [domain catalogue](05_Genesis_Scientific_Domain_Service_Architectures_v0.3.md) for source links and domain-specific validation. The implementation prompt will be created or updated after design approval; this plan is deliberately separate from the service architecture documents.
