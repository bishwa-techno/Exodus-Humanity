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
