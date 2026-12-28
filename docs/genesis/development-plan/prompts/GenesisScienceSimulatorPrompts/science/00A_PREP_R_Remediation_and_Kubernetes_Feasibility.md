# PREP-R — remediation, final PREP acceptance and local Kubernetes feasibility

**Project:** Exodus: Humanity / Exoplanet: Genesis — Mode A  
**Date:** 2026-12-28  
**Stage:** PREP-R (between PREP and R0)  
**Status:** Codex execution prompt for user-approved work; not production architecture approval.  
**Repository:** https://github.com/bishwa-techno/Exodus-Humanity.git  
**Reviewed starting branch:** `feasibility/science-prep`  
**Reviewed commit:** `6869bf200e81b1904f46de48a50cb0a8d6f00c06`  
**Suggested working branch:** `feasibility/science-prep-r` from the user's accepted PREP head. Confirm before switching; do not discard work.  
**Suggested repository location:** `docs/genesis/development-plan/prompts/GenesisScienceSimulatorPrompts/science/00A_PREP_R_Remediation_and_Kubernetes_Feasibility.md`

## 1. Instructions to Codex

Execute only PREP-R. The objective is to close the infrastructure defects identified in Ari's PREP review, retain the working native and Docker profiles, and evaluate a third explicit local Kubernetes profile suitable for eventual scientific service deployment. Do not begin R0 or implement scientific domain algorithms.

Read and follow root and applicable AGENTS.md, the actual repository tree, and the existing common execution contract at `docs/genesis/development-plan/prompts/GenesisScienceSimulatorPrompts/science/00_COMMON_EXECUTION_CONTRACT.md`. Read the PREP prompt, scientific services architecture, incremental development plan, PREP handoff, test matrix, launcher README and 01B accepted Linux evidence. Resolve actual paths in the live repository. Review `01_R0_Contracts_and_Fixtures.md` only for future extensibility requirements; do not execute it.

Before editing: record current branch, HEAD, dirty state, live instance inventory and available tools. Confirm the user-approved starting point; do not reset, clean, overwrite uncommitted work, merge or push without explicit authorization. Preserve historical evidence, including failures. Work on a small, reviewable patch series.

### Non-negotiable scope and constraints

- Preserve Exodus flagship direction and Genesis Mode A baseline. Godot excluded; Unity only a potential future PC/console option. Existing Android React Native work remains deferred.
- Existing scientific architecture: fast typed Calculation Service has no LLM and no implicit timeline mutation; longer-running Simulation Service owns scenario orchestration, time, accepted revisions and future scientific agent. Domain capabilities may be libraries or services. Do not force every domain, numerical kernel or integration step across a network.
- No AWS, paid cloud resources, public exposure, production Kubernetes cluster, database, message broker, service mesh, LLM integration, MCP server, new physics, new scientific contract or R1 graphics test bench.
- Keep the existing 01B host and Rust calculation worker intact as **legacy feasibility fixtures**. No changes to equations, reference data, tolerances or physical assumptions to make tests pass.
- Reuse the pinned existing Rust/.NET/Python stack, WSL distro, Windows launcher and container image construction. No unsolicited global upgrades, system changes, privileged installs, firewall changes, global process kills, Docker pruning or destructive resets. Routine isolated project-local tooling may proceed within user authorization; request approval for elevated installation, Docker Desktop settings changes, substantial downloads/resource changes or a new WSL distro.
- Run bounded tests; do not interrupt unrelated user services. Do not leave test workloads or a newly created cluster running after the qualification unless the user explicitly requests it.
- Fail closed. Report PASS / FAIL / BLOCKED / NOT RUN / NOT AVAILABLE honestly. Expected negative-test success is not evidence that an unavailable feature is implemented. Do not fall back to a different runtime or synthetic science without explicit user selection.

## 2. Baseline evidence and known gaps

The reviewed PREP branch records 43 passing native WSL checks, 22 passing Docker checks and 10 passing shortcut checks, with legacy host/job regressions nested within the native run. Ari independently reran 18 Python controller unit tests and four synthetic lifecycle integration tests successfully. All 42 recorded native source fingerprints matched retrieved source contents after allowing line-ending normalization; the full native/container runs predate the final shortcut changes.

The three P1 findings are reproduced or established by code review:

| ID | Finding | Evidence | Priority |
|---|---|---|---|
| PR-01 | Manifest registration of an available but unimplemented suite can return PASS with zero checks; hardcoded all excludes new suites | Reproduced with temporary contract suite | P1 |
| PR-02 | Deleting source in the Windows same-commit snapshot does not remove/detect the stale Linux copy | Reproduced with isolated Git bundle and two syncs | P1 |
| PR-03 | Startup can fail after process/container creation but before definitive ownership state; STOPPED may hide an incomplete startup | Injected mock capture failure produced zero cleanup requests and STOPPED; Docker creation-to-record path reviewed | P1 |
| PR-04 | Doctor checks tool availability without full version/venv/image validation | Static review | P2 |
| PR-05 | Evidence export can fail without an explicit failing result; subprocess ResourceWarnings observed | Static review and synthetic tests | P2 |

Use the current live source to confirm each finding. If already corrected, demonstrate the fix with an appropriate regression rather than rewriting it.

## 3. Work package A — test framework correctness (mandatory)

Inspect `scripts/feasibility/science/suites.py`, the manifest at `prototypes/science-platform/manifest.json`, `controller.py`, `docker_tests.py`, `test_controller.py` and bridge/export plumbing.

1. Establish an explicit, validated suite handler registry. Each available suite must have a callable/registered command, build prerequisites, applicable profiles and inclusion policy for all/mandatory suites. Avoid arbitrary untrusted shell execution or runtime code imports from user-supplied manifests.
2. Derive the all suite selection from validated manifest/registry entries for the selected profile. Preserve intentional ordering and offline unit/reference behavior. Report deferred/unavailable/profile-inapplicable suites separately, not as successful checks.
3. An available mandatory suite lacking a handler, yielding zero executed assertions, missing its evidence, or failing any required check cannot return PASS. Unknown/unavailable suites must retain explicit non-success outcomes. Count and distinguish skipped, expected failures, unexpected successes, blocked and unexecuted checks; skips of required checks block acceptance. Optional skips must be justified.
4. Preserve current exit code conventions (0 success, 1 test failure, 2 blocked/error, 3 unavailable, or documented compatible extension). A failing child process, timeout or incomplete result must not be swallowed. Update automated callers.
5. Add synthetic registration tests (no new science contracts):
   - Available new stub suite with one successful assertion runs directly and when selected by all.
   - Available suite without handler -> nonzero and explicit diagnostic.
   - Handler with zero tests -> non-success.
   - Failing assertion and test exception -> non-success.
   - Required skip/blocked/unexpected success -> non-success.
   - Unavailable contract/visual/scenario/agent still explicitly unavailable.
   - Profile-specific suite selection works without falsely claiming cross-profile tests.
   - Offline unit execution creates no service instance and does not modify a user's instance.
6. Remove any hardcoded stage assumptions that directly prevent R0 suite registration, but avoid a wholesale framework rewrite.

**Acceptance:** A synthetic contract-like suite proves extensibility; actual `contract` remains NOT AVAILABLE until R0, and genuine PREP tests cannot falsely pass.

## 4. Work package B — reviewed source synchronization (mandatory)

Inspect `bridge.py`, `sync_native.py`, `runtime.py`, container context staging, build receipts and clean-rebuild handling.

1. Define a canonical complete source inventory per checkout/source snapshot, selected by the approved source roots and extensions/names. Include changes to the manifest, launcher, scripts, build dependency files and future Kubernetes YAML/config files; make additions to the source policy explicitly reviewable. Normalize line endings only where explicitly justified; exact bytes/artifact fingerprints must remain verifiable.
2. Handle additions, modifications, deletions and renames within one Git commit's working-tree snapshot, including tracked and previously synchronized untracked source. Reconcile previous/incoming managed inventories. Do not blindly delete a Git checkout, unrelated native files, dependencies, caches or user changes. Validate path, file type, hash, root containment (including symlink parents), collision and ownership. If target differs from last approved contents, refuse and identify conflict. An approved managed removal may delete that path only; retain a diff or audit record.
3. Validate complete Windows and Linux inventories after sync, not only the presence of incoming files. Build/test/start must refuse stale/missing/extra managed sources. Reject changed source mid-transfer; stage then apply atomically or retain a recoverable transaction with explicit failure. Serialize sync per workspace/target and coordinate with builds so an active build cannot observe a mixed snapshot. Preserve native checkout's approved working state and previous per-commit copies.
4. Update clean rebuild and Docker artifact staging to consume the same verified snapshot. Do not let a removed source be resurrected by cloning the baseline. Build inputs must include all relevant registered sources and dependency manifests; invalidate caches when those inputs or toolchain versions change.
5. Doctor/status from a Windows pointer should distinguish current source from last applied/native running source. Doctor must not silently sync or change source; explicit synchronization only where documented. Already-running older source should be reported as such, not silently replaced.
6. Automated tests in disposable temp roots:
   - Add/modify/delete/rename tracked file.
   - Add/remove previously synchronized untracked file.
   - Preserve conflicting native edits and unrelated files; reject symlink path escape and unexpected archive entries.
   - Tampered or partial transfer -> non-success; no claim of synchronized ready state.
   - Same snapshot reapply -> idempotent; concurrent sync controlled.
   - Clean rebuild and container staging omit deleted sources.
   - Windows and WSL full source identity parity, including expected line-ending behavior.

**Acceptance:** The previous deleted-file reproducer demonstrably fails on historical source and succeeds on remediated source; current snapshots are verified before builds and execution.

## 5. Work package C — lifecycle ownership and recovery (mandatory)

Inspect `controller.py`, `supervise.py`, `runtime.py`, `docker_backend.py`, current process/container identity records and state directory logic.

1. Introduce a pending-start transaction/journal per workspace, profile, instance and component before external resource creation. Use unique operation identity and atomic state transition; journal creation, owned resource identity, readiness, commit and cleanup. Never report STOPPED merely because the ready-state file does not exist.
2. Native: ensure Popen handle/verified ownership is recorded immediately and remains recoverable if identity capture, child setup, readiness or state writing fails. Use race-safe verified identity, process-handle/pidfd or equivalent mechanism appropriate to the installed Linux kernel. Reset per-component tracking on every iteration. Never signal a raw stale/reused PID based only on a journal integer. Ensure all owned descendants can be reconciled; unknown ownership or missing cleanup proof reports ATTENTION/BLOCKED, not false STOPPED. Do not invent proof after supervisor death. Ensure supervisor error paths, pipe registration, interrupts, cleanup/reaping and bounded logs are covered.
3. Docker: record intended name/unique ownership labels before create, handle create success followed by inspect/write/start failure, and recover resources only after validating context, name, immutable ID, creation identity and labels. On failure stop/remove only proven-owned containers. Keep evidence and refuse uncertain ownership. No global kill/prune.
4. Stop/status/restart must reconcile pending transactions safely, preserve user and foreign services, remain idempotent, and distinguish RUNNING / STARTING / STOPPED / ATTENTION or equivalent. Retain explicit recovery instructions if cleanup cannot be proved. Keep isolated tests and verified ownership locks.
5. Test injected failure after creation but before capture/inspect, after capture but before state write, failed readiness, mid-start interruption, unexpected supervisor death, multi-component second-start failure and active worker termination. Test pending-state discovery by new controller process; unrelated/forged/reused identities, port collisions, foreign Docker container/context and repeated stop. Use real isolated synthetic subprocess/container tests when safe, complemented by deterministic mocks; never intentionally leave untracked resources.
6. Verify native and Docker no-survivor proof (or non-success explicitly when not provable). Record resources inspected and cleanup actions. Investigate observed subprocess ResourceWarnings and fix actual unreaped handles without masking warnings.

**Acceptance:** A new launcher invocation can discover incomplete operations, prove owned cleanup or clearly block, and cannot kill/remove foreign resources. Existing start/status/run/logs/stop and two-instance behavior remains intact.

## 6. Work package D — environment and evidence validation (mandatory closure)

- Read-only doctor must validate mandatory active toolchain versions against project pins, Python minimum/version and scientific virtual environment/dependencies; distinguish optional missing Node/other features. Check native filesystem, current snapshot, runtime capacity and build receipts where relevant. Validate the active local Docker context, actual image existence/identity and effective runtime configuration, not just a receipt file. Record warnings vs blockers and enforce meaningful CLI exit outcomes. No automatic installs or hidden network requests from doctor.
- Keep installation/setup instructions separate from day-to-day commands. Inspect actual tool paths, platform architectures and executable availability. Do not upgrade solely to newest versions.
- Test evidence must contain actual commands, exit statuses, executed/skipped test counts, ordered checks, timings, source/artifact IDs and scope. If export fails, report explicitly and return non-success for an evidence-required qualification, retaining original evidence path; distinguish test success from export failure. Never fabricate a replacement result.
- Run final native and Docker regressions (including Rust formatting/Clippy/unit, Python reference suite, legacy host/job suites, managed lifecycle and parity). Keep previous run evidence. Record exact final source identity and commit if authorized; if evidence is generated before commit, record clean source fingerprint and revalidate identical contents on final commit. Do not claim tests ran on an untested SHA.

## 7. Work package K — optional local Kubernetes feasibility

### 7.1 Architectural intention (proposal, not production commitment)

Support a third explicitly selected deployment profile, `kubernetes`, alongside existing `wsl` (default) and `container`. Kubernetes is a deployment/orchestration option, not a dependency of the numerical kernels, a replacement for the scientific workflow scheduler, or a mandate to deploy each domain separately.

Target conceptual topology for future stages:

```text
 Client / Rust-WebGPU visualization
                 |
          Application API
                 |
    +------------+----------------------+
    |                                   |
 Calculation Service             Simulation Service
 bounded direct requests         scenario/agent coordinator
    |                                   |
 co-located Rust kernels          bounded queued work (future)
    |                                   |
    +--------- shared domain libraries -+
                                        |
                           simulation worker pool (future)
                 Kubernetes optional deployment plane
```

Proposed eventual mappings, subject to scientific/service architecture review:

| Logical role | Possible orchestration mapping | PREP-R scope |
|---|---|---|
| Calculation API | Deployment + internal ClusterIP Service; stateless only after proved | Existing legacy host only, one replica |
| Simulation coordinator | Deployment; externalized accepted state/checkpoints later | Design note only |
| Long-running simulations | Bounded worker Deployment or Kubernetes Jobs for suitable finite workloads | Synthetic optional batch test only |
| Scientific domains | Shared Rust libraries first; independent service deployments only when justified | No implementation |
| Agent/MCP tool access | Future controlled gateway to typed scientific capabilities, not inside numerical loops | No implementation |
| Persistent state / scheduler | Future durable state/store and orchestration decisions independent of K8s job scheduling | Deferred |
| Graphics test bench | Runs on client side; service endpoint chosen explicitly | R1, not implemented |

No synchronous network hop per integration step. Measure latency/communication overhead before splitting components. Kubernetes does not provide scientific correctness, deterministic replay, exactly-once effects, durable scenario checkpoints or cross-user isolation by itself. Keep workload orchestration distinct from scientific scenario decomposition. Do not scale the in-memory 01B host to multiple replicas to imply shared jobs or durable state.

### 7.2 Compare locally viable options and select one

Inspect Windows/WSL resource capacity, Docker Desktop mode/context/engine, available disk and memory, existing kubectl/kind/minikube/k3d, installed clusters, network access and user constraints. The prior qualification observed Ubuntu 24.04.5 LTS, 6 CPUs and about 5.79 GiB WSL RAM; re-measure rather than assume a separate Docker memory pool or that all memory is free.

| Candidate | Evaluation |
|---|---|
| Standalone kind on existing Docker Desktop Linux engine | Preferred proposal: named disposable cluster, local image loading, explicit lifecycle, no always-on cloud. Check version compatibility and WSL/Windows context attachment. |
| Docker Desktop integrated Kubernetes using kind | Alternative if already enabled, or approved by user; inspect image-store/version prerequisites and lifecycle ownership. Do not reset or disable unrelated clusters. |
| k3d / k3s | Alternative lightweight local cluster if kind is unsuitable. Evaluate compatibility, distribution differences, management and official setup. Do not install both. |
| minikube (Docker driver) | Alternative if already installed or better supported in existing environment. |
| Plain Docker / Docker Compose | Retain Docker single-host profile; Compose can group containers but is not Kubernetes. Consider only if explicitly requested or justified, not mandatory. |
| AWS EKS / managed cloud | Deferred. No cloud resources, charges, registrations or credentials. |

Use current official documentation for supported versions and installation steps; pin chosen compatible kubectl/cluster tool and node image version/digest or other immutable identity where supported. Record actual distribution/runtime versions, cluster identity, network mode and tool sources/checksums. Do not infer that Docker Desktop's built-in Kubernetes is installed/enabled just because Docker works.

Prefer an isolated **single-node, named local cluster** e.g. `genesis-science-dev`, if available capacity safely permits. Cluster defaults must be modest; measure baseline control-plane overhead, node allocatable CPU/memory/disk, application usage and teardown. Do not reserve all WSL/Docker memory, run simultaneous full stress suites on all profiles, or start a multi-node installation. If capacity/download/permissions/approval are insufficient, mark Kubernetes runtime BLOCKED; provide exact reproducible manual steps and checked manifests/dry-run limits. Do not block R0 solely for optional Kubernetes qualification; see gates below.

### 7.3 Deployment artifacts and extension of launcher contract

After preflight, implement the smallest practical reusable deployment slice. Suggested locations (adapt to actual repository conventions):

- `prototypes/science-platform/kubernetes/`: named cluster config, plain versioned manifests/templates, minimal synthetic probe/job fixture as needed, README. No Helm/operator/mesh required.
- `scripts/feasibility/science/`: Kubernetes backend adapter and tests registered by existing bridge/profile launcher, not a duplicate lifecycle system.
- Update the existing manifest with profile qualification status, applicable components/suites, explicit profile/cluster/namespace identity, required versions, build/cache input rules and truthful available/not-available reasons. Update source inventory to cover YAML and other deployment files.
- Reuse the existing Docker-built Linux/amd64 legacy fixture image, not an independently rebuilt algorithm. Tag with source/build ID rather than latest; load image into local cluster (for standalone kind, its documented image-loading mechanism) and verify the actual running image and artifact identity. Do not push to a registry; avoid accidental image pulls for the app image. Pin any required external node/probe images and record downloads.
- Create a dedicated project-owned namespace, unique workload/resource names and ownership labels for workspace/profile/instance/run/source. Verify explicit local kubeconfig/context, expected API endpoint/cluster identity, namespace and resource identities before any mutation; reject remote or unexpected contexts. Avoid globally selecting a different current context. Use dedicated kubeconfig where supported and never commit credentials.
- One replica of the existing host Deployment and internal ClusterIP Service, with startup/readiness/liveness behavior appropriate for the actual health/identity APIs, bounded requests/timeouts and termination grace. Probes must not execute scientific calculations; readiness of API and identity should be distinct from scientific validation. If a dedicated liveness endpoint is not justified in PREP, document the limited semantics of the existing health probe.
- For local manual access, a managed loopback-only port-forward with unique ownership, verified endpoint identity and cleanup; proposed default 5093 or auto-port, preserve WSL 5091/Docker 5092 and foreign ports. No NodePort, LoadBalancer, Ingress, public listeners, host networking or privileged workloads.
- Preserve the feasible application constraints from Docker: non-root UID 10001 where compatible, read-only root FS, no privileged/host mounts, drop ALL capabilities, no privilege escalation, runtime-default seccomp where supported, bounded writable tmp volume, disabled unnecessary service-account token mounting. Set measured conservative CPU/memory requests and limits; 2 CPU / 512 MiB as previous application limits are starting references, not a proven production sizing. Record effective policy config and enforcement; document differences from Docker (e.g. PID limits and log quotas may be node/runtime settings rather than direct Pod resource fields; do not claim equivalence unless verified). NetworkPolicy enforcement requires a supporting network plugin; do not claim it merely because YAML exists.
- Bound rollout, port-forward, logs, test duration and cleanup; pending journal/ownership rules from package C apply before resource creation. Reuse healthy matching workload only after verifying image/source/config identity. Reconcile incomplete transactions and foreign labels without deleting anything unexpected.
- Explicit cluster setup vs application start/stop. User workload stop removes only owned resources/forwarding; cluster deletion is a distinct explicit command for the PREP-R-created cluster, never an existing user's cluster. Do not create a cluster automatically on doctor or ordinary service start. Test clusters/namespaces should be unique, and created by approved qualification only.
- Unit/reference test behavior remains consistent and headless. No service starts for pure offline suites. Cluster tests should run only on the selected cluster profile and not claim native or Docker results by implication.

Proposed user interface (adapt to actual launcher convention, report exact executable commands):

```powershell
.\scripts\feasibility\science\science-doctor.bat --profile kubernetes
.\scripts\feasibility\science\science-start.bat --profile kubernetes --instance demo --port 0
.\scripts\feasibility\science\science-status.bat --profile kubernetes --instance demo
.\scripts\feasibility\science\science-test.bat --profile kubernetes --suite all
.\scripts\feasibility\science\science-logs.bat --profile kubernetes --instance demo
.\scripts\feasibility\science\science-stop.bat --profile kubernetes --instance demo
```

A thin `science-kubernetes.bat` shortcut may be provided consistent with science-wsl.bat and science-docker.bat. Document one explicit cluster-create command and one cluster-delete command (with ownership safeguards). Provide equivalent Linux commands, not a separate unmaintained implementation. If cluster tools are blocked, profile doctor must clearly state that fact; do not return fake READY or silently fall back.

### 7.4 Kubernetes test matrix (conditional on completed setup)

| ID | Test | Expected evidence |
|---|---|---|
| K01 | Preflight, cluster creation and read-only doctor | Local cluster identity, pinned versions, node ready, allocatable resources; no hidden install/start |
| K02 | Deploy from existing image | Actual image/artifact/source identity matches reviewed snapshot; readiness and identity verified |
| K03 | Service DNS and internal HTTP connectivity | Bounded disposable in-cluster probe resolves Service and reads health/identity; internal-only exposure |
| K04 | Managed loopback endpoint | Windows host can access via managed local forwarding; repeated start idempotent; foreign port preserved |
| K05 | Legacy scientific parity | Same existing inputs, independent reference and tolerances on WSL/Docker/Kubernetes; compare scientific state, exclude only explicitly justified timing/instance metadata |
| K06 | Configuration and effective constraints | Requests/limits, UID, read-only root, writable tmp, capabilities, exposure, pod lifecycle; record what cannot be verified |
| K07 | Unhealthy or mismatched startup | Non-success, readiness timeout and safe rollback; unrelated resources untouched |
| K08 | Replacement/recovery | Delete only owned disposable Pod or inject failure; Deployment recreates Pod, readiness/forwarding recovered through documented behavior; no assertion that in-flight jobs survive |
| K09 | Isolated instance/context guard | Second namespace/workload where capacity allows; wrong context/label/UID safely refuses mutation; preserve foreign instance; never test against real remote cluster |
| K10 | Stop, repeat stop, pending startup recovery | Owned resources/forward processes removed or blocked with explicit proof gap; foreign resources remain |
| K11 | Bounded synthetic worker/batch test | Optional finite Job, timeout/failure/success and cleanup using a labelled non-scientific fixture. If not run, NOT RUN; no job durability claim |
| K12 | Resource and latency observations | Measure control-plane overhead, cold startup, warm legacy requests, payload, run count, median/tail with sample size and variance, memory/CPU evidence; no production throughput extrapolation |
| K13 | Safe cluster teardown | Delete only PREP-R-created cluster if user has not requested retention; verify no test workloads/forwarders remain |

If runtime unavailable, perform schema/static manifest validation only with available tools and explicitly distinguish client-side dry run from live API-server validation and actual execution. Do not count predicted results as passes. Document any unsupported tests and why. One node cannot prove cross-node placement, high availability, autoscaling, node failure handling, production network/security or multi-tenant isolation. Synthetic stateless scale-to-two may be optional if resources permit; never scale the stateful legacy host to claim simulation job continuity.

### 7.5 Kubernetes architecture decision record (ADR)

Produce a short, factual decision note:
- Options compared, actual environment, chosen local option and rationale or blocker.
- Deployment boundary vs library boundary, fast-path latency concerns, long-running execution/checkpoint concerns, mechanism for independent scaling only when justified.
- WSL and Docker remain normal profiles; cluster profile opt-in. Name the stage where Kubernetes tests should recur (R1 deployment integration if available; R2/R3 representative calculation parity, R5 scenario runtime supervision, later worker isolation and measured scaling). Do not add mandatory Kubernetes to every local unit test.
- Future decisions: externally stored accepted scenario state, cancellation and replay, job idempotency, resource/work budgets, scheduling/queueing/backpressure, observability, authentication, secrets, network policy, persistent storage, backup, multi-node capacity and cloud cost. No commitments to vendors or infrastructure.
- Decision: recommend/conditionally recommend/defer Kubernetes for local feasibility, with evidence and exact unblock steps. Production architecture remains unapproved.

Official technical references (verify current before executing):
- kind Quick Start: https://kind.sigs.k8s.io/docs/user/quick-start/
- kind known issues: https://kind.sigs.k8s.io/docs/user/known-issues/
- Docker Desktop Kubernetes: https://docs.docker.com/desktop/use-desktop/kubernetes/
- Kubernetes probes: https://kubernetes.io/docs/concepts/workloads/pods/probes/
- Kubernetes workload/resource/security documentation: https://kubernetes.io/docs/ (locate relevant current official pages, record versions/access dates)

## 8. Execution order and acceptance gates

1. Inspect repository/environment, reproduce PR-01/02/03 safely and establish baseline. Present findings/plan. Resolve mandatory approval gates.
2. Implement packages A–C with targeted regressions, then D; run mandatory WSL and Docker full suites, including nested legacy regression checks. Verify read-only doctor, export, repeat start/status/stop, actual source identity and no survivors.
3. Evaluate K environment and options; write ADR. Provision only the approved isolated local cluster if feasible and safe. Implement minimal adapter/artifacts and execute K matrix; if blocked, retain documented static feasibility artifacts and exact setup/unblock procedure. No indefinite troubleshooting or new paid infrastructure.
4. Re-run relevant regression tests after all source and launcher changes, on the final fingerprint. Report results for three profiles independently. Clean all test resources.
5. Stop for review; user decides formal PREP acceptance and R0 start.

**Gate A — mandatory PREP-R closure:** PR-01/02/03 corrected and regression-proven; required PR-04/05 diagnostics/evidence addressed; native and Docker mandatory tests PASS, source parity and cleanup verified. Any mandatory FAIL/BLOCKED/NOT RUN or unsafe cleanup prevents acceptance. Record nonblocking limitations separately. Do not silently reduce prior tests/thresholds.

**Gate B — optional Kubernetes qualification:** ADR, manifests/adapter or explicitly documented blocked plan delivered. Only mark Kubernetes READY/qualified if live required K checks pass and evidence supports claims. Optional K11 and resource constraints may be documented. If K runtime is blocked, recommend proceed to R0 after Gate A and user review, with K explicitly deferred; no false qualification. A regression introduced into existing profiles by K changes is a Gate A blocker.

**R0:** not executed in this work package. Existing `01_R0_Contracts_and_Fixtures.md` remains next after user acceptance. Do not introduce the actual R0 suite, scientific domain models or a graphics bench in PREP-R.

## 9. Deliverables and handoff

Use existing repo conventions; suggested new paths (confirm actual layout):
- `docs/genesis/technical-research/PREP_R_Remediation_Report.md` — findings, fixes, file references, before/after repros, tests, remaining limitations.
- `docs/genesis/technical-research/PREP_R_Test_Matrix.md` — expected and actual status by profile.
- `docs/genesis/technical-research/PREP_R_Kubernetes_Feasibility_and_ADR.md` — comparison, installation/setup, deployment architecture, resource measurements, results/deferrals and commands.
- Dated handoff under existing development-plan handoffs, e.g. `PREP_R_Progress_and_Review_<YYYY-MM-DD>.md`.
- Bounded evidence under existing `docs/genesis/technical-research/evidence/runs/<run-id>/` conventions. Do not commit credentials, kubeconfig, caches, binaries, image archives, excessive logs or machine-dependent paths. Keep original failures.
- Updated manifest, controller/adapter/scripts, automated tests, launcher README and evidence index, with capability/profile status and supported suite list.
- Record branch/HEAD, dirty source fingerprint if applicable, exact artifact identity, changed files, actual toolchain versions, pass/fail/blocked counts, commands, durations, expected/observed results, cleanup and open issues. State which tests ran in each environment; separate nested test counts to avoid double counting.
- Report user-facing commands for native WSL, Docker and Kubernetes (if usable): doctor, start/run, status, logs, unit, full regression, safe stop; separate cluster setup/teardown. Include one legacy calculation verification request. The R1 visual command remains NOT AVAILABLE.

### Final response format

1. Summary of changes and starting/current SHA.
2. PR-01 through PR-05 status and evidence; outstanding issues.
3. Test results per runtime and final source/artifact IDs.
4. Kubernetes decision, selected software versions, setup cost/resource footprint and verified scope or blockers.
5. Exact user commands and cleanup status.
6. Gate A and Gate B separately: ACCEPTANCE RECOMMENDED, CONDITIONAL, or BLOCKED, justified.
7. Recommended next step for R0 (discussion only). No automatic transition, commit/push/merge without user authorization.
