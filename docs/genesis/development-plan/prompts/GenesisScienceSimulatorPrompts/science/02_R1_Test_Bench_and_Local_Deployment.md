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
