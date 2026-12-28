# Exoplanet: Genesis — Mode A | Architecture session checkpoint
**Date:** 28 December 2026  
**Resume at:** R0.1 discussion, before R0 development.

## Current baseline
- Repository: https://github.com/bishwa-techno/Exodus-Humanity
- PREP-R branch: `feasibility/science-prep-r`; reviewed commit `173502622fdbd02c74632e3f9a56918bf69a30e2`.
- PREP-R Gate A: acceptance recommended; final post-commit baseline qualification still to be run at R0 session preflight. All five remediation findings addressed: suite registry/zero-check guard, source synchronization, pending lifecycle recovery, doctor validation, evidence export/reaping.
- Recorded final WSL: 79 PASS; Docker: 51 direct checks + 54 explicitly delegated native checks PASS; 25 command outcomes PASS. Ari independently reran 58 Python infrastructure tests successfully; all 59 recorded managed files match the pushed source allowing line-ending normalization. Full Windows/WSL/Rust/.NET/Docker runtime not independently rerun by Ari. Recorded full qualification predates final commit.
- Kubernetes Gate B: optional, deferred/nonblocking. kind 0.33.0, Kubernetes 1.36.4 single node Ready internally; Windows kubectl blocked by Norton TLS interception. No application deployment/parity tests. Test cluster removed. Do not bypass certificate verification or change security settings without approval. Keep adapter and manifests; revisit R1 or when several services require deployment.
- Android RN deferred. No AWS or paid infrastructure. WSL remains default, Docker available, Kubernetes optional. Godot excluded, Unity future PC/console only. Legacy orbital worker is a labelled fixture, not production scientific service.
- No additional infrastructure development stage recommended.

## Before starting R0 implementation
User explicitly wishes to discuss R0.1 first. Do not initiate coding yet.
1. Discuss scientific data representation and mathematical foundation: quantities/units/dimensions, precision, vectors, domain identities, immutable inputs/results, physical vs display values.
2. Discuss connected decisions on reference frames, epoch/time representation, contracts/capability descriptors and scientific verification as needed. SI, right-handed Cartesian and f64 are proposals, not yet accepted. Record agreed choices separately from open assumptions, with user approval before algorithm work.
3. Before coding, verify accepted PREP-R commit through the final baseline commands:
   ```powershell
   .\scripts\feasibility\science\science-doctor.bat --sync
   .\scripts\feasibility\science\science-wsl.bat test --suite all
   .\scripts\feasibility\science\science-docker.bat test --suite all
   ```
   Preserve the older native user instance on 5091 if still present; use isolated tests. Confirm actual source ID and evidence.
4. Once discussion and baseline gate are accepted, execute the existing R0 prompt only. R0 defines typed contracts, cross-language fixture/schema validation, independent reference fixtures and comparator; no new physical solver, graphics bench (R1), scenario runtime, agent/MCP or cloud.

## References
- [PREP-R progress handoff](https://github.com/bishwa-techno/Exodus-Humanity/blob/feasibility/science-prep-r/docs/genesis/development-plan/handoffs/PREP_R_Progress_and_Review_2026-12-28.md)
- [Remediation report](https://github.com/bishwa-techno/Exodus-Humanity/blob/feasibility/science-prep-r/docs/genesis/technical-research/PREP_R_Remediation_Report.md)
- [Kubernetes ADR](https://github.com/bishwa-techno/Exodus-Humanity/blob/feasibility/science-prep-r/docs/genesis/technical-research/PREP_R_Kubernetes_Feasibility_and_ADR.md)
- [R0 prompt](https://github.com/bishwa-techno/Exodus-Humanity/blob/feasibility/science-prep-r/docs/genesis/development-plan/prompts/GenesisScienceSimulatorPrompts/science/01_R0_Contracts_and_Fixtures.md)

Keep the original Exodus flagship vision intact. Scientific Calculation Service is latency-oriented and agent-free, Scientific Simulation Service owns scenario orchestration and the future internal agent; shared domain libraries remain co-located where appropriate. No network/MCP call per numerical step. No repository changes made by Ari during the review or checkpoint.
