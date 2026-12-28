# PREP test matrix

28 December 2026. [Final43checks](evidence/runs/prep-20261228T140935Z-4c8006/summary.json); [master evidence](evidence/runs/prep-20261228T134326Z/manifest.json). Source base2bc861d plus reviewed uncommitted patch; WSL-native Ubuntu 24.04.5/Rust 1.91.1/.NET10.0.401/Python 3.12.3. Registered command:science-test.bat --suite all.

| Acceptance item | Status | Expected and observed |
|---|---|---|
| Chronological handoff/context loading |PASS|00 ->01A ->01D ->01B ->science context; current common/PREP/architecture/plan read |
| Existing tools/native filesystem/source reconciliation |PASS|Separate native science clone; old dirty clones preserved; pinned tools/venv reused |
| Offline unit/reference/locked builds |PASS|No service fromunit;Rustfmt/clippy/tests,hostselftest,pip/pytest and unchangedSciPycomparison |
| Start/readiness/status/repeatstart |PASS|Same healthy matching PID reused;verifiedsource/config/instance/listener |
| Invalidprofile/occupiedport |PASS negative checks|Explicit error;no foreign process killed or fallback |
| Stale/forged identity |PASS|Refused signal,originaluserprocess remains;dead record safely retires/restarts |
| Startupfailure/readinesstimeout rollback |PASS after fix|Only newly started components stopped;kept user instance preserved;no survivor |
| Stop/repeatstop/activeworker cleanup |PASS|Owned host and worker descendants terminate,repeatstop safe |
| User/integration isolation |PASS|Separate ports/namespaces;user PID survives isolated tests and negative commands |
| Boundedlogs/buildcache |PASS|Rotating service logs<=3 x 512 KiB;same build/PID reused;private logs locatable |
| Cleanrebuild |PASS|Newnativecheckout/output,reviewedsource identical;no previous checkout reset/delete |
| Synthetic extension |PASS|Registered synthetic capability+HTMLroute withoutwrapperrewrite;testprocess cleaned |
| BareLinuxcommand/defaultnamespace |PASS|SameWindows-startedPIDseen bynative command |
| Legacy01Bregressions |PASS|Nestedhost29/jobs16,not additional43-level cases |
| Final2-instance stress |PASS|Five cycles,keptinstance survives otherstop,no survivors |
| Container build/parity/resource configuration |PASS local PREP|User started/authorized Desktop; pinned image, nonroot/loopback/quotas, native parity and lifecycle pass; see Docker addendum. Exhaustion/production capacity untested |
| Scientific visual/recordedtrajectory |NOT AVAILABLE / NOT RUN|R1 bench absent;no freshGPU/physical observation;legacyrenderer separate |
| R0/R5/R9 scientific suites |NOT AVAILABLE|Contracts/scenarios/agent notimplemented;explicit exit3 |
| Production/cloud/science implementation |NOT RUN,outofscope|src/equations/fixtures/locks unchanged;noAWS/LLM/runtimeprovisioning |

Per-case logs record expected/observed/source/commands; [Windows22command checks](evidence/runs/prep-20261228T134326Z/windows-command-checks.json) include explicit exit3/2 negative outcomes and are not claims that those unavailable features passed. Preserve the40 PASS/1 FAIL exec-race run and its verified recovery before the corrected43 PASS run. PREP acceptance/user authorization for R0 remains a review decision.
