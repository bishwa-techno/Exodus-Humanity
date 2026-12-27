# 01B Linux server feasibility report

27 December 2026, Asia/Calcutta. **Linux/WSL compatibility and bounded process/job feasibility demonstrated; ready for architecture review with listed limitations.** No final server framework, provider, production sizing or production implementation approval.

## Results

Final [headless run](evidence/runs/01b-20261227T132802Z/linux/run-20261227T135202Z/summary.json): **90 PASS,0 FAIL,0 BLOCKED,1 NOT RUN**. The skipped automated check is concurrency 8 because only6 logical CPUs are available. These counts describe the executed suite; deferred/unexecuted qualification items below are not passes. [Per-case index](evidence/runs/01b-20261227T132802Z/test-cases.json) includes expected/observed outcomes, command selector, environment, source identity and evidence. [Completion manifest](evidence/runs/01b-20261227T132802Z/completion.json).

Fresh Windows/Linux comparison:70 field checks across10 state pairs (5 repeats each at4096/8192 steps), all within predeclared SI tolerances; maximum coordinate difference approximately0.275mm. Existing reference/conservation/convergence assertions passed with unchanged equations, inputs, bounds and lockfiles. [Cross-platform evidence](evidence/runs/01b-20261227T132802Z/cross-platform.json). This is one fixed-central-mass orbit, not many-body/intervention/collision or billion-year feasibility. Original Windows science commands and eight-check host regression also passed. Independent initially clean Linux checkout reproduced locked builds, science and29 host assertions after the reviewed patch; the final source was then reapplied with hash checks and its eight build/self-test checks also passed in the independent checkout (reproduction/run-20261227T135758Z).

## Host and lifecycle findings

- Loopback-only ASP.NET net10.0 invokes the exact configured Rust executable with an argument list and restricted working directory; no shell or client-supplied executable. Worker environment is allowlisted; test fixtures require a host startup flag and fixed permitted names.
- Request cap4096 bytes applies before worker launch, including chunked and multibyte cases. Exactly-at-limit accepted; over-limit413; malformed/invalid400; incomplete-body deadline408. Synchronous overload429; worker deadline504; rejected worker input400; crash/malformed/nonfinite/output quota502; disconnected/cancelled synchronous work uses499 where observable.
- Stdout and stderr are concurrently drained with independent16384-byte caps. Quota breach cancels execution and output remains unpublished. Recovery requests succeed after each fault.
- In-memory job model:Queued -> Running -> Completed/Failed/TimedOut/Cancelled; CancellationRequested represents running cleanup. Successful submission202, explicit overload429, lookup/unknown404. Accepted asynchronous jobs outlive the submission request; explicit job-ID cancellation differs from synchronous request disconnect. No automatic retries or persistence.
- Default concurrency2, queue8, deadline2000ms, queue-wait3000ms, terminal-retention16, input4096 bytes, each output stream16384 bytes; maximum32 concurrent connections. Fixed consumers and a fixed25ms expiry sweep avoid unlimited job tasks. Tested variants include queue2/concurrency 1 and500ms queue deadline.
- Atomic terminal-state ownership is lock-protected. Cancel-wins clears a completed worker payload before publication; completion-wins remains immutable. Three deterministic assertions supplement HTTP race tests. Queued cancellation launches no worker; running cancellation waits for cleanup. Terminal records evict oldest completed submissions and stay bounded.
- Linux workers run in an owned setsid session/process group. The host is a subreaper; cleanup kills only its verified owned group and reaps adopted children after waiting for the direct child. Child/grandchild PIDs were observed before timeout/disconnect/shutdown and absent afterward, including zombies. Shutdown/restart and the documented external safe-stop path passed.

This ownership mechanism covers controlled cooperating subprocesses remaining in the session. It is not a security sandbox against a hostile descendant escaping with setsid or another user. Numeric PID/session checks and bounded lifetime reduce risk but do not constitute formal proof against arbitrary PID reuse. No unrelated process was selected for termination. One suite at a time per checkout is the supported workflow.

## Measured test platform and recommendation

Tested:Ubuntu 24.04.5 LTS x86-64 in dedicated WSL 2.6.3, kernel6.6.87.2, AMD Ryzen 7 7435HS exposing6 logical CPUs, approximately5.79 GiB guest memory, Linux native filesystem, Rust 1.91.1, .NETSDK 10.0.401/runtime 10.0.12, Python 3.12.3. [Exact setup](01B_Linux_Environment_Setup.md).

**Recommend Ubuntu 24.04 LTS x86-64 as the next server-test baseline**, with approved security patches and requalified pins. Install a headless server image on a real Linux VM or dedicated Linux machine for the next deployment qualification. WSL remains the local development/compatibility platform. A provisional future test VM of4 vCPUs,8 GiB RAM and30 GiB SSD gives space for this experimental toolchain and controlled4-worker tests; these are planning assumptions, not demonstrated minimums or production capacity. Keep initial API/worker separation logical, with default2 active workers and bounded queue; process isolation worked here, but ASP.NET versus Axum/FFI remains unselected. No GPU, Docker, database or broker was needed for this headless proof.

Hosting provider, region, production instance size and deployment topology remain open until representative scientific CPU/memory/storage demand and operating constraints are measured. No AWS access or cost was incurred by this work. A future provider VM must rerun these checks with real CPU/storage/network behavior, enforced isolation and deployment/security lifecycle before adoption.

## Workload and performance

Each batch used16 seed42,1000000-step fixed-orbit jobs,3 batches per concurrency and a retained warmup. Total measured jobs144. Rust-internal compute, process round-trip, queue delay, service time, client end-to-end, payloads, CPU, sampled memory and individual job outcomes are retained in [raw benchmarks](evidence/runs/01b-20261227T132802Z/linux/run-20261227T135202Z/benchmarks.json). The1000000-step workload is within the unchanged existing bound; no sleep fixture was counted as scientific throughput.

| Workers | Jobs | Throughput range jobs/s | Client p95 range ms | Mean Rust compute ms/job | Max sampled aggregate RSS MiB |
|---|---|---|---|---|---|
| 1 | 48 (3 x16) | 13.91-14.29 | 80.2-83.6 | 61.61 | 82.62 |
| 2 | 48 (3 x16) | 24.70-25.86 | 84.1-107.6 | 65.01 | 85.50 |
| 4 | 48 (3 x16) | 44.89-49.86 | 88.5-126.8 | 64.89 | 93.25 |

Percentiles are exploratory:16 samples/batch and10ms client polling. Worker round-trip includes GNU-time wrapper/spawn, JSON/IPC, execution, validation and cleanup. Worker CPU is GNU-time user+system with0.01s printed resolution; small jobs can legitimately round to0.00s. Host CPU comes from/proc CPU ticks during each batch. RSS is a10ms sampled sum of host/observed descendants; shared pages can be double-counted and brief peaks missed. It is neither true peak PSS nor whole-VM memory. Idle/host-startup samples are short and retained per host; do not interpret them as long-term idle cost. No serialization-only CPU timing or valid physical-server peak-memory measurement was obtained.

Concurrent Windows/agent activity and WSL overhead are background-load context; no dedicated quiet-machine guarantee. All outliers/batches, earlier90/89/87-era runs and failed attempts remain retained. Do not map WSL logical CPUs directly to provider vCPUs or infer real Genesis throughput from this tiny fixture.

## Resource isolation and remaining checks

| Item | Status and next step |
|---|---|
| Application caps / deadlines / finite output | PASS in executed tests; not an OS memory sandbox |
| Per-child CPU/address-space rlimits | PASS in finite capability fixtures (1s CPU soft/2s hard;64 MiB address-space allocation rejection). Not enabled for every worker by default and not RSS/aggregate quotas |
| Aggregate cgroup CPU/RSS enforcement | BLOCKED in current unprivileged configuration:root cgroup tree not writable/delegated. No host policy/system configuration changed. Qualify on the future Linux deployment |
| Cancellation specifically during blocked stdin write | NOT RUN as a forced interleaving:4096-byte capped payload fit the tested pipe. Slow-stdin timeout and before-launch/while-output/executing/near-exit paths passed; do not substitute them for a proven blocked-write race |
| Concurrency8 | NOT RUN safely on6-CPU allocation;1/2/4 tested |
| Clean OS / entirely uncached build | NOT RUN; clean-start clones and new targets/venv used existing OS/tool/download caches |
| Real Linux VM/server / production deployment | NOT RUN; WSL compatibility does not qualify provider performance, quotas, networking, security or costs |
| Representative Genesis workload/capacity | NOT RUN; full science, job/event contracts, checkpoints and branching remain separate POCs |

These qualifications stay open for review; they do not invalidate the executed basic Linux compatibility result. Android RN is deferred by user due unavailable physical testing. Client sustained/lifecycle qualification, optional installed PWA, native Apple/release distribution, full browser regression/quarantine investigation and final client selection retain their earlier deferred/open status.

## Parameterized future cost model

CPU-hours = jobs x mean measured CPU-seconds/job /3600. Choose a representative CPU scope including amortized host overhead; do not substitute wall time or count concurrency as CPU consumed. Capacity candidate = measured steady throughput x chosen utilization headroom, then remeasure queue/latency under representative arrival patterns. These short batches are not a validated sustained-capacity curve.

Storage candidate = checkpoints x bytes/checkpoint x timelines x experiments, adjusted later for shared immutable history. Add idle server capacity, storage/network IO and egress, backups, retention, monitoring and operational overhead separately. Bytes/checkpoint, job distribution, encounters, demand, target headroom and provider prices are unknown. No dollar quote,5Gyr estimate or player-count extrapolation is justified. Genesis retains six timelines/one active/frozen alternatives; Exodus persistent colonies/scheduling remain separate.

## Review stop

Proceed to architecture review and agree Prompt 02 scientific criteria before implementation. No production source changed. Working branch `feasibility/01b-linux`, HEAD6c53a5e plus uncommitted reviewed experiment/docs/evidence. No commit/push/merge or cloud/native work authorized by this report.
