# Exoplanet: Genesis — R0-R Final Review and R1 Session Checkpoint

**Date:** 31 December 2026 (India)  
**Project:** Exodus: Humanity — Exoplanet: Genesis, Mode A  
**Workstream:** 02 — Genesis Architecture  
**Participants:** Bishwaroop Mukherjee and Ari (architecture/review); Codex (implementation and execution)  
**Status:** R0-R technical review passed; formal acceptance pending. R1 architecture discussion next.

## 1. Resume position

The final R0-R correction has been implemented, tested by Codex, pushed and independently reviewed by Ari. The outstanding contributor-reference defect is closed. No further code remediation is recommended on the reviewed evidence. Do not reopen R0 simply to enhance the graphical appearance of the prototype.

**Next session:** Confirm the post-commit qualification and manual acceptance policy, then discuss R1 — Scientific Visualisation and Test Bench Architecture. Agree its architecture and scope before issuing a Codex implementation prompt. R1 has not yet been implemented or authorized for implementation. Any production-intended foundation promotion remains a separate decision.

## 2. Repository baseline and authoritative references

- Repository: [bishwa-techno/Exodus-Humanity](https://github.com/bishwa-techno/Exodus-Humanity)
- Branch: `feasibility/science-r0-r`
- Latest reviewed commit: [`82e9d10576eb0fdca308727b635a4b5521f9d3e5`](https://github.com/bishwa-techno/Exodus-Humanity/commit/82e9d10576eb0fdca308727b635a4b5521f9d3e5), **Acceptance changes**.
- Recheck remote HEAD on resumption. Do not assume the checkpoint revision is still current.

Key documents (paths relative to repository root):

| Document | Path |
|---|---|
| Final technical handoff | [docs/genesis/development-plan/handoffs/R0_R_Final_Correction_and_Verification_2026-12-31.md](https://github.com/bishwa-techno/Exodus-Humanity/blob/82e9d10576eb0fdca308727b635a4b5521f9d3e5/docs/genesis/development-plan/handoffs/R0_R_Final_Correction_and_Verification_2026-12-31.md) |
| Final correction prompt | `docs/genesis/development-plan/prompts/GenesisScienceSimulatorPrompts/science/01B_R0_R_Final_Correction_and_Verification.md` |
| Working decisions | `docs/genesis/decisions/R0_R_Hardening_Decisions.md` |
| Stage plan | `docs/genesis/development-plan/06_Genesis_Science_Stagewise_Development_Plan_v0.2.md` |
| Promotion proposal | `docs/genesis/development-plan/R0_Foundation_Promotion_Plan.md` |
| Historical visual atlas | `docs/genesis/technical-research/visual-reviews/R0_R_Visual_Review_2026-12-31/` (overview HTML/PDF; full atlas HTML) |
| Final corrected-source qualification receipt | `docs/genesis/technical-research/evidence/runs/r0r-final-20261231T175743Z/qualification-receipt.json` |
| Before/after defect evidence | `docs/genesis/technical-research/evidence/runs/r0r-final-before-20261231T174826Z/` |
| Corrected visual verification | `docs/genesis/technical-research/evidence/runs/r0r-final-visual-20261231T180629Z/` |

Preserve the master Exodus vision, Genesis Mode A baseline and scientific service architecture v0.3 documents as the agreed product/architecture context. The earlier plan's historical status wording does not supersede the latest handoff or this review.

## 3. Scientific foundation review outcome

R0R-F01: **CLOSED**. The original defect was unchecked contributor-to-entity ancestry lookups in explicit overlap evaluation and automatic/hybrid sorting. The correction performs early reference membership checks, checked lookups and fallible sort-key preparation. Invalid references yield structured `E_MISSING`, not panic or fabricated zero/default values. Existing deterministic selection, source coverage and effect-accounting rules remain intact.

Ari endorses working decision R0R-DEC04: all supplied contribution descriptors must identify a valid entity in the selected immutable world snapshot, even if excluded or not selected. This is a membership-integrity rule, not a requirement to calculate every supplied contribution. Other validation continues according to the documented selection semantics. Formal owner acceptance remains to be recorded; do not treat the user's request to save this checkpoint as blanket approval of every outstanding gate.

### Verified/reported results

| Evidence | Previous | Final corrected source |
|---|---:|---:|
| WSL all runner checks | 654 | 821 PASS |
| Docker all runner checks | 588 | 703 PASS (609 direct; 94 delegated) |
| Rust tests/doc-tests | 31 | 40 PASS |
| Cross-language corpus inputs | 80 | 105 |
| Canonical report rows | 113 | 125 |
| Node adapter tests | 14 | 15 PASS |
| Current browser checks | — | 40 PASS; 20 captures |
| Targeted mutation scenarios / entry-path operations | — | 12 / 36 |
| Observed panic terminations | 18 | 0 |

Codex's mandatory WSL and Docker runs reported no failed, skipped or blocked required checks. These are runner counts, not unique independent scientific assertions. The original eight v1 fixtures, 41 v2 effect cases and 80 corpus inputs/expectations are preserved. The added S10 fixture contains 12 negative cases; 25 new corpus inputs and nine direct Rust test functions extend coverage.

Ari independently checked the 218 managed files against the qualification receipt: 170 raw SHA-256 matches, 47 line-ending-equivalent matches, and one intentionally invalid UTF-8 fixture whose generated bytes matched both recorded SHA-256 and Git blob SHA-1 (connector transformed the returned invalid bytes). Independently reran Python structural validation (105/105 expected outcomes, 53 valid/52 rejected, scientific status NOT_EVALUATED for valid transport), verified generation of 105 corpus inputs, both schemas and the S10 fixture, verified 90 historical file hashes, and ran Node adapter tests (15/15 against the recorded final canonical report). Rust compilation, WSL and Docker were not independently executed by Ari; their results were reviewed from committed receipts/logs. Browser runs were also evidence review rather than a fresh Ari browser execution.

### Scientific and visual boundaries

- R0 remains a hardened prototype of data, contracts, mathematical invariants, frames, exact time, composite systems and scientific-context descriptor accounting. It does not execute live physics, publish authoritative evolved world state or prove model fidelity.
- Rust is canonical scientific semantic authority; Python/.NET are independent structural readers. Harness PASS for expected rejection does not imply accepted scientific input. Unknown is not zero.
- Codex documented user manual observations: IDs fairly readable (prototype sizing caveat); root/camera views understandable; play/pause/step work; no observed console errors. No user validation of numerical correctness is inferred. Other individual V01–V07 observations are not fully confirmed.
- User specifically needs meaningful graphical context (moving/intercepting objects) to understand scientific behaviour. R0's recorded playback is not a real physics solver. The R1–R4 requirements in the final handoff are proposed planning requirements, not implementation authorization.

## 4. Remaining acceptance gates — no new coding prompt required

### A. Post-commit qualification (pending)

The corrected full-suite receipts were captured on dirty source ID `67380e36af2563f61c78e3366e55805ad05bf50c9132dcafe68b132edd7d1525`, with base commit `175a7920a107ed91c6130e881756869745365fc9`. The newer pushed commit is `82e9d105...`. Although content comparison corroborates the tested implementation, the existing qualification policy includes commit/source identity. The final pushed HEAD lacks separately verified post-commit full-suite receipts at this checkpoint.

Codex/user should run, from an identified up-to-date checkout (PowerShell):

```powershell
 git status --short --branch
 git rev-parse HEAD
 .\scripts\feasibility\science\science-doctor.bat --sync
 .\scripts\feasibility\science\science-wsl.bat test --suite all
 .\scripts\feasibility\science\science-docker.bat test --suite all
```

Record actual HEAD, source identity, profile counts and exits plus evidence paths. If current HEAD differs, review intervening changes. Do not reset/clean, overwrite native changes, terminate user services or incur new cloud costs. If no executable source changes are needed, this is qualification/documentation only. No need for another remediation prompt unless a new defect or blocker appears.

### B. Manual acceptance (pending owner decision)

Ari recommends accepting automated evidence for remaining deterministic display checks and using the user's reported manual observations for usability acceptance, as an explicit clarification of the original V01–V07 policy. The owner should approve or request specific remaining manual checks. Do not silently declare blanket manual PASS. Do not ask the owner to infer mathematical accuracy by watching dots.

On satisfactory completion of both gates and owner approval, record final R0-R acceptance. Architectural discussion of R1 can proceed in parallel, but do not begin dependent implementation prematurely.

## 5. R1 agenda — proposed components and decisions

Goal: a reusable engineering test bench for all future scientific domain services, not the final game graphics or a solver embedded in the renderer.

Proposed components for discussion (not yet agreed package or deployment boundaries):

1. **Scientific Scenario Editor**: load, inspect and configure bounded reference scenarios, initial object states, environment/context and scientific time.
2. **Scientific Calculation Test Harness**: dispatch approved operations when available; compare server responses with independent reference data and tolerances. In R1 use recorded/prescribed references and adapter contracts, not live orbital/collision kernels.
3. **Graphics and Animation Engine**: objects, trails, physical-scale vs display-scale markers, vectors, field overlays and meaningful time controls; overview/local zoom and tracked objects. Consider Rust/WebGPU, React/WebGPU POC, existing Canvas inspector and practical fallback strategy. Select the least costly test-bench implementation that supports later needs without predetermining final game UI.
4. **Scientific Diagnostics and Analysis Console**: raw data, IDs, units and frame provenance, expected vs actual state plots, error diagnostics, later calculation latency/conservation/event measures. Separate numerical verification and visual evidence.

Decisions to discuss before preparing the R1 prompt:

- Which components extend the existing inspector versus new isolated modules? What should later be promoted, and when? The root production Cargo workspace and proposed promotion destinations are not yet approved.
- Define stable scenario/reference/result interfaces, scientific-vs-display clocks and immutable data flow. Reference or server results remain authoritative; client interpolation is display-only, never scientific truth. No LLM in fast calculation lane.
- Define an independent reference scenario catalogue and repeatable machine-verifiable artefacts: input, output/reference, timestamp, tolerances, provenance, diagnostics and playback report. Support automated unit, adapter, visual and integration tests through PREP launchers and isolated instances.
- Agree R1 implementation scope, renderer/technology choice, test bench UX, visual acceptance procedure and development sequence. WSL/Docker qualification remains mandatory; Kubernetes remains optional feasibility, not a new gate. Android native deferred; iOS feasibility completed with its documented limitations; no AWS instance currently maintained.
- Decide whether to create a separate production-intended foundation promotion stage before R1/R2 or continue incremental prototype verification. No production migration without separate approval.

### R1–R4 graphical verification progression

| Stage | Scope |
|---|---|
| R1 | Reference playback, relative motion, hit/miss/grazing and between-sample encounter truth; circle/ellipse playback; quantitative overlays and controls. |
| R2 | Actual elementary gravitational/orbit integration, independent orbit references, convergence, position/velocity errors and applicable conservation measures. |
| R3 | Multiple gravitational contributors and environmental context; per-source/net vectors, active vs prescribed states, coverage, duplicate avoidance, small-N references and performance. |
| R4 | Actual event detection, first contact, closest approach, grazing/miss/high-speed crossings, event-time tolerances and step refinement. Collision response/fragmentation not implied. |

R1 reference example: asteroid A at (-1000, y, 0) m moving at +100 m/s; target B at origin; summed physical radii 100 m. Direct crossing y=0: first contact 9 s and unconstrained closest approach 10 s. Near miss y=150 m: min separation 150 m at 10 s, no contact. Grazing y=100 m: tangency 10 s. Moving B at +20 m/s: first contact 11.25 s, closest approach 12.5 s. At samples 8 s and 12 s both endpoints are outside the contact radius, yet the reference event occurs at 9 s. R1 displays these independent analytical oracles, not a newly created collision model; live scientific event calculation belongs to R4. Show expected and actual/reference/display samples separately and distinguish unconstrained reference motion after first contact from physical collision response.

Future domains need appropriate field maps, time histories, budgets and uncertainty, rather than only rigid-body graphics. The platform must support long-term scientific simulation and immediate scientific calculation without conflating them.

## 6. Carry-forward architecture constraints

- Preserve Exodus flagship vision and Genesis Mode A baseline; mobile/tablet-first product, server-authoritative science, client-side rendering. Godot excluded; Unity only possible future PC/console option.
- Umbrella Scientific Service coordinates domains and scenarios. Fast deterministic bounded calculation path is separate from longer-running scientific scenario simulation; future LLM agent/tool orchestration and MCP are designed for the simulation lane, not per-tick numerical computation. Agent/MCP implementation deferred.
- Typed hybrid representation includes singular entities, composite systems, grids/fields later, immutable scoped world-state references, units/time/frames, explicit + automatic environmental context. One scientific timeline initially, with future branching provisions; game persistence and branch caps separate from math.
- Adaptive fidelity, event-driven scheduling and bounded workloads are essential to avoid updating every object every global time step. Non-Earth-centric astrobiology considers compatible chemistry/solvents/energy sources, planetary stability and initiation conditions; future detailed low-frequency models.
- Retain PREP loaders, tests and reproducibility; WSL Linux and containerized development, no active EC2 spending. Kubernetes optional feasibility; revisit when justified. Prototype is not production-ready.

## 7. Resume instruction

Start next session with: **“Resume Genesis R1 architecture from the R0-R final review checkpoint. Verify the final acceptance gates and discuss the reusable scientific visual test bench before preparing a Codex implementation prompt.”**

Do not repeat broad platform or R0 remediation work unless new evidence requires it. Keep decisions, assumptions, proposals and executed verification distinct. No repo changes were made by Ari while creating this checkpoint.
