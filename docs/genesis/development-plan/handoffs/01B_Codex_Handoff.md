# 01B Codex handoff - 27 December 2026

## Current status

Executed the user-invoked Linux server feasibility prompt in a newly approved dedicated WSL2 distro. Final full suite90 PASS/0 FAIL/0 BLOCKED/1 NOT RUN (concurrency 8 skipped on6 logical CPUs); fresh Windows/Linux70 field comparisons PASS; independent clean-start clone with reviewed patch passed build/science/host; original Windows science and eight-check S2 host regression PASS. Safe-stop and Windows-to-WSL localhost checks PASS. Details: [report](../../technical-research/01B_Linux_Server_Feasibility_Report.md), [setup](../../technical-research/01B_Linux_Environment_Setup.md), [matrix](../../technical-research/01B_Test_Matrix.md), [review gate](../../decisions/01B_Linux_Review_Gate.md).

Branch `feasibility/01b-linux`, HEAD `6c53a5eb4c8f152da91ec9dd11fcd97ac3b72580` plus uncommitted source/docs/evidence changes. Main/remote were verified at that same baseline at start. No commit/push/merge/reset/clean. Inspect live status first; preserve all work, user original files and failed evidence. Do not assume historical12December branch statements still apply.

## Environment and commands

Dedicated `ExodusFeasibility`, Ubuntu 24.04.5LTS x86-64; WSL 2.6.3/kernel6.6.87.2; AMD Ryzen 7 7435HS exposing6 logical CPUs; guest~5.79 GiB. Unprivileged user `genesis`. Main Linux clone `~/projects/Exodus-Humanity`; secondary clean-start clone `~/projects/Exodus-Humanity-repro`. Native Linux filesystem builds, not/mnt/d. Rust 1.91.1; .NETSDK 10.0.401/runtime 10.0.12;Python 3.12.3/GCC 13.3. Prior stable guard accidentally installed unused stable 1.101.0 in the new distro; explicit1.91.1 remains measurement/default compiler. Existing RoboticsBrain/Docker and Windows/global WSL settings unchanged.

Windows, repository root:

```powershell
.\scripts\feasibility\linux-server.bat --suite all
# Selectors:environment,build,science,host,jobs,benchmark
.\scripts\feasibility\linux-server.bat --suite jobs
.\scripts\feasibility\linux-server.bat --stop
```

Linux:

```bash
cd ~/projects/Exodus-Humanity
python3 scripts/feasibility/linux_server.py --suite all
python3 scripts/feasibility/linux_server.py --stop
```

Prepared tooling is reused; launcher never installs/updates tools. Windows wrapper sends only reviewed/hash-verified source, refusing unexpected Linux edits or differing base commit. Reconcile deliberately after future commits. Run one suite at a time per checkout. Each run prints counts and its .local/01b/run-* output path. Normal runs terminate owned hosts; stop validates PID/start time and sends SIGTERM to that host only. Never wsl--shutdown/terminate a distro or kill processes by global name for cleanup. Compiler servers were stopped separately by the SDK during cleanup; check live state rather than assume any host is running.

## Evidence and implementation

Master evidence `01b-20261227T132802Z`; final Linux `run-20261227T135202Z`. [Completion](../../technical-research/evidence/runs/01b-20261227T132802Z/completion.json), [case index](../../technical-research/evidence/runs/01b-20261227T132802Z/test-cases.json), [numerical comparison](../../technical-research/evidence/runs/01b-20261227T132802Z/cross-platform.json). Individual manifests/raw timing and memory samples/source hashes, prior failures and reproduction results retained. Latest source hashes match Windows/Linux. Rust equations/reference/pins and production src remain unchanged.

Changed experiment files:host Program.cs plus WorkerRunner.cs,JobQueue.cs,fixture_worker.py; scripts linux_server.py,wsl_server.py,wsl_sync.py,linux-server.bat. Added01B setup/report/matrix/review/handoffs/checkpoint/evidence; updated indexes/recommendations/coverage/resume/READMEs. Existing docs and original prompts retained. No rendering tests or production engines were added.

Host now enforces byte limits/deadlines, bounded concurrent stdout/stderr, validated finite results, controlled fixtures and allowlisted worker configuration. Linux setsid group+subreaper cleanup covers controlled children/grandchildren. Shared process cap covers synchronous and async routes. Fixed-consumer jobs have bounded queue/retention/expiry, explicit overload, cancellation and immutable terminal states. Cancel-wins suppresses worker payload even if computation just completed; three deterministic assertions cover publication order.

Historical failures:legacy +stable guard; initial missing import parent/user.local ownership; Git mount ownership protected (used Git bundle); NTFS metadata copy replaced with verified content-only import; valid-worker resource-reading errors, dictionary eviction order and session-ID harness errors corrected. Final failures were not hidden or overwritten. Clean-start reproduction used a reviewed dirty patch and cached packages, not a clean OS or fully uncached environment.

## Decisions and next review

Evidence supports Linux for this bounded process/job fixture. Recommend Ubuntu 24.04LTS x86-64 as next server-test baseline; future headless Linux VM/dedicated machine, provisional4 vCPU/8 GiB/30GiBSSD for testing, not a production minimum. Provider/region/framework choice remains open; no cloud pricing or AWS access. Default2 workers/queue8 are test settings, not approved serviceSLAs.

Open qualifications:aggregate cgroup quotas (no delegated writable subtree); blocked-stdin-write cancellation interleaving (bounded request fit pipe);concurrency 8; clean-OS/cold-dependency reproduction; hostile descendant session escape; real-server/release/security/operational and representative Genesis capacity tests. Finite per-child CPU/address-space rlimit capabilities passed separately, not enabled as default job quotas. No numerical5Gyr,cloudcost,playercapacity or final-stack conclusion.

Initial client compatibility remains accepted within historical evidence. Android RN deferred by user; mobile sustained/lifecycle qualification,optional PWA,native Apple/release and full browser regression/quarantine remain deferred/open. FormerAWS instance removed by user; noAWS action authorized. No remaining basic rendering smoke is silently reopened by server tests.

Next:review01B evidence, discuss02.2 Scientific Simulation Architecture and agree numerical/model/horizon/intervention criteria before implementing full orbitalPOC. Coupled evolution,event/job integration,checkpoints/contracts and six-timeline branching remain later POCs. Preserve Exodus persistent scheduling/colonies separately. Stop at review; noPrompt 02,serverprovisioning,systemconfiguration or production work without an applicable user request.
