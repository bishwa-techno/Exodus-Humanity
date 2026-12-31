ï»¿# Exodus: Humanity

A game project about space travel, exploration, and terraforming.

Genesis scientific foundation work is now at R0-R hardening and conditional acceptance. See the [foundation and visual inspector runbook](prototypes/science-platform/foundation/README.md), [31 December R0-R acceptance handoff](docs/genesis/development-plan/handoffs/R0_R_Progress_and_Acceptance_2026-12-31.md) and [proposed promotion plan](docs/genesis/development-plan/R0_Foundation_Promotion_Plan.md). Automated qualification and manual review are distinct gates; production science, library migration, R1 graphics and R2 solvers require separate approval. Earlier R0 evidence remains historical.

## Project references

- [Master vision](docs/exodus/Master_Vision.md)
- [Genesis product baseline](docs/genesis/Product_Baseline.md)
- [Genesis architecture kickoff](docs/genesis/Architecture_Kickoff.md)

The reference documents are preserved as supplied. References within them to their original numbered filenames refer to the documents linked above.

## Repository layout

- `docs/exodus/`: flagship vision.
- `docs/genesis/`: product baseline, architecture, scientific models, technical research, decisions, and development plans.
- `docs/future-products/`: future product documentation.
- `prototypes/`: rendering, orbital mechanics, and planetary evolution experiments.
- `src/`: application source code.
- `tests/`: project tests.

Production implementation has not started. Disposable environment and platform probes live under `prototypes/`; they do not select the final technology stack.

## Feasibility handoff

- [PREP-R remediation and review](docs/genesis/development-plan/handoffs/PREP_R_Progress_and_Review_2026-12-28.md): latest native/Docker infrastructure remediation, evidence, environment commands and optional Kubernetes TLS blocker. User acceptance/R0 remain pending.

- [Environment setup](docs/genesis/technical-research/00_Environment_Setup.md)
- [Platform feasibility report](docs/genesis/technical-research/00_Platform_Feasibility_Report.md)
- [Test matrix](docs/genesis/technical-research/00_Test_Matrix.md)
- [Technology recommendations](docs/genesis/decisions/00_Technology_Recommendations.md)
- [Prompt 00 handoff](docs/genesis/development-plan/00_Codex_Handoff.md)
- [Prompt 01A Android build and emulator feasibility](docs/genesis/technical-research/01A_Android_Feasibility_Report.md)
- [Latest 01A handoff](docs/genesis/development-plan/handoffs/01A_Codex_Handoff.md)

- [Architecture feasibility coverage and remaining gates](docs/genesis/technical-research/01_Feasibility_Coverage_Review.md)
- [5 December session checkpoint](docs/genesis/development-plan/handoffs/01A_Session_Checkpoint_2026-12-05.md)
- [Interactive local/Android visual-testing commands](prototypes/platform-feasibility/README.md)

- [01D iOS/iPadOS feasibility report](docs/genesis/technical-research/01D_iOS_Feasibility_Report.md)
- [12 December iOS checkpoint](docs/genesis/development-plan/handoffs/01D_Session_Checkpoint_2026-12-12.md)

- [12 December client compatibility milestone and remaining platform studies](docs/genesis/technical-research/01D_Platform_Checkpoint_2026-12-12.md): initial client smoke complete; Linux/server and deeper qualification remain.

- [27December Linux server feasibility](docs/genesis/technical-research/01B_Linux_Server_Feasibility_Report.md) and [next-session handoff](docs/genesis/development-plan/handoffs/01B_Codex_Handoff.md): boundedWSL proof complete; deployment/production qualification remains open.

- [PREP science launcher foundation](docs/genesis/technical-research/PREP_Environment_and_Launchers_Report.md), [runbook](scripts/feasibility/science/README.md) and [handoff](docs/genesis/development-plan/handoffs/PREP_Codex_Handoff.md): native and optional local Docker PREP execution complete for review; see [Docker qualification](docs/genesis/technical-research/PREP_Docker_Profile_Report.md). R0 not started.
