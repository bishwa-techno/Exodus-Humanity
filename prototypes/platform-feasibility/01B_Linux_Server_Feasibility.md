# Prompt 01B — Linux Server Feasibility (WSL 2)

**Project:** Exodus: Humanity / Exoplanet: Genesis — Mode A  
**Date:** 12 December 2026  
**Revision:** 1.0 — execution brief for Codex  
**Starting branch:** `feasibility/01d-ios`  
**Proposed working branch:** `feasibility/01b-linux`

## 1. Objective and authority

Execute a bounded Linux server feasibility study on the existing Windows development computer using WSL 2. Establish reproducible Linux builds, cross-platform numerical consistency, ASP.NET Core-to-Rust worker interoperability, safe process lifecycle, bounded concurrent execution and measurable resource usage. Reuse the existing scientific and host smoke fixtures; this is not production development or the full orbital mechanics POC.

The user has decided to defer Android React Native testing because physical testing is unavailable. Initial client compatibility is accepted within the recorded desktop, Android and Apple-device evidence. Mobile performance qualification, installed PWA, native Apple rendering, signed release distribution, full browser regression and final client selection remain deferred or open as documented. Do not mark unexecuted checks PASS.

The former AWS EC2 instance has been removed to avoid ongoing charges. **No AWS access, provisioning, cloud deployment, paid services or cloud credentials are required or authorized.** WSL is a compatibility and local measurement environment, not proof of cloud economics or production scalability. Preserve the original Exodus flagship vision independently of Genesis's six-timeline and on-demand policies.

## 2. Read first and establish the baseline

Read `AGENTS.md`, root `README.md`, and these repository references before editing:

- `docs/exodus/Master_Vision.md`
- `docs/genesis/Product_Baseline.md`
- `docs/genesis/Architecture_Kickoff.md`
- `docs/genesis/architecture/Genesis_Architecture_Baseline.md`
- `docs/genesis/decisions/00_Technology_Recommendations.md`
- `docs/genesis/technical-research/00_Platform_Feasibility_Report.md` and `00_Test_Matrix.md`
- `docs/genesis/technical-research/01A_Evidence_Index.md` and `01_Feasibility_Coverage_Review.md`
- `docs/genesis/technical-research/01D_Platform_Checkpoint_2026-12-12.md`
- Existing `prototypes/platform-feasibility/README.md`, `science/`, `host/` and `scripts/feasibility/`.

Inspect live branch, HEAD, status and remote branches. Last reviewed iOS remote tip was `7cbd2d090000caea0bce64114b190e25d750818e`; verify rather than assume it is still current. Old handoff local-status statements are historical. Preserve all existing changes and evidence. Create or reuse `feasibility/01b-linux` from the reviewed iOS tip with user authorization; do not reset, clean, overwrite unrelated work, merge into main or push without explicit authorization. If the branch already exists, inspect its ancestry and reconcile safely.

Use a separate clean checkout on the Linux filesystem, e.g. `~/projects/Exodus-Humanity`, for Linux builds. Do not benchmark Cargo/build outputs on `/mnt/d/`. Keep Windows and WSL source revisions identical for comparisons and record commit plus dirty status. Transfer only intended changes via Git or an explicitly reviewed local patch; no secrets or build caches in Git. Leave production `src/` unchanged.

## 3. F01B.01 — Environment inventory and setup gate

From Windows inspect `wsl --status`, `wsl --version`, `wsl --list --verbose`, available disk/memory, and current running distributions. From an existing candidate distro inspect `/etc/os-release`, `uname -a`, `uname -m`, `nproc`, `/proc/meminfo`, `df -h`, `id`, `git --version`, `rustup show`, `rustc -Vv`, `cargo -V`, `python3 --version`, `dotnet --info`, compiler/linker versions, `/sys/fs/cgroup`, process limits and systemd availability. Commands are examples; adapt to installed versions and record failures.

Prefer an existing suitable WSL 2 Ubuntu LTS distro or propose a dedicated Ubuntu LTS distro for isolation. Verify current official Microsoft WSL, Ubuntu, Rust and .NET installation guidance and compatibility with the repository's locked dependencies; record source links and access dates. Do not blindly upgrade the existing WSL distribution. If WSL 1, missing virtualization, unavailable distribution or administrative changes are required, stop at that dependency and provide exact user steps and expected reboot/disk impact. Obtain approval before enabling Windows features, changing WSL global configuration, installing a distro, large downloads, sudo/package changes or accepting new licenses. Never unregister an existing distribution, disable antivirus, alter firewall rules, or overwrite unrelated configuration.

Record installed versions, intended changes, size estimates, license requirements and rollback instructions. Reuse approved tooling. Keep installation scripts idempotent and scoped; avoid unreviewed remote shell scripts and do not bypass TLS/package integrity checks. Use official package sources. Do not embed secrets, passwords, tokens or private paths identifying the user in public evidence.

Setup candidates: Git, native build essentials/linker, CA certificates, Rust toolchain and rustfmt/clippy, Python venv and locked scientific dependencies, .NET SDK matching the host's `global.json` and target framework. Prefer existing experimental pins where compatible; document any unavoidable pin changes and regression impact. Inspect actual lockfiles before selecting commands. No PostgreSQL, RabbitMQ, Redis, Docker, Kubernetes or new framework required. No graphics SDK needed for the headless suite.

## 4. F01B.02 — Clean-checkout reproducibility (S3)

Use the existing `prototypes/platform-feasibility/science` Rust executable, Python reference and tests; use `prototypes/platform-feasibility/host` ASP.NET project and Python harness. Inspect the existing `scripts/feasibility/run.py` for Windows assumptions (paths, executable suffixes, shell, venv and process inspection). Extend or add a portable Linux runner rather than duplicating scientific logic. Example commands, adjusted to actual project manifests and toolchain:

```sh
cargo fmt --check
cargo clippy --locked --all-targets -- -D warnings
cargo test --locked
cargo build --release --locked
python3 -m venv .venv
# Install the actual pinned requirements into this venv after approval.
.venv/bin/python -m pip check
.venv/bin/python -m pytest -q
dotnet build -c Release -p:RestoreLockedMode=true --nologo
```

Keep generated outputs outside tracked source. Record actual commands, working directories, exit codes, durations and relevant sanitized stdout/stderr. Run S1 and S2 in Linux using the actual existing CLI arguments; obtain the correct Rust release binary path without `.exe`. Preserve old Windows evidence. Reproduce a fresh checkout with documented prerequisites; distinguish a clean source checkout from a clean OS and from a cached dependency build. Do not claim either if not done.

## 5. F01B.03 — Numerical equivalence (S4)

Run the existing one-fixed-central-mass orbital fixture at seed 42, 4096 and 8192 steps and its existing SciPy/analytical reference. Preserve the original SI inputs, model, tolerances and convergence assertions. Inspect reference source to establish exact criteria before executing. Compare position, velocity, period, relative energy/angular momentum drift, finite results and repeated outcomes against the reference and a same-source Windows run. If Windows rerun is unavailable, label historical evidence separately and do not assert exact cross-platform reproducibility.

Use explicit absolute/relative tolerances with documented units and scale, not bitwise float equality; predeclare any additional cross-platform tolerances and justify them against the fixture's error budget before measuring. Do not relax failing limits after seeing results. Retain at least five repeated samples per step count if practical; separate numerical results from runtime measurements. Test malformed and invalid input and bounded steps. Report divergence and likely causes as hypotheses unless verified. Do not modify scientific equations solely to obtain a pass. No claim about many-body dynamics, interventions, collisions, long-term stability or 5 Gyr feasibility follows from this fixture.

## 6. F01B.04 — Linux host interoperability and hardening (S5)

Reuse the loopback-only ASP.NET Core host and Rust subprocess fixture. Preserve the original S2 eight checks (health, valid, malformed, invalid, oversized, timeout, post-timeout health, disconnect cleanup) and their semantics. Add bounded disposable tests for Linux-specific cleanup and the previous review's outstanding issues:

- Enforce request limit in **bytes**, including chunked requests, multibyte UTF-8, exactly-at-limit and over-limit cases; reject oversized bodies before starting a worker. Set a finite request deadline. Explicitly document HTTP status behavior.
- Bound stdout and stderr independently in bytes while draining both concurrently; do not buffer arbitrary output or deadlock on pipes. Terminate on quota breach, malformed result, worker crash/nonzero exit or deadline; return a sanitized controlled error. Validate expected response shape and finite values before publishing.
- Use explicit executable path and argument list, no shell interpolation, restricted working directory and an allowlisted worker configuration. Keep timeout/crash/output fixtures controlled by the test harness, not arbitrary client commands. No public API or production security claim.
- Handle cancellation before launch, during stdin/write, while reading output, during execution and near normal exit. Ensure idempotent cleanup and bounded waits; preserve distinct failure reasons. Never publish a successful result after cancellation has won the terminal-state race.
- Validate Linux process-tree cleanup with a controlled fixture that spawns descendants. Choose and document process-group/session or equivalent ownership, verify actual child/grandchild PIDs terminate (including timeout, disconnect and shutdown), avoid killing unrelated processes, and handle PID reuse/races. Do not equate parent exit with subtree cleanup. Record remaining zombies/orphans and limitations of the chosen mechanism.
- Bind only to `127.0.0.1` inside WSL. Verify listener and port ownership before launch/stop; use an available port or configurable test port. No external network binding, public tunnel or firewall change. Windows-to-WSL localhost integration may be tested separately where available; it is not a production transport decision.

Add automated tests for output limits, stderr flood, worker failure, simultaneous completion/cancellation, host shutdown and recovery. Use bounded synthetic fixtures, not unsafe infinite workloads. Test failure recovery by subsequent health and valid request. Document any process-tree guarantee that cannot be proven under WSL. Keep changes scoped to the feasibility host and tests.

## 7. F01B.05 — Bounded concurrency and job lifecycle (S6/S7)

Create a small disposable job harness under `prototypes/platform-feasibility/host` or a clearly isolated sibling directory. Prefer extending the existing host rather than creating a second framework. Do not build production orchestration, authentication, persistence, distributed messaging or a new scientific engine.

Proposed lifecycle: Submitted -> Queued -> Running -> Completed / Failed / TimedOut / Cancelled. CancellationRequested may be represented separately while cleanup completes. Define an atomic terminal-state rule, unique job IDs, queue capacity, max active workers, per-job deadline, queue wait deadline, output cap, retention cap for finished job metadata and shutdown policy. Use an in-memory bounded queue (e.g. Channel) and a fixed concurrency limit. Report overload explicitly (e.g. 429 or 503 with documented semantics); do not silently drop jobs. No automatic retry unless specifically justified and bounded. A submitted job's cancellation policy must be explicit: distinguish the existing synchronous request-disconnect fixture from an accepted asynchronous job that can outlive its submission request and be cancelled via job ID.

Test submission, status, cancellation of queued/running jobs, duplicate cancel, terminal-state immutability, queue overflow, failure isolation, shutdown draining/cancelling, no orphan workers and recovery after failures. No checkpoint publication yet; cancellation is process/job cleanup only, not scientific state rollback. Test bounded retained metadata and ensure terminal jobs eventually evict according to documented policy. No unbounded task creation or unlimited process-per-request pattern.

Run controlled batches at concurrency 1, 2, 4 and 8 where within host CPU/memory capacity; skip or reduce unsafe levels and explain. Compare fixed total job counts at each level, with an identical deterministic bounded workload and both short and longer synthetic fixtures if useful. Separate useful CPU work from sleep/launch overhead. Set an overall run deadline, queue cap and maximum active processes before testing; stop on resource pressure, unexpected orphaning, repeated failures or interference with other workloads. Avoid deliberately exhausting the host. If testing Linux resource caps via cgroups v2 or rlimits, verify enforcement and privileges; no system-wide changes without permission. Distinguish observed usage, application-level caps and OS-enforced limits. Memory or CPU isolation not available under this configuration stays BLOCKED or NOT RUN.

## 8. F01B.06 — Benchmark and cost evidence (S8)

Record CPU model/architecture, logical CPUs available to WSL, memory allocation, distro/kernel, WSL version, filesystem location, build profile, tool versions, workload/seed, concurrency, queue capacity, deadlines, background-load context and timestamp. Use monotonic wall clocks. Warm up, then run at least three bounded comparable batches per supported concurrency where practical. Preserve individual samples, cold start/outliers, and summaries; do not discard inconvenient runs. Use sufficiently sized samples for percentiles or label them exploratory.

Measure separately:

| Metric | Meaning |
|---|---|
| Rust compute time | Time inside numerical workload, excluding spawn and serialization where instrumented |
| Worker round-trip | Spawn + IPC + execution + exit |
| Host startup-to-health | Cold host initialization |
| Queue delay | Admission to worker start |
| Job service time | Worker start through terminal outcome |
| End-to-end latency | Submit to terminal outcome; include p50/p95 and sample count |
| Throughput | Completed jobs per second; report failed/cancelled separately |
| CPU time | User/system CPU seconds for host and workers, with measurement scope |
| Memory | Peak/sampled RSS or PSS with source, units and sampling interval; avoid double counting |
| Idle overhead | Host resources without jobs |
| Payload sizes | Input/output bytes and serialization overhead where measurable |
| Cleanup | Termination latency, surviving owned descendants, retained metadata |

Use `/proc`, `/usr/bin/time -v`, `ps`, or other approved tools; distinguish per-process from aggregate memory and sampled from true peak. Record CPU/memory monitoring limitations and WSL virtual-machine overhead. Compare Windows and WSL only under comparable workload/source and explain environmental differences. Do not extrapolate this tiny orbit to real Genesis workloads or assume a WSL CPU maps directly to an AWS vCPU.

Provide a parameterized future cost model (no live AWS calls or provisioning): CPU-hours = jobs × mean CPU-seconds/job / 3600; capacity estimate from measured workload throughput and chosen utilization headroom; storage = checkpoints × bytes/checkpoint × timelines × experiments, adjusted later for shared history; separate idle capacity, network, storage and operational overhead. Clearly label all example assumptions and unknowns. No dollar estimate is required until representative scientific workloads and cloud pricing are selected. Record which metrics must be remeasured on a future real Linux server.

## 9. Acceptance and review gates

Agree fixture-specific numerical thresholds from existing tests and record proposed new harness limits before running. The following are minimum feasibility gates, not production SLAs:

| Gate | Required evidence |
|---|---|
| Environment | WSL 2 confirmed; versions, prerequisites and approved setup recorded |
| Reproducibility | Clean Linux source checkout; locked builds and S1/S2 run or explicit blocker |
| Numerical | Existing reference, conservation, convergence and repeat checks pass; cross-platform comparison documented |
| Isolation | Invalid/oversized requests, bounded output, crash and timeout handled; host survives |
| Cancellation | Queued/running cancellation and owned process-tree cleanup proven in executed fixtures |
| Concurrency | Active workers and queue never exceed configured caps; overload controlled; terminal outcomes accounted for |
| Shutdown | Owned workers cleaned up; no unrelated processes affected |
| Profiling | Raw samples, environment and measurement scope retained; no invented metrics |
| Scope | No cloud provisioning, production source, full scientific model, or unapproved platform changes |

Every test must be PASS, FAIL, BLOCKED or NOT RUN with expected/observed result, environment, source commit, command, run ID and evidence reference. Record failures before remediation and rerun affected tests. No visual or historical result may substitute for an executed Linux check. If blocked by permissions or unavailable WSL, perform independent documentation/source preparation and label actual execution blocked; do not claim feasibility complete. Request review before expanding scope or selecting the final server architecture.

## 10. Deliverables and repository paths

Use existing directory conventions; adapt filenames only if needed and record changes.

- `docs/genesis/technical-research/01B_Linux_Environment_Setup.md` — inventory, compatibility sources, pinned versions, approved installation/rollback and clean-checkout steps.
- `docs/genesis/technical-research/01B_Linux_Server_Feasibility_Report.md` — executive findings, numerical equivalence, process/queue behavior, performance, WSL limitations, cost model and risks.
- `docs/genesis/technical-research/01B_Test_Matrix.md` — all gates and statuses.
- `docs/genesis/technical-research/evidence/runs/<unique-run-id>/` — manifests, source identity, sanitized command logs, raw numerical/benchmark JSON or CSV, failure and cleanup evidence. Preserve prior snapshots and timing source distinctions. Do not overwrite earlier runs.
- `docs/genesis/decisions/01B_Linux_Review_Gate.md` — evidence-backed recommendations, accepted/deferred/open decisions; update the existing technology register without approving the production stack. Record Android RN deferred by user and AWS removed/deferred, not failed. Preserve historic iOS/Android evidence.
- `docs/genesis/development-plan/handoffs/01B_Codex_Handoff.md` and a dated session checkpoint — exact setup, commands for running and stopping the probes, changed files, test results, blockers, decisions and next actions. Update prompt index if appropriate.
- Portable runners under `scripts/feasibility/`, isolated host/science changes and tests; README with Windows-to-WSL workflow and reproducible commands. Keep venv, build outputs, SDKs, private logs and keys ignored. No large binaries in Git.

Provide one convenient Windows invocation and one Linux invocation for the full server suite, plus individual suite selectors and a safe stop/cleanup method for owned processes. Print paths to results and concise pass/fail counts. Do not include rendering tests in the required Linux headless suite. Do not auto-start WSL services permanently or terminate the user's distribution globally to stop this probe.

## 11. Responsibilities and stop point

Codex: inventory, research, scoped setup after approvals, implementation of disposable probes, automated testing, profiling, evidence and documentation. User: approve system changes/downloads/licenses when needed, provide administrator access if appropriate, resolve environment blockers, inspect results and authorize commits/push. ChatGPT architecture review: review evidence and agree next gates. Do not request credentials in chat or commit them.

At completion, present a concise summary of what was actually run, PASS/FAIL/BLOCKED/NOT RUN counts, key metrics and limitations, changed paths, commands to reproduce, and current branch/commit/dirty state. Stop at the review gate; do not begin Prompt 02 or production implementation automatically.

Next architecture discussion: 02.2 Scientific Simulation Architecture, followed by scientific time/events and authoritative state/contracts. Agree acceptance criteria for the full orbital mechanics/intervention POC before its implementation. Coupled planetary evolution, scientific job/event integration and timeline branching remain later POCs. Client qualification and eventual cloud deployment will be revisited when representative workloads justify them. Preserve Exodus's independent long-term scheduling and colony semantics.
