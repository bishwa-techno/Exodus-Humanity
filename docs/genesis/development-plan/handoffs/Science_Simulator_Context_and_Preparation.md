# Genesis Science Simulator - context and preparation handoff

**28 December execution update:** PREP has now run; read [PREP handoff](PREP_Codex_Handoff.md) and its report for current state. This document remains the27December context-loading record. PREP user acceptance and R0 execution remain separate.

Prepared 27 December 2026 (Asia/Calcutta). Source checkpoint: `main`, HEAD `495672c44c6c02ab638d54b38e8352a01919ab5b`, initially clean. The user requested reading/preparing the supplied prompt collection and README and loading their context for subsequent development. This handoff records that preparation; it does not claim execution or acceptance of PREP or any scientific stage.

## Read first and actual repository paths

| Reference | Role |
|---|---|
| [Root guidance](../../../../AGENTS.md) and [README](../../../../README.md) | Current request determines scope; preserve files/evidence and Exodus/Genesis distinction |
| [Genesis product baseline](../../Product_Baseline.md) and [architecture kickoff](../../Architecture_Kickoff.md) | Product boundaries and original POC obligations |
| [Preliminary architecture](../../architecture/Genesis_Architecture_Baseline.md) | Earlier decisions/proposals and provisional targets |
| [Scientific services architecture v0.2](../../architecture/02_Genesis_Scientific_Services_Architecture.md) | Calculation versus Simulation paths, internal Agent, typed domain capabilities, state ownership |
| [Incremental development plan v0.1](../03_Genesis_Science_Incremental_Development_Plan.md) | TB-01 through TB-12, R0-R9, test ladder T01-T11, scientific and visual review gates |
| [Combined prompt collection](../prompts/GenesisScienceSimulatorPrompts/Genesis_Science_Codex_Prompts.md) | Convenient full reference, not one execution task |
| [Prompt README](../prompts/GenesisScienceSimulatorPrompts/science/README.md) | Stage dependencies and review-record template |
| [Common execution contract](../prompts/GenesisScienceSimulatorPrompts/science/00_COMMON_EXECUTION_CONTRACT.md) | Required companion for each subsequently invoked stage |
| [PREP](../prompts/GenesisScienceSimulatorPrompts/science/00_PREP_Environment_and_Launchers.md) | First executable stage: environment and shared launcher foundation |
| [01B report](../../technical-research/01B_Linux_Server_Feasibility_Report.md), [review gate](../../decisions/01B_Linux_Review_Gate.md), [handoff](01B_Codex_Handoff.md) | Tested Linux prerequisites, evidence and open qualifications |
| [Exodus master vision](../../../exodus/Master_Vision.md) | Independent persistent flagship semantics |

The supplied directory already exists at `docs/genesis/development-plan/prompts/GenesisScienceSimulatorPrompts/science/`. Keep that location. The pack's suggested `docs/genesis/development-plan/prompts/science/` and its literal common-contract paths are templates; resolve them to the actual path above during execution. Do not move or duplicate the user's files solely to match suggested locations. The standalone README's relative stage links resolve here. The combined pack embeds those sections; use the standalone directory for navigation because its relative links refer to sibling files there.

Validation: all 13 standalone Markdown files (README, common contract, PREP and R0-R9) are present and each is contained verbatim, after BOM/outer-whitespace normalization, in the combined collection. Architecture v0.2 and incremental plan v0.1 are present. The PDF diagrams are optional reference and were not required for this text-context preparation. Original supplied documents remain unchanged.

## Development directions now in context

- Genesis Mode A is server-authoritative science with local rendering. One detailed target planet per timeline; at most six timelines including original; one active, others frozen; no timeline merging. Keep these application rules out of reusable scientific kernels. Exodus has independent persistent/coexisting-colony semantics.
- Calculation Service: typed, bounded, latency-oriented calls using shared science libraries; no LLM, implicit timeline mutation or numerical-step network/MCP traffic.
- Simulation Service: scenario validation, versioned accepted plans, canonical physical time, coupling, ordered events, revisions and checkpoints. Only the controlled runtime validates/publishes accepted state. The internal Scientific Agent can propose/clarify/review plans; it cannot publish state or invent numerical outcomes. Ordinary execution and replay remain agent-free.
- Scientific domains are logical modules, not mandatory network microservices. Rust kernels, Python independent references, ASP.NET orchestration and existing React/WebGPU/Rust-wgpu visualization are candidates to reuse, not final stack commitments.
- Before implementing new science, review equations/reference sources, assumptions, units/frame/epoch, supported regimes, independent fixtures, scale-aware absolute/relative tolerances, convergence/event criteria and work budgets. Existing one-orbit tolerances are not blanket approval for new models.
- Visual time is separate from physical time. Playback respects valid-until and event/revision boundaries; label fixture, reference and live sources explicitly. Successful rendering is not numerical validation.
- No production implementation, cloud/paid infrastructure, new LLM provider or final persistence/framework choice follows from this pack. No broad tool/WSL/firewall/antivirus changes from a document instruction alone.

## Stage map

| Stage | Work | Prerequisite / stop |
|---|---|---|
| PREP | Verify existing environment; common lifecycle controller, manifest, thin Windows wrappers and equivalent Linux commands; optional container profile | Reviewed scoped 01B baseline, current architecture/plan, agreed working branch; stop for review |
| R0 | Minimal units/frame/time/model contracts, fixture catalog and independent comparator inputs | PREP accepted; review contract/fixture decisions |
| R1 | Reusable Science Test Bench, recorded playback and native service connection | R0 accepted; container parity optional when blocked |
| R2 | First real elementary orbital calculations and live trajectory/reference overlay | R0 criteria plus R1 accepted; model/tolerance preflight before algorithms |
| R3 | Bounded 3D multi-body gravity, perturbations and closest approach | R2 accepted; no unsupported long-horizon claims |
| R4 | Localized events, bounded impact response and four interventions | R3 accepted; review event/model limits |
| R5 | Thin deterministic stateful Simulation Service, plans, time/events, checkpoint/replay and mixed admission lanes | R4 accepted; scripted agent contract/stub only |
| R6 | First approved stellar/planetary environment chain and coupling | R5 accepted plus orbital inputs; independently reviewed models |
| R7 | Separately reviewed richer coupling sub-slices and bounded long-term evolution | R6 accepted; no bulk unapproved model implementation |
| R8 | Integrated authoritative playback, branching and approved assessment | R5 plus relevant accepted R6-R7 scope; Genesis timeline policy |
| R9 | Optional internal agent and external MCP feasibility | May follow R5 on accepted R2-R4 capabilities in a separately approved workstream; live provider/access/cost approval first |

Execute one current stage with the common contract, then stop at its review gate. The prompt collection adds PREP before the plan's R0-R9 sequence. R9 need not wait for all planetary work, but its dependency option does not authorize parallel execution or agents now. No stage is marked accepted by this context-loading exercise.

## Initial PREP work plan, for its scoped execution request

1. Inspect live branch/HEAD/status and owned process state. Use current reviewed main history rather than blindly checking out historical 01B SHA `29e570b`. Suggested separate work branch: `feasibility/science-prep`, to be established when PREP is invoked under the applicable branch policy.
2. Verify the existing dedicated `ExodusFeasibility` WSL2 native-filesystem checkout, pins and prior headless/browser fixtures. Do not reinstall working tools. Reconcile source identity explicitly: the old 01B wrapper rejects a differing base commit, and the historical Linux clone was based on `6c53a5e`. Its present state was not inspected or changed in this documentation turn.
3. Reproduce relevant locked Rust/.NET/Python builds, reference checks and bounded host smoke. Preserve original reference fixtures and historical failed evidence. Browser work must account for the earlier unresolved TypeScript quarantine and isolated visual runtime; do not restore quarantined packages or infer full frontend qualification.
4. Implement one declarative capability/profile manifest and one shared lifecycle controller. Thin commands: science-doctor/start/status/stop/test/visual/run/logs under `scripts/feasibility/science/`, with equivalent Linux commands. The current legacy health/orbit/job fixture is labeled legacy, not advertised as the new scientific services.
5. Keep read-only doctor and installation steps separate. Start returns after readiness; run starts the whole currently implemented set; status verifies source/config/process identity; stop acts only on verified owned processes. Use bounded readiness/cleanup, occupied-port handling, rollback of only newly created components and isolated integration instances. Offline unit tests do not start services; unsupported suites say NOT AVAILABLE.
6. Prove idempotent lifecycle, stale identity, occupied port, startup failure, unit-without-service, isolated integration cleanup and a clearly synthetic registration-extension example. Visual mode may reuse an explicitly labeled existing scene or honestly report unavailable until R1. Do not claim a new bench exists today.
7. Inspect an already authorized container runtime as a separate optional profile. Native WSL first; report container blocked/deferred if unavailable. No runtime installation, privileged configuration, public exposure or cloud from this handoff.
8. Save PREP evidence, stage report, matrix, runbook and handoff; demonstrate stopped-state start/status/test/run/stop and no owned survivors. Stop for acceptance before R0.

## Baseline evidence and open qualifications

The architecture records accepted bounded 01B evidence. Its final Linux suite had 90 PASS, 0 FAIL and one safe skip (concurrency 8); 70 fresh Windows/Linux numerical field comparisons passed. Existing setup: dedicated Ubuntu 24.04.5 LTS x86-64 WSL2, six logical CPUs/~5.79 GiB guest memory, Rust 1.91.1, .NET SDK 10.0.401, Python 3.12.3. These are historical measured facts, not a new runtime inventory or PREP pass.

Retain the earlier qualifications: aggregate cgroup enforcement, forced blocked-stdin-write cancellation, clean-OS/uncached reproduction, real Linux deployment/security/capacity and representative scientific workloads. Client smoke is accepted within scope; Android RN, sustained physical qualification, optional installed PWA, native Apple/release distribution and full browser regression remain deferred/open. None of these is silently reclassified as a failure or pass by this handoff.

## Session boundary

Completed now: read/compare the supplied collection, README, common contract and stage files; load architecture/plan and relevant baseline context; resolve actual paths; save this persistent context and navigation links. No stage code, service launch, environment installation, scientific model selection, Git commit, merge or push was performed. Next executable stage is PREP alone, when requested. Re-read current state and this handoff in future sessions rather than relying on conversation memory.
