# Exoplanet: Genesis — staged Codex feasibility prompt collection

**Version 0.1 — 27 December 2026.** Eleven scoped prompts (PREP and R0–R9), plus common execution contract. Review sequentially; no production implementation.


---

# Genesis staged Codex prompts — v0.1

## Use

Copy this directory to `docs/genesis/development-plan/prompts/science/` in your repository. Add the saved **architecture v0.2** and **incremental development plan v0.1** documents at appropriate paths before using the prompts (proposed `docs/genesis/architecture/02_Genesis_Scientific_Services_Architecture.md` and `docs/genesis/development-plan/03_Genesis_Science_Incremental_Development_Plan.md`). Existing repo paths take precedence. The diagram PDF is optional visual reference. No Git writes have been made by Ari.

Read `00_COMMON_EXECUTION_CONTRACT.md` first. Every stage prompt assumes the common rules apply. To execute, give Codex the **single current stage prompt** and instruct it to read the common file plus referenced architecture/plan/handoffs. If copying prompts instead of files, include the common contract and the chosen stage in the same session. Use the combined Markdown as the convenient full reference; do not submit the entire pack as a single task.

| Order | Prompt | Dependency | Review |
|---|---|---|---|
| 0 | [PREP — environment and common launcher foundation](00_PREP_Environment_and_Launchers.md) | Reviewed 01B Linux baseline; user-approved branch; architecture and development-plan drafts available. | Stop after gate; never auto-run next stage. |
| 1 | [R0 — minimal contracts, scientific baseline and fixtures](01_R0_Contracts_and_Fixtures.md) | PREP accepted; native launcher and legacy smoke available. | Stop after gate; never auto-run next stage. |
| 2 | [R1 — reusable Science Test Bench and local deployment](02_R1_Test_Bench_and_Local_Deployment.md) | R0 accepted. PREP native environment working; container optional if blocked. | Stop after gate; never auto-run next stage. |
| 3 | [R2 — elementary orbital physics vertical slice](03_R2_Elementary_Orbital_Calculations.md) | R0 accepted scientific thresholds/contracts; R1 native bench and server. | Stop after gate; never auto-run next stage. |
| 4 | [R3 — bounded 3D multi-body gravitational mechanics](04_R3_Multi_Body_Orbital_Dynamics.md) | R2 accepted. Independent reference and live trajectory viewer available. | Stop after gate; never auto-run next stage. |
| 5 | [R4 — event localization, collision response and four interventions](05_R4_Events_Collisions_and_Interventions.md) | R3 accepted bounded propagation and closest approach. | Stop after gate; never auto-run next stage. |
| 6 | [R5 — deterministic Science Simulation Service slice](06_R5_Thin_Scenario_Runtime.md) | R4 accepted; contracts and scientific operations stable. | Stop after gate; never auto-run next stage. |
| 7 | [R6 — first coupled stellar and planetary environment](07_R6_Stellar_and_Basic_Planetary_Environment.md) | R5 accepted runtime and R3 orbital/flux input availability. R9 exploration may be separate, not required. | Stop after gate; never auto-run next stage. |
| 8 | [R7 — richer scientific coupling and long-term evolution](08_R7_Richer_Coupled_Planetary_Evolution.md) | R6 accepted initial coupled environment and R5 runtime. | Stop after gate; never auto-run next stage. |
| 9 | [R8 — integrated playback, checkpoint branching and assessment](09_R8_Integration_Branching_and_Assessment.md) | R5 accepted; R6–R7 approved relevant models. Early checkpoint/branch skeleton may be assessed after R5 but full stage requires agreed scope. | Stop after gate; never auto-run next stage. |
| 10 | [R9 — internal Scientific Agent and external MCP feasibility](10_R9_Scientific_Agent_and_MCP.md) | R5 accepted typed runtime and R2–R4 stable bounded capabilities. May start after R5 in a separate approved branch; R6–R8 capabilities optional, not required for initial POC. | Stop after gate; never auto-run next stage. |

## Proposed execution order

PREP → R0 → R1 → R2 → R3 → R4 → R5 → R6 → R7 → R8. R9 may prove agent feasibility after R5 on accepted orbital contracts in a separate approved branch, in parallel with later scientific work. R1 container completion is optional when environment unavailable; do not falsely certify it. Start with PREP and accept launcher foundation before R0.

Each stage extends the same launcher manifest, not new ad hoc scripts. By R5, the user can start the available Calculation and Simulation Services together in the background, run unit/reference tests without a service, run integration tests against controlled service instances, open the live bench and safely stop owned processes. From R9, agent/MCP is opt-in. Before new scientific implementation, review the proposed equations and fixture/tolerance gates. No production deployment or final-stack selection is implied.

## Review record template

- Stage, date, source branch/SHA/dirty state, accepted prerequisite commit:
- Scoped acceptance criteria/model/reference:
- Commands / launch profile:
- Passed / failed / blocked / not run (mandatory vs optional):
- Evidence paths / visual demo:
- New capability/manifest entries:
- Known limitations / deferred items:
- User review decision + dependent stage allowed:


---

# Genesis science feasibility — common execution contract (v0.1)

**Project:** Exodus: Humanity / Exoplanet: Genesis Mode A. **Scope:** Feasibility prototypes and test infrastructure only. Execute ONE approved stage at a time, in order unless the dependency map permits parallel work. This is not a production coding plan.

## Context to read before any work

- Root AGENTS.md, README and applicable directory instructions; inspect actual repo tree, current branch/HEAD, status and existing feasibility artifacts. Never discard uncommitted work, reset/clean, merge or push without applicable user authorization. Preserve failed evidence.
- Read the current Genesis Product Baseline, Architecture Kickoff, preliminary architecture baseline, scientific services architecture v0.2 and incremental development plan v0.1. Read the 01B Linux review gate/report/handoff and the prior stage's accepted handoff. Use actual paths; the suggested paths for new documents below are not evidence that the files already exist.
- Reviewed historical Linux baseline: branch `feasibility/01b-linux`, commit `29e570bec4e22c0ed25b690b4ce612ef02abd8bb`. Confirm current repository state and user-approved start branch rather than blindly checking out that SHA. Reuse 00/01A/01D browser/Rust WebGPU proofs and 01B Rust/.NET process fixture and WSL tools. Do not reinterpret smoke tests as production qualification.
- Preserve Exodus flagship separately. Genesis Mode A: one detailed target planet per timeline; max six timelines including original, one active, inactive frozen, no merges. Four interventions: deflect asteroid, alter planet/moon trajectory, remove object, create comet with input position and velocity. Outcomes are calculated, not guaranteed. Android RN deferred; Godot excluded; Unity only future PC/console option. No AWS, paid infrastructure or production implementation.
- Candidate stack (not finalized): Rust scientific kernels, Python independent references, ASP.NET Core orchestration, React/WebGPU and Rust/wgpu/WASM visualization. Use existing locked toolchain and feasibility work; do not silently replace user workflow. No mandatory microservice splitting, DB/broker, LLM provider or cloud choice.

## Rules for the scientific service split

1. **Scientific Calculation Service:** typed, bounded, latency-oriented, no LLM, no implicit scenario-state mutations. It exposes operations using shared scientific domain libraries.
2. **Scientific Simulation Service:** stateful scenario execution, approved plans, events, canonical time, coupling, accepted revisions, checkpoint and cancellation. Internal Scientific Agent capability belongs here; ordinary execution, replay and fast calculations do not require LLM inference. Until R9, use hand-authored plans and scripted agent stubs marked as such.
3. No network or MCP call per numerical step. Visual playback is client-side, separate from physical time; don't fabricate paths past their validity or collide only at frame boundaries. Test bench data source is always explicit (fixture/synthetic, reference, live). Maintain units, frame, epoch, model version, error/validity, diagnostics, budget and provenance at the appropriate contracts.
4. Before implementing scientific algorithms, present proposed models, equations/independent sources, assumptions, supported range, fixtures and numerical/event/work-budget acceptance criteria. If not already approved, stop for the user's review at that preflight gate. Do not silently choose physical fidelity, tolerances or pass thresholds. Use independent analytical/reference implementations; the implementation under test cannot be its own sole oracle. Check invariants only when physically applicable, and record external interventions and source/sink terms.

## Continuing launcher contract (mandatory in every stage)

Keep the single common lifecycle entry point created in PREP. Do not create an unrelated server/GUI launcher set per scientific module. At every stage:

- Update the checked-in **stage/capability manifest and readiness checks** to advertise only components that actually exist and are usable; identify any mock or blocked capability. Register new build tasks, API routes, worker commands, test suites, fixtures, UI views and profiles when applicable. Keep prior scripts usable; adjust README and examples.
- `science-start.bat`, `science-status.bat`, `science-stop.bat`, `science-test.bat`, `science-visual.bat`, `science-run.bat` (proposed names under `scripts/feasibility/science/`; adapt to repo conventions and report exact commands). Provide equivalent Linux commands that reuse the same orchestration logic. The default is WSL-native, local-only, current available service set; container is an explicit optional profile. Start/status/stop and run must be idempotent and use verified owned process/container identity. No global process kills, unrelated container removal, distro shutdown, system/firewall changes or unsolicited updates.
- `start` starts only current implemented services in the background, waits for health, prints endpoints/log locations/manifest and returns. `run` starts the whole current service set plus available bench (or prints headless endpoint if no bench yet). `visual` opens the bench with explicit live/fixture/reference source. `test --suite unit` runs pure offline unit tests; `test --suite integration` or `all` uses a bounded managed test instance where required, by default isolated from a live user instance. Reuse only after verifying identity/config, with explicit attach option. Clean up only processes started by that invocation. Add reference, contract, playback, scenario, performance and agent suites as they exist. Unsupported suites must clearly report NOT AVAILABLE, not PASS.
- Never require the user to manually launch or configure a new component whenever a stage completes. Persistent configuration is local, namespaced, non-secret, not committed if machine-specific. No keys/secrets in logs or manifests. Startup failure is explicit; do not silently switch real service to mock. Rebuild only what is necessary by default; expose a reviewed clean rebuild option.
- At stage end: run from a stopped state via the common commands, verify service readiness, new tests, prior relevant regressions, and the current visual demo if applicable, then demonstrate repeat start/status/stop and no owned survivor. For user demonstration, supply a command to start the entire service background and open the bench; don't leave background processes running unless explicitly requested.

## Execution, evidence and handoff

1. Inspect first; document prerequisites and gaps, propose narrow work plan and scientific acceptance criteria if applicable. Any missing scientific approval, paid dependency, privileged OS/WSL changes, cloud action or ambiguous destructive operation is a stop-and-ask gate. Routine project-local installs and builds may proceed only within the user's execution authorization and applicable repo instructions. Use pinned versions and isolated environments. Record installation instructions separately from day-to-day launchers.
2. Implement the smallest disposable, testable slice, not the final product. Every stage should be independently reviewable. No fake pass, fabricated device observation, undocumented tolerance relaxation, hidden fallback or silent dependency substitution. Preserve original scientific reference fixtures; changes require reason/review.
3. Automated tests: headless unit/reference, schema/contract, API/integration, visual playback and runtime lifecycle as applicable; record manual demo steps separately. Test on native WSL; if container profile is qualified, run relevant parity checks; if unavailable label blocked with reason, don't halt native science unnecessarily. Test negative cases, invalid units/ranges, finite values, error statuses, timeouts/cancellation and state publication where applicable.
4. Evidence: use repository existing evidence/handoff/index conventions; proposed run directory `docs/genesis/technical-research/evidence/runs/<stage>-<UTC-id>/`. Store source SHA/dirty identity, environment/pins, fixtures, assumptions/models, commands, expected/actual, PASS/FAIL/BLOCKED/NOT RUN, tolerances, runtime/CPU/memory/payload scope, logs and reproducibility. Avoid binaries, caches, secrets and huge traces in Git; summarize and retain bounded representative samples. Distinguish numerical correctness and rendered behavior.
5. Deliver dated stage report, test matrix, handoff, updated capability/launcher manifest and README, and state current branch/HEAD and changed files. Include one exact command for user demo, unit test, full relevant regression and safe stop. Record open issues and next stage dependencies; no broad implementation prompt or automatic transition to the next stage.
6. Stop at the review gate. Only accepted mandatory tests allow the next dependent stage; document deferred/blocked items and whether they block the next slice. User/architecture review approves the decision. Do not commit/push/merge unless authorized.


---

# PREP — environment and common launcher foundation

**Status:** draft for user-approved staged execution.  
**Prerequisites:** Reviewed 01B Linux baseline; user-approved branch; architecture and development-plan drafts available.

You are Codex working in the Exodus: Humanity repository. Execute only this stage. Read and apply `docs/genesis/development-plan/prompts/science/00_COMMON_EXECUTION_CONTRACT.md` in full (or the common execution contract supplied with this prompt), the architecture/plan and relevant prior handoff. Inspect live workspace first. Stop if approval or evidence is missing for a mandatory prerequisite.

## Objective

Create a repeatable developer/test environment and a single lifecycle system that can grow as scientific components are added. Do not implement new scientific algorithms or production services.

## Tasks

### A. Environment inventory, setup and repro

- Inspect repository, existing `scripts/feasibility`, `prototypes/platform-feasibility`, Rust/WebGPU browser and WSL scripts, existing local toolchain and pins, current Windows/WSL configuration and owned process state. Identify what is already working and what is not. Do not reinstall working tools.
- Verify native WSL2 Ubuntu environment (prefer the existing dedicated ExodusFeasibility distro), native Linux filesystem clone/mirror, pinned Rust/.NET/Python and required browser/Node tooling. Reproduce existing locked builds, reference and 01B host smoke, using existing wrappers where safe. Record clean/dirty source identity and reconcile explicitly if clones differ; never overwrite user changes.
- Prepare any missing project-local dependencies in approved isolated environments; separate doctor/installation steps from normal launches; no automatic setup/update on every run. If WSL/container runtime, privilege, distribution registration, firewall or broad system changes are needed, report required user action and pause.
- Container feasibility is a separate profile: inspect available authorized runtime (Docker/Podman where already installed/approved); prepare minimal reproducible test image/profile from existing host/worker, non-root where feasible, loopback exposure, explicit mounts/limits, health checks and graceful stop. Confirm native baseline first; if container cannot be qualified, document blocker and keep WSL profile operational. No paid cloud, Docker Desktop requirement or Kubernetes.

### B. Implement reusable command surface

Implement thin Windows batch wrappers plus equivalent Linux CLI commands backed by a single lifecycle controller, following existing repo conventions. Proposed commands from repo root (names may be adapted; document actual names):

| Command | Behavior |
|---|---|
| `scripts\feasibility\science\science-doctor.bat` | Inventory versions, paths, readiness, ports and available profiles; no mutations by default. |
| `science-start.bat [--profile wsl|container] [--rebuild]` | Bring up available API/worker and needed dependencies in background; verify health, output endpoints and log/identity locations. Default WSL; no silent fallback. |
| `science-status.bat [--profile ...]` | Report desired vs running component identities, health, available operations, port and source/build identity. |
| `science-stop.bat [--profile ...]` | Gracefully stop owned processes or named test containers only; bounded cleanup, stale-record handling. |
| `science-test.bat [--suite unit|reference|contract|integration|visual|all]` | Pure unit tests run without server; integration/visual checks start bounded isolated dependencies as needed, verify readiness, then clean up only their own instance. |
| `science-visual.bat [--source fixture|live|reference]` | Start current bench and required services; open browser, explicitly label source. Until R1, reuse existing visual feasibility scene only or report NOT AVAILABLE. |
| `science-run.bat [--profile ...]` | Start complete current implemented service set in background plus bench if available; print URLs and stop command. |
| `science-logs.bat [--component name]` | Locate/view bounded logs for owned run; no secrets. |

The first version may register existing health and orbit smoke, with status `legacy fixture`. Do not claim new services or operation contracts. Use a declarative checked-in profile/manifest for component IDs, dependency order, build commands, start/stop/health, capabilities, suites and visual routes. Separate tracked defaults from machine-local overrides and runtime PID/port/log records. Use explicit per-run IDs, verified source/config identity, tokenized or otherwise authenticated local stop if needed, and process ownership (PID + creation time / exact container name and labels). Detect occupied ports and do not terminate foreign processes. Use a readiness deadline; rollback only components this start created on failure. Allow a user-owned concurrent instance and isolated integration suite without collision. Record exact Windows→WSL interface, paths and commands. Keep UI/runtime build and service startup separable. Do not install a new service manager unless necessary and approved.

### C. Prove commands and extension model
- Add a sample synthetic fixture / temporary test component registration (clearly synthetic) showing how a later stage registers a service, suite and UI route without rewriting wrappers. Remove temporary process and avoid claiming science.
- Test start from stopped state, second start (idempotent), status, health, invalid profile, failed startup, stale identity, occupied port, clean stop, repeated stop, user-instance isolation, unit with no server, integration cleanup, basic recorded scene if available, native/container parity if available. Preserve owned PID evidence; no unrelated cleanup.
- Add a short runbook (setup vs everyday usage). Document how R0–R9 must extend manifest and checks, and how to add a new science capability, test and demo. Record the authorized source sync mechanism and branch policy.

## Acceptance gate

- WSL-native existing 01B-compatible fixture builds and serves a local health/calculation smoke; tests reproducible via common commands.
- Lifecycle commands pass start/status/repeat start/stop/repeat stop, startup failure/port collision and isolated-test cleanup; no unowned process/container termination.
- Unit suite runs headless without starting service; integration suite starts its own verified service when needed. Current visual mode either runs approved existing fixture or reports unavailable honestly.
- Container native parity passed if configured; otherwise explicit blocked/deferred status with steps and no claim of qualification.
- Deliver stable manifest, runbook, actual command list, environment evidence, setup gaps, stage report and handoff. No new science implementation.

In addition to the stage checks, follow the continuing launcher, evidence, regression and handoff requirements in the common contract. Record PASS/FAIL/BLOCKED/NOT RUN; do not hide failures. Stop for user review. No transition to next stage; no commit/push/merge without authorization.

## User-facing verification

From repository root, show the actual equivalent of `science-doctor.bat`, `science-start.bat`, `science-status.bat`, `science-test.bat --suite integration`, `science-run.bat` and `science-stop.bat`. Provide at least one no-service unit test and a live health response. Stop and review.


---

# R0 — minimal contracts, scientific baseline and fixtures

**Status:** draft for user-approved staged execution.  
**Prerequisites:** PREP accepted; native launcher and legacy smoke available.

You are Codex working in the Exodus: Humanity repository. Execute only this stage. Read and apply `docs/genesis/development-plan/prompts/science/00_COMMON_EXECUTION_CONTRACT.md` in full (or the common execution contract supplied with this prompt), the architecture/plan and relevant prior handoff. Inspect live workspace first. Stop if approval or evidence is missing for a mandatory prerequisite.

## Objective

Establish the minimal shared data contracts and independent verification inputs for early orbital POCs, without selecting final schemas/stack or implementing orbital algorithms.

## Tasks

- Inventory existing orbit fixture and API paths. Propose/obtain approval for SI quantities, time representation/epoch, inertial frame convention, reference transforms, precision choice, operation/model IDs and version strategy. Explicitly separate physical from display scale.
- Define typed request/result, capability descriptor, state snapshot, timestamped trajectory segment, valid-until, event candidate, diagnostics/error/unsupported and compute budget semantics. Separate immutable direct input/result from future scenario state revision. Avoid overbuilding future plan/checkpoint schema; record extension points.
- Build smallest schema/codec validation and fixture loader usable by Rust, API, Python reference and test bench; reject ambiguous units/frames, invalid field types, NaN/Inf, negative mass or invalid ranges where applicable, non-increasing time samples, over-budget requests and unsupported model IDs. Contract version check and round-trip tests across languages.
- Prepare versioned fixture catalog: static 3D bodies, recorded analytic circular/elliptical reference trajectories, basic known gravity cases, invalid/error fixtures and deliberately wrong result for comparator. Distinguish synthetic from independently derived references. Include reference provenance, equations, exact inputs and proposed scale-aware tolerances. Agree scientific thresholds before R2.
- Register fixture/schema/contract suites and a discoverable capability/fixture listing in PREP manifest. Maintain legacy smoke as labeled fixture. No requirement to implement final service registry graph, physics, agent or storage.

## Acceptance gate

- Same fixtures load in headless Rust/Python/host and bench adapter (if bench not yet exists, test its data adapter contract); matching units/time/frame and round-trip result.
- Negative cases report expected errors, no silent default/NaN; comparator detects injected mismatch.
- Accepted contract/fixture document and explicit R2 model/tolerance decisions or open-review list. Existing PREP launch/start/stop/regressions work.

In addition to the stage checks, follow the continuing launcher, evidence, regression and handoff requirements in the common contract. Record PASS/FAIL/BLOCKED/NOT RUN; do not hide failures. Stop for user review. No transition to next stage; no commit/push/merge without authorization.

## User-facing verification

Run `science-test.bat --suite contract` and `--suite reference`; show a fixture listing and one positive and negative typed result; start/status/stop via common lifecycle. No visual result is required until R1.


---

# R1 — reusable Science Test Bench and local deployment

**Status:** draft for user-approved staged execution.  
**Prerequisites:** R0 accepted. PREP native environment working; container optional if blocked.

You are Codex working in the Exodus: Humanity repository. Execute only this stage. Read and apply `docs/genesis/development-plan/prompts/science/00_COMMON_EXECUTION_CONTRACT.md` in full (or the common execution contract supplied with this prompt), the architecture/plan and relevant prior handoff. Inspect live workspace first. Stop if approval or evidence is missing for a mandatory prerequisite.

## Objective

Create the user-visible reusable test application and first server connection; use recorded fixtures before real new physics.

## Tasks

- Reuse existing React/WebGPU and Rust/wgpu/WASM visual POCs; choose minimum reusable client host and document limitations. Implement simple 3D star/planet/moon/minor-body markers/spheres, camera orbit/pan/zoom, selection, orbit/trajectory lines, coordinate/physical vs display scale labels and diagnostic panel. No polished assets or final mobile UI.
- Separate playback from graphics: import typed recorded segments, monotonic physical time, play/pause/scrub/speed, valid-until and event markers; clamp playback at boundary; handle dropped/out-of-order/revision-invalid data; camera-relative coordinate approach. Fixtures are clearly labeled and never treated as authoritative science.
- Build parameter/fixture selector, small typed calculation form, result/error/time display and reference overlay/diagnostics. Source modes fixture, reference overlay, live; live failure is explicit, never fallback disguised as live.
- Add minimum Science facade/Calculation Service route(s) for health/capability listing and a small approved typed operation or legacy fixture adapter. Mark legacy calculation as such; no new unreviewed orbital physics. Direct call cannot mutate timeline. Integrate reference runner and evidence reporting.
- Complete native WSL demo and container profile parity if available: same contracts, fixtures, result/status, start/stop and logs. Document native+container profiles, loopback binding, no public network. Add automated fixture playback, schema/API and basic verification tests; manual browser test records actual interaction. If GPU/browser automation unavailable, do not claim checks; offer manual step.
- Extend common manifest with bench build/start/health URL, source mode, relevant suite and backend readiness. `science-run` starts whole available service set and opens UI; `science-visual` fixture works without backend; live requires ready server. No service dependency for pure unit.

## Acceptance gate

- User can run one command, select test fixture, see animated 3D orbit, pause/scrub, see timestamps/diagnostics, reference and live status.
- Synthetic wrong fixture fails comparator; unsupported/malformed live result handled; viewer never extends beyond segment validity. Existing native health and safe stop, optional qualified container parity.
- Record actual rendered observation or NOT RUN; no claims of production mobile FPS. Existing test commands work; `run` and `visual` register only actual components.

In addition to the stage checks, follow the continuing launcher, evidence, regression and handoff requirements in the common contract. Record PASS/FAIL/BLOCKED/NOT RUN; do not hide failures. Stop for user review. No transition to next stage; no commit/push/merge without authorization.

## User-facing verification

Run `science-run.bat`, select T01/T02, play/pause/scrub, switch to live and invoke legacy/approved operation. Run `science-test.bat --suite visual` and `--suite integration`, then `science-stop.bat`. Provide URL and explicit manual demo steps if GPU not available.


---

# R2 — elementary orbital physics vertical slice

**Status:** draft for user-approved staged execution.  
**Prerequisites:** R0 accepted scientific thresholds/contracts; R1 native bench and server.

You are Codex working in the Exodus: Humanity repository. Execute only this stage. Read and apply `docs/genesis/development-plan/prompts/science/00_COMMON_EXECUTION_CONTRACT.md` in full (or the common execution contract supplied with this prompt), the architecture/plan and relevant prior handoff. Inspect live workspace first. Stop if approval or evidence is missing for a mandatory prerequisite.

## Objective

Implement the first actual reusable physical capability and prove server-to-visual trajectory with independent reference.

## Tasks

- Preflight review: Newtonian point-mass two-body/central-force vacuum model under bounded assumptions, supported masses/radii/distances/time and numerical precision. Propose analytic and independent Python reference, integration method comparison (evaluate existing Verlet fixture rather than assume final choice), tolerances for relative/absolute states, period, invariants and convergence. Stop if criteria unapproved.
- Implement Rust domain routines for acceleration, derived orbital quantities where defined and bounded trajectory propagation from initial position/velocity. Distinguish restricted central mass and mutually moving two-body assumptions if supported; state frame/epoch/integration interval, sample timestamps and valid-until, finite/error/unsupported statuses. Reject unsupported collision/near singular cases or stop with invalidity, not a fabricated continuation.
- Register capability IDs/version and expose via direct Calculation Service. Avoid LLM, plan orchestration and implicit scenario writes. Bounded work and request budgets, cancellation where applicable; no HTTP call per substep. Measure actual reference error and server latency separately (direct kernel, IPC, API, client).
- Extend bench T03–T05: gravity vector/result, circular/elliptical/inclined reference path and actual overlay; adjust validated mass/initial-state/interval, request live bounded trajectory; animation uses same contract as fixture mode. Reference source and errors visible.
- Test analytic gravity direction/magnitude, two-body cases, invalid inputs, convergence under refinement, energy/angular momentum where applicable, repeat/platform parity, timeout/budget, stale response handling. Preserve prior tests; compare reference vs computed result at same physical times.
- Register current operations, build, reference fixtures and UI demo in common launch/suite manifest.

## Acceptance gate

- Accepted scientific tests all pass within reviewed limits, with numeric observed errors/reference source and convergence; no unsupported behavior mislabeled as science.
- Live server output replaces recorded fixture in same viewer; displayed trajectory and reference agree within agreed error; explicit diagnostics/validity; visual and numerical evidence separate.
- Direct call remains state-free/agent-free; native integration and compatible prior tests pass. Conditional container parity report. Baseline latency/CPU/RSS measured, not declared production SLA.

In addition to the stage checks, follow the continuing launcher, evidence, regression and handoff requirements in the common contract. Record PASS/FAIL/BLOCKED/NOT RUN; do not hide failures. Stop for user review. No transition to next stage; no commit/push/merge without authorization.

## User-facing verification

Run `science-test.bat --suite reference` then `science-run.bat`; choose circular/elliptical fixtures, change mass or velocity, request real trajectory, compare and animate, inspect error and timing. Stop with common command.


---

# R3 — bounded 3D multi-body gravitational mechanics

**Status:** draft for user-approved staged execution.  
**Prerequisites:** R2 accepted. Independent reference and live trajectory viewer available.

You are Codex working in the Exodus: Humanity repository. Execute only this stage. Read and apply `docs/genesis/development-plan/prompts/science/00_COMMON_EXECUTION_CONTRACT.md` in full (or the common execution contract supplied with this prompt), the architecture/plan and relevant prior handoff. Inspect live workspace first. Stop if approval or evidence is missing for a mandatory prerequisite.

## Objective

Determine feasibility of mutual gravity, perturbations and short-horizon system evolution before collision outcomes or billion-year models.

## Tasks

- Propose supported body counts, mass/distance ranges, time horizon and solver options, including reference integrator, error/energy/momentum/center-of-mass tolerances, cost caps, close approach policy. Evaluate existing reference tooling and REBOUND only as an independently validated candidate if approved. Do not imply exact chaotic long-horizon prediction.
- Implement bounded 3D Newtonian mutual gravitational acceleration and propagation, including star + three planets + moon + minor body kickoff fixture. Explicit model choice for any test-particle approximation or ignored interactions. Compare at least two appropriate approaches or step settings against an independent higher-accuracy reference; select only provisional candidate based on evidence. Return valid segment, confidence/diagnostics, closest-approach data and unsupported/partial status for regime/compute limits. No hidden softening or unstable encounter continuation.
- Tests: symmetric configuration, conservation (where applicable), frame/translation consistency, convergence, known perturbation, near approach vs reference, high-eccentricity cases within range, invalid/finite/budget, cross-platform repeat and load. Measure latency and work vs body count/steps for representative bounded cases; report limitations and prediction horizon.
- Extend live viewer: object IDs/selection, multiple paths, close-approach distance and timestamp marker, reference overlay and model status. Avoid precision jitter from astronomical coordinates; compare actual state vs interpolated rendering.
- Register new direct operations, fixture catalog, and solver/benchmark suite. Maintain R2 operations and regressions; do not add event outcome yet.

## Acceptance gate

- Accepted multi-body test suite compares time-aligned states and invariants under declared assumptions; finite bounded state and error/limit diagnostics, independent reference.
- Live kickoff system displayed, perturbation and closest approach visible, not a scripted animation. No claim of collision resolution or long-term chaotic trajectory.
- Server tests and actual workload profile pass within accepted scope; common lifecycle handles current service set with no agent.

In addition to the stage checks, follow the continuing launcher, evidence, regression and handoff requirements in the common contract. Record PASS/FAIL/BLOCKED/NOT RUN; do not hide failures. Stop for user review. No transition to next stage; no commit/push/merge without authorization.

## User-facing verification

Run current bench, choose star+3 planets+moon+minor-body fixture, compare predicted trajectories and nearest approach. Execute `science-test.bat --suite reference` and relevant benchmark suite documented in manifest; stop.


---

# R4 — event localization, collision response and four interventions

**Status:** draft for user-approved staged execution.  
**Prerequisites:** R3 accepted bounded propagation and closest approach.

You are Codex working in the Exodus: Humanity repository. Execute only this stage. Read and apply `docs/genesis/development-plan/prompts/science/00_COMMON_EXECUTION_CONTRACT.md` in full (or the common execution contract supplied with this prompt), the architecture/plan and relevant prior handoff. Inspect live workspace first. Stop if approval or evidence is missing for a mandatory prerequisite.

## Objective

Prove supported event detection and outcomes across a rendered trajectory without sacrificing timing accuracy or silently inventing physics.

## Tasks

- Preflight choose collision/encounter geometry, event candidate/swept search + localization method, time/distance tolerance, root/refinement policy, supported impact regime and minimal outcome model. Explicit assumptions, energy/momentum/material accounting and unsupported cases. Do not assume complete fragmentation or atmospheric entry physics.
- Implement event candidates within propagation intervals, event localization against high-resolution independent reference, stop at accepted contact or regime boundary before end-of-request; no event for near miss. Handle simultaneous events with deterministic tie rule and bounded search. Treat grazing/high-speed/small-body cases; do not rely on rendered frames. Do not propagate through unresolved collisions.
- Add four typed bounded interventions: deflect asteroid, alter planet/moon trajectory, remove celestial object, create comet using position and velocity. Validate preconditions/limits and reference state. In direct mode return proposed modified input/state, not mutate committed timeline. Account for external momentum/energy/mass injection/removal; apply supported collision outcome through domain routine, explicitly declare approximation and limitations.
- Test hit, miss, graze, swept crossing between samples, initial-overlap/invalid geometry, reference event timing, repeated calls and budgets; all four commands, including deflection/movement that does not cause collision; no forced scripted success. Conservation tests use correct external accounting. Ensure obsolete trajectory invalidation on intervention and visual playback stops exactly at returned event/validity boundary.
- Extend bench intervention panel, prediction path, contact marker/time, pending vs accepted/synthetic outcome, event log and reference comparison. Model unsupported effects visible, not decorative physics.
- Register collision/intervention operations and fixtures, update shared launch and test suites; no stateful simulation runtime yet.

## Acceptance gate

- Agreed event test matrix passes; misses not false positives, crossing detectable within supported model, event localization error within agreed bounds and no post-event path from stale segment.
- All four player powers demonstrate scientifically computed effects with validated parameters, including non-collision outcomes; direct mode no implicit state writes.
- Minimal impact outcome scientifically accounted within model scope or explicitly unsupported; no claims about full geophysical consequences. R2–R3 regressions and lifecycle pass.

In addition to the stage checks, follow the continuing launcher, evidence, regression and handoff requirements in the common contract. Record PASS/FAIL/BLOCKED/NOT RUN; do not hide failures. Stop for user review. No transition to next stage; no commit/push/merge without authorization.

## User-facing verification

Run `science-run.bat`; select hit/miss fixtures; test each intervention, watch validity stop/contact time and event diagnostics; run reference/event suites through `science-test.bat`; stop.


---

# R5 — deterministic Science Simulation Service slice

**Status:** draft for user-approved staged execution.  
**Prerequisites:** R4 accepted; contracts and scientific operations stable.

You are Codex working in the Exodus: Humanity repository. Execute only this stage. Read and apply `docs/genesis/development-plan/prompts/science/00_COMMON_EXECUTION_CONTRACT.md` in full (or the common execution contract supplied with this prompt), the architecture/plan and relevant prior handoff. Inspect live workspace first. Stop if approval or evidence is missing for a mandatory prerequisite.

## Objective

Introduce the stateful second service path with approved execution plan and canonical time using existing physics services. Internal agent contract/stub only; no real LLM.

## Tasks

- Specify minimal scenario manager, validated/versioned hand-authored execution plan, capability/dependency validation, runtime, immutable input views/work packages, proposed state transitions, revision checks and accepted event history. Keep application/timeline policy separate. Plan can include bounded orbital propagation, event stop, supported impact response and resume; no arbitrary unbounded workflow.
- Implement submit/status/result/cancel, explicit work/time/step limits, deterministic event ordering, accepted commit and checkpoint/reload/replay for a small scenario (local disposable store is acceptable). Handle stale revision, duplicate command/idempotency semantics for supported APIs, invalid plans, failed/timeout/unsupported results and cancellation race without publishing unaccepted state. Retain accepted checkpoints on partial result. No production DB/broker selection.
- Separate fast and scenario admission lanes with shared caps/capacity reservation, queues and diagnostics; prove direct operation responsive under bounded scenario load, no starvation. Reuse 01B isolation/cleanup fixtures where appropriate; measure representative mixed load, not extrapolated production capacity.
- Add agent planning interface and scripted stub: accepted known plan, invalid plan and exceptional review event. Runtime must operate entirely without LLM; state publications never by stub. Pause at accepted revision if review needed. Mark stub explicitly. Real agent later R9.
- Extend viewer: scenario editor/submit, status/progress/cancel, canonical physical time, accepted state/events, stop-at-event/apply supported event/resume, checkpoint export and replay. Direct calculation UI remains separate and labeled.
- Extend PREP manifest current service set, scenario workers/admission/health, test data storage namespace, job/fixture suites and UI. `run` launches both direct and scenario paths; no manual extra shell. Agent unavailable/stub status explicit.

## Acceptance gate

- Hand-authored validated plan submits from UI and produces committed states, localized encounter event and supported outcome/resume; headless results match replay/checkpoint within criteria.
- Invalid plan, revision conflict, duplicate/cancel/timeout/crash/overload cases yield bounded truthful statuses and no uncommitted result publication. Controlled cleanup passes.
- Direct service consumes no LLM and remains responsive during bounded simulation queue test; report timings vs agreed test target. State inspector and common launcher demonstrate both paths. No production persistence claim.

In addition to the stage checks, follow the continuing launcher, evidence, regression and handoff requirements in the common contract. Record PASS/FAIL/BLOCKED/NOT RUN; do not hide failures. Stop for user review. No transition to next stage; no commit/push/merge without authorization.

## User-facing verification

Run `science-run.bat`, launch orbital scenario, inspect progress and event, replay checkpoint, cancel a second scenario; issue simultaneous direct request. Run scenario and mixed-lane integration tests via common command; stop.


---

# R6 — first coupled stellar and planetary environment

**Status:** draft for user-approved staged execution.  
**Prerequisites:** R5 accepted runtime and R3 orbital/flux input availability. R9 exploration may be separate, not required.

You are Codex working in the Exodus: Humanity repository. Execute only this stage. Read and apply `docs/genesis/development-plan/prompts/science/00_COMMON_EXECUTION_CONTRACT.md` in full (or the common execution contract supplied with this prompt), the architecture/plan and relevant prior handoff. Inspect live workspace first. Stop if approval or evidence is missing for a mandatory prerequisite.

## Objective

Implement a small scientifically justified chain from stellar irradiation to planet environment, with explicit time/coupling and model validity.

## Tasks

- Before code propose literature/independent reference calculations, simple stellar age/luminosity/radiation model within stated validity, orbital flux definition, mass/radius/gravity, atmospheric column mass/pressure, aggregate energy balance and conserved water inventory/phase partition. Agree supported inputs, equations, parameter ranges, conservation and convergence tolerances. Where a valid joint physical model cannot be justified, return unsupported or narrow scope rather than inventing a coupling.
- Register domain modules as reusable scientific operations and bounded state transitions. Start fixed stellar luminosity then bounded evolutionary changes if approved; use irradiance and orbit-derived flux with averaging method explicitly stated. Basic temperature/pressure/water results use declared assumptions; no universal Earth-like mapping.
- Extend scenario runtime for typed dependency ordering (parallel only independent) and explicit coupling (e.g. iterate climate/atmosphere/water within tolerance/iteration budget; stop/partial on non-convergence). One canonical time and appropriate domain substeps; do not use long aggregate steps for actual orbit integration. Preserve accounted inventories and accepted revisions.
- Reference fixtures: fixed values/analytic limiting cases for gravity/flux/pressure/equilibrium, variation with star distance/luminosity/albedo, no water/zero input and phase boundaries, mass/energy accounting where model defines it, timestep/refinement, convergence, invalid state and upper work bound. Avoid claiming habitability from temperature alone.
- Bench: selected target planet property editor, observed/calc radiation, temperature/pressure/water/ice charts vs age, compare reference and two scenarios, show model validity/uncertainty. No high-end terrain/atmosphere visuals required.
- Register new operations, plans, fixtures, reference suite and dashboard panels in common lifecycle. Direct operations remain bounded, scenario jobs background, no LLM requirement.

## Acceptance gate

- Accepted model equations/reference ranges and independent comparisons pass; flux/pressure/temperature/water trends and inventory closure as appropriate; coupling converges within cap or clearly reports unresolved; invariant/timestep checks and bounded cost recorded.
- Demonstrate variation of distance/luminosity or inventory with real science results and charts, not scripted outcomes. R5 state/replay and prior science regressions pass; complete current services launch with one command.
- Exact full planet/stellar evolution, escape, habitability and long-term capacity remain unproven.

In addition to the stage checks, follow the continuing launcher, evidence, regression and handoff requirements in the common contract. Record PASS/FAIL/BLOCKED/NOT RUN; do not hide failures. Stop for user review. No transition to next stage; no commit/push/merge without authorization.

## User-facing verification

Run `science-run.bat`, choose fixed-orbit planet scenario, vary irradiation or water inventory, inspect real temperature/pressure/water evolution and reference error. Run reference/coupling/scenario tests; stop.


---

# R7 — richer scientific coupling and long-term evolution

**Status:** draft for user-approved staged execution.  
**Prerequisites:** R6 accepted initial coupled environment and R5 runtime.

You are Codex working in the Exodus: Humanity repository. Execute only this stage. Read and apply `docs/genesis/development-plan/prompts/science/00_COMMON_EXECUTION_CONTRACT.md` in full (or the common execution contract supplied with this prompt), the architecture/plan and relevant prior handoff. Inspect live workspace first. Stop if approval or evidence is missing for a mandatory prerequisite.

## Objective

Incrementally extend model coverage and multi-timescale evolution without attempting a research-grade planetary simulator.

## Tasks

- Break this gate into separately reviewable sub-slices: (a) interior cooling/tidal heat and geology/outgassing; (b) atmosphere escape/replenishment plus contextual magnetic/stellar forcing; (c) selected geochemical reaction/inventory and environmental feedback; (d) aggregate long-term evolution, event aggregation and transitions. Before each, propose/approve equations, references, applicability, input/output units and budgets; do not implement unapproved models in bulk. Unsupported phenomena remain explicit. Magnetosphere is not universal protection; CO2 alone is not an energy fuel.
- Extend shared registry with independently testable capabilities; model coupling owns source/sink mass/element/energy flux where applicable. Implement only approved aggregate approximations; no detailed plate tectonics, research-grade CFD, genetics, ecosystems or civilization. Track uncertainty/model version and physical bounds.
- Extend runtime with controlled step adaptation based on model/event limits, time/event handling, aggregate minor impacts only with validated statistical assumptions. Localize significant events, accept checkpoint, interrupt, recalculate affected models and resume. Long chaotic orbital paths are not exact; use validated model regimes/horizon or refuse. Distinguish provisional 100k-year aggregate step from orbital substeps.
- Per sub-slice independent reference fixtures, limiting conditions, budget/finite units, sensitivity, conservation/closure, convergence under refinement, event sampling independence, coupled stress and non-convergence. Test post-impact before/after scenario and supported fallback/partial reporting. Test deterministic/reproducible seed streams and checkpoint resume.
- Bench incremental charts: heat/volcanism/inventory, gas/water/temperature, escape/radiation and selected geochemistry; model assumptions and uncertainty, event log and time scale. Compare state at same age. Preserve prior accepted test sources.
- Record representative CPU/memory/storage/payload, latency under mixed fast/scenario work and compute per simulated interval for tested workload. Do not claim 5Gyr target or cloud/player capacity; calculate only measured scoped work. Keep user-visible command and regression registry current. Stage may end in bounded accepted partial scope if user explicitly approves deferrals.

## Acceptance gate

- Each implemented sub-slice has reviewed independent test matrix and model restrictions; accepted long-term result is reproducible within specified tolerance with coherent events and accounted quantities, or stops honestly.
- Post-impact evolution demonstrates only supported linkages; charts show actual numerical results and uncertainty. Model validity and non-convergence paths tested.
- Parameterized measured workload report, no production/server-cost commitment. R6/R5/earlier regression and full-current-set launch pass. Unimplemented science explicitly cataloged, not claimed complete.

In addition to the stage checks, follow the continuing launcher, evidence, regression and handoff requirements in the common contract. Record PASS/FAIL/BLOCKED/NOT RUN; do not hide failures. Stop for user review. No transition to next stage; no commit/push/merge without authorization.

## User-facing verification

Run `science-run.bat`, choose approved coupled fixture, compare before/after an impact or changed stellar forcing over a bounded timescale; show states, inventory and errors. Execute all applicable reference/scenario/performance suites, stop.


---

# R8 — integrated playback, checkpoint branching and assessment

**Status:** draft for user-approved staged execution.  
**Prerequisites:** R5 accepted; R6–R7 approved relevant models. Early checkpoint/branch skeleton may be assessed after R5 but full stage requires agreed scope.

You are Codex working in the Exodus: Humanity repository. Execute only this stage. Read and apply `docs/genesis/development-plan/prompts/science/00_COMMON_EXECUTION_CONTRACT.md` in full (or the common execution contract supplied with this prompt), the architecture/plan and relevant prior handoff. Inspect live workspace first. Stop if approval or evidence is missing for a mandatory prerequisite.

## Objective

Prove Genesis Mode A policy and server-authoritative evolution/visualization together, including timeline comparison and model-based assessment.

## Tasks

- Confirm exact Genesis timeline rules: six total including original, one active, inactive frozen, nested branch/delete within cap, no merges; compare saved states at comparable ages. Keep as application policy not reusable science engine constraints. Offline viewing of cached data distinct from execution; do not implement Exodus persistent scheduling.
- Implement bounded local prototype persistence for approved state/revision/event cursor, model/plan versions, RNG streams, lineage and shared immutable pre-branch history. Atomic checkpoint/restore/branch selection; test duplicate/concurrent conflicts and deletion without destroying shared history. Same approved inputs/seed/commands replay within declared tolerance, no claimed bitwise identity across platforms. Track actual storage cost/deduplication and evolution cost per branch; no production DB decision.
- Integrate authoritative state/events/trajectory segments to viewer with buffering, interpolation, discontinuities, valid-until and stale revision handling; cancellation/reconnect/on-demand status, unit integration tests, recorded vs live explicitly separated. Visual time independent of scientific time. Benchmark representative mobile/web only when devices authorized/available; Android RN remains deferred.
- Add scorecard and selected Astrobiology Service assessment inputs from supported domains: physical/orbital stability, atmosphere, climate, water/energy/chemistry potential, resilience, uncertainty and limitations. Approve criteria/ranges/weights before implementation. Scorecard is multidimensional game-model indices, not universal Earth-likeness or probability of abiogenesis; label known/extrapolated/hypothetical. No biological simulation beyond baseline.
- Test six including original and reject seventh; only active evolves, inactive unchanged, no merge, branch shared history, nested delete, restore/replay, comparable-age comparison, interrupted execution no uncommitted publication, concurrent cancellation, queue/resource bounds, client stale/reconnect/segment event and science regressions. Provide storage/payload/CPU per tested case; no inferred user capacity.
- Register storage/checkpoint initialization, scenario/branch suites, visual panels in common launcher; no destructive migrations/cleanup and no permanent services unless authorized.

## Acceptance gate

- Test matrix validates Genesis rules and state/lineage/replay, no accidental shared-history loss; same-age comparisons visible, accepted checkpoints validated.
- Integrated live visual state and events agree with server timing, stale data labeled; actual scorecard inputs/limits explicit and supported. Prior calculations and simulations remain independently callable.
- Representative measurements scoped and reviewable, mobile/production qualification deferred where untested. Lifecycle clean start, stop and full current demo pass.

In addition to the stage checks, follow the continuing launcher, evidence, regression and handoff requirements in the common contract. Record PASS/FAIL/BLOCKED/NOT RUN; do not hide failures. Stop for user review. No transition to next stage; no commit/push/merge without authorization.

## User-facing verification

Run `science-run.bat`, execute approved scenario, branch from checkpoint, compare alternate outcomes at same age, show inactive timeline frozen and seventh branch rejected, inspect scorecard and replay. Run branching/integration suites; stop.


---

# R9 — internal Scientific Agent and external MCP feasibility

**Status:** draft for user-approved staged execution.  
**Prerequisites:** R5 accepted typed runtime and R2–R4 stable bounded capabilities. May start after R5 in a separate approved branch; R6–R8 capabilities optional, not required for initial POC.

You are Codex working in the Exodus: Humanity repository. Execute only this stage. Read and apply `docs/genesis/development-plan/prompts/science/00_COMMON_EXECUTION_CONTRACT.md` in full (or the common execution contract supplied with this prompt), the architecture/plan and relevant prior handoff. Inspect live workspace first. Stop if approval or evidence is missing for a mandatory prerequisite.

## Objective

Implement and test optional agentic simulation planning/review while preserving guaranteed agent-free fast calculations and deterministic plan replay.

## Tasks

- Confirm allowed LLM/provider, access, costs, privacy and budget with user before any live inference; if unavailable, complete scripted-agent/plan validator feasibility and mark live LLM/MCP checks not run. No provider assumption, secret exposure, paid cloud or automatic external integrations. Use approved environment variables/secrets outside repo.
- Add internal agent inside Simulation Service (scenario classification, context manager, permitted capability discovery, typed plan proposal, missing-input clarification, exceptional review). Reuse plan manager, validated execution runtime and results; agent may propose bounded operation calls and plans but cannot publish scientific state, bypass validation or invent numeric values. No LLM in fast path, solver loop, routine time/events or accepted-plan replay. Context/request/replan/tool-call/time/token/cost limits and failure path explicit.
- Define minimum stable tool contracts: direct gravity/propagation or encounter query, capability lookup, scenario validate/submit/status/result/cancel/replay; branch/planetary tools only if accepted capabilities exist. For external MCP adapter, validate tool schemas/auth/ownership/admission and expose only approved tools; no unrestricted file/shell or tool execution. External MCP not necessary for the internal agent. Use approved SDK/runtime and document local-only configuration.
- Fixed eval set: simple English orbital investigation, missing mass/velocity prompts clarification, unsupported model/horizon declines or bounded alternative, valid event-triggered replan from accepted state, malformed/untrusted plan/tool input rejected, invented operation and excessive budget blocked, cancellation/timeouts no writes, replay approved plan without LLM. LLM output is not numerical oracle; compare runtime output with headless reference. Record tool trace, plan version, explicit assumptions and bounded costs/time without secrets. Test prompt-injection resistance in untrusted tool results as boundary validation, not absolute security claim.
- Mixed-lane test: direct calls while inference is waiting/long simulation; ensure agent cannot occupy reserved calc capacity or trigger unlimited jobs. Measure actual latency/CPU, not final SLA. Gracefully disable agent without breaking normal science. Provide scripted test mode for repeatable offline regressions.
- Update bench with optional natural-language scenario, validated plan display, plan assumptions/clarification/status/feedback and scientific result provenance; real vs stub clearly marked. Add agent/MCP components to manifest as explicit opt-in profiles with readiness/preflight, never mandatory for direct or standard scenario commands. Include safe stop and local logs.

## Acceptance gate

- Scripted eval passes validation, missing-data, limits, review and replay; live LLM only if approved and actual response evidence captured. External MCP test separately reports pass or blocked.
- Validated plans run numerical services; agent cannot mutate canonical state; non-agent replay results within tolerance. Direct calculation and routine runtime function while agent disabled/waiting; prior regressions retain pass.
- Document exact capability/tool exposure, assumptions, model/provider/cost controls, security limitations and open risks. Common launcher starts whole current non-agent service; optional agent/mcp profile uses same lifecycle. Stop for review, no production agent/autonomous deployment.

In addition to the stage checks, follow the continuing launcher, evidence, regression and handoff requirements in the common contract. Record PASS/FAIL/BLOCKED/NOT RUN; do not hide failures. Stop for user review. No transition to next stage; no commit/push/merge without authorization.

## User-facing verification

Run ordinary `science-run.bat` and direct calc with agent disabled. If approval exists, run documented agent-enabled profile, submit a bounded natural-language orbital scenario, inspect assumptions and accepted plan, re-run without LLM; run scripted/agent/MCP and mixed-lane tests; stop.
