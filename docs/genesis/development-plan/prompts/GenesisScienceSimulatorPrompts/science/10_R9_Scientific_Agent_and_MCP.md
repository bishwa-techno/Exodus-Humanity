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
