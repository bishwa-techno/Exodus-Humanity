# 01B test matrix

27 December 2026. Final executed suite:90 PASS/0 FAIL/0 BLOCKED/1 NOT RUN. [Per-case expected/observed/source/command index](evidence/runs/01b-20261227T132802Z/test-cases.json), [final summary](evidence/runs/01b-20261227T132802Z/linux/run-20261227T135202Z/summary.json). The qualification rows below are additional review statuses, not silently included as passes in the automated count.

| Gate | Status | Evidence / scope |
|---|---|---|
| F01B.01 Environment | PASS | Final environment commands; dedicatedWSL2 Ubuntu 24.04.5; user approval in manifest |
| F01B.02 Locked reproduction | PASS with scope limitation | Science fmt/clippy/test/release,pip-check/pytest,locked .NET build; independent initially clean clone plus reviewed patch; cached prerequisites, not clean OS |
| F01B.03 Numerical | PASS | Existing reference+convergence+conservation+finite+repeat/invalid checks;70 fresh cross-platform comparisons within predeclared SI limits |
| F01B.04 Isolation | PASS bounded fixtures | Original8 S2 checks; byte/chunked/UTF-8 caps,stdout/stderr quotas,crash/malformed/nonfinite/deadline/recovery |
| F01B.04 Cancellation/tree cleanup | PASS bounded fixtures | Observed owned child/grandchild;timeout/disconnect/shutdown cleanup,no survivors/zombies in fixture; no hostile session-escape proof |
| Forced blocked-stdin-write cancellation | NOT RUN | Input fits bounded pipe; exact interleaving not forced |
| F01B.05 Job lifecycle/concurrency | PASS | Queued/running/duplicate cancellation,terminal immutability/publication,queue deadline/overload,retention,mixed-route shared cap |
| F01B.05 Shutdown/restart | PASS | Owned subtree cleanup,new-host recovery and external safe-stop control |
| F01B.06 Profiling | PASS bounded samples |144 jobs,3 batches each concurrency 1/2/4;rawCPU/RSS/payload/timing scope retained |
| Concurrency8 | NOT RUN |6 logical CPUs; safely skipped |
| Per-child rlimit capabilities | PASS | Finite CPU and virtual-address-space enforcement fixtures,not default per-job policy |
| Aggregate cgroup enforcement | BLOCKED | Non-root cgroup tree not delegated/writable; no system policy changes |
| Windows/WSL localhost | PASS | Separate local health check;no transport architecture selection |
| Real Linux server and representative production capacity | NOT RUN | Future VM/server qualification and full scientific workloads required |
| Scope | PASS | Production src/scientific equations/locks unchanged;no cloud,rendering or unrelated distro changes |

Historical first run:59 PASS/12 FAIL; valid results hit resource-reading errors and retention order blocked completion. Follow-up27 PASS/2 FAIL reflected a tree-harness session-ID mismatch after adding GNU time. Fixes and reruns retained in separate run directories; no failed evidence overwritten. Final tests additionally cover queue expiry and cancel-wins payload suppression. Earlier isolated successful builds/reproduction remain supporting evidence, not substitutes for final source identity.
