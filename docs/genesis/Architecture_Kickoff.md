# Genesis Mode A — Architecture and development kickoff
Version 1.0 | 1 December 2026 | Handoff to a new project thread

## Entry point
Read 01_Exodus_Master_Vision.md and 02_Genesis_Mode_A_Baseline.md first. Treat them as the current concept baseline; preserve the flagship separately. Begin architecture discovery and technical feasibility, not production implementation.

## Logical component allocation
| Component | Server | Client |
|---|---|---|
| Stellar system | Generation, evolution | Configuration, visual representation |
| Orbital mechanics | Authoritative trajectories, tides, encounters | Approximate previews, animation |
| Planetary evolution | Coupled scientific models | Visual transitions and overlays |
| Astrobiology | Potential life assessment | Presentation |
| Time and event | Scientific clock, scheduling, commands | Playback clock and controls |
| Graphics | Scientific spatial data if needed | Rust/WebGPU rendering, procedural visuals, camera |
| Assessment | Scores and classifications | Charts and comparisons |
| Persistence | Authoritative saves, six timelines | Cache/preferences |
| Application | Validation, experiment management | UI and interaction |

Server sends versioned scientific states, events, trajectories, coarse maps and seeds, not frames. Client visuals are non-authoritative. Proposed on-demand CPU simulation jobs, no idle evolution in Genesis. Keep logical engines modular without separate microservices initially. Consider API, simulation worker and persistence as deployment boundaries only where justified.

## First architecture discussion
1. Evaluate Rust/wgpu portability across React browser/WASM and native mobile Metal/Vulkan surfaces; compare native React Native integration versus web-first client. Godot excluded. Unity deferred for PC/console. Verify current library versions, licenses, device support and integration requirements.
2. Evaluate scientific runtime (Rust candidate) and reference tools (Python/SciPy/REBOUND). Define supported orbital prediction horizon, hybrid approach and failure/degradation policy. Avoid claiming exact long-term trajectories.
3. Define minimal versioned state/command/event contracts: units, reference frames, scientific timestamps, seeds, model versions, checkpoint lineage, job cancellation and state revisions. Distinguish physical from graphical scales.
4. Estimate server cost per simulated interval/encounter and per active player; define quotas, queueing, cancellation, latency and storage budgets. No always-running player simulation. Evaluate security, ownership and command validation.
5. Establish decision register with accepted, proposed, rejected and unresolved decisions. Keep outputs concise and obtain user approval before production architecture.

## Risk-first POCs (proposed sequence)
- POC 01: client rendering — use prior React/WebGPU POC if available; render procedural planet and orbital scene, camera interaction and overlays; measure sustained frame rate, memory and thermal behavior on representative devices. Prove Rust/WASM and native mobile path rather than assume portability.
- POC 02: orbital mechanics — star, three planets, moon, asteroid/comet; exercise all four user-defined interventions; compare against reference integration, measure conservation error, encounter detection, prediction horizon and CPU cost.
- POC 03: coupled planetary evolution — irradiation, heat, atmosphere, temperature, water/ice and escape; compare reference cases and timestep convergence; document assumptions and supported ranges.
- POC 04: integration — server job advances time, interrupts at collision, emits state/event data; client animates without waiting on every frame. Test cancellation, latency, payload sizes and bounded compute.
- POC 05: branching — six timelines, one active, immutable shared history, reproducibility, comparison and storage measurements.

POCs may be disposable. Acceptance thresholds must be agreed before implementation. No actual benchmarks or compatibility verification yet.

## Production sequence after feasibility
Foundation and contracts → interactive stellar sandbox → coupled planetary evolution → integrated planetary graphics → astrobiology/scoring → complete branching/comparison → productization. Basic saves and branch-aware state introduced early. Each increment must be runnable and inspectable. Codex prompts should be small, gated by tests and handoff notes, with remediation before proceeding. Earlier rough 28–54 full-time-equivalent weeks estimate predates server-client decision and must be revisited; no schedule commitment.

## New-thread starter prompt (copy into a new chat in Exodus: Humanity project)

Hi Ari, let us start the architecture and development workstream for Exoplanet: Genesis Mode A. Read the project references 01_Exodus_Master_Vision.md, 02_Genesis_Mode_A_Baseline.md and 03_Genesis_Architecture_Kickoff.md. Preserve the original Exodus flagship direction and do not reopen agreed Genesis product decisions without a reason. Start with a concise technical feasibility evaluation of the server-authoritative scientific simulation and client-side Rust/WebGPU rendering approach, taking into account my existing React/WebGPU and Python/Ursina POCs. Godot is excluded; Unity is a possible future PC/console client. Identify the key architecture decisions, current technology options, risks and the smallest useful POCs. Distinguish agreed decisions from proposals and verified facts from assumptions. Do not start production coding or generate a large Codex prompt yet. We will approve the architecture and POC acceptance criteria incrementally.
