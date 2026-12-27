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
