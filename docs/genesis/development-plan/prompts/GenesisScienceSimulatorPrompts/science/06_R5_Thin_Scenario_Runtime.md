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
