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
