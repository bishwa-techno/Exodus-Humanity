# 01B Linux review gate

27 December 2026. **Execution complete for bounded Linux/WSL compatibility; architecture acceptance remains for review.**

| Decision | Disposition |
|---|---|
| Linux suitability for the existing headless Rust/ASP.NET fixture | Evidence supports compatibility;90final checks pass and70fresh Windows/Linux field comparisons pass |
| Test distro | Ubuntu 24.04.5 LTS x86-64 in dedicated ExodusFeasibility WSL2,6 logical CPUs/~5.79 GiB guest memory; explicit compiler/SDK pins |
| Next server-test OS/location | Recommend headless Ubuntu 24.04LTS x86-64 on a real Linux VM or dedicated Linux server; provider/region remain open |
| Future test specification | Proposed4 vCPU/8GiBRAM/30GiBSSD for continued fixture qualification,not production sizing or an established minimum |
| Worker/API pattern | Process isolation and bounded in-memory jobs demonstrated; ASP.NET/Rust remains a candidate,not an Axum/FFI comparison or final selection |
| OS isolation | Per-child rlimit capability proven separately;aggregate cgroup quotas unavailable without delegation;deployment policy open |
| Deferred proof details | Forced cancellation during blocked stdin write;concurrency 8;clean OS/cold dependency run;hostile process escape;real-server capacity/release/security/operations |
| Android RN | Deferred by user because physical testing is unavailable;not failed |
| Existing AWS EC2 | Removed by user to avoid charges;AWS access/provisioning deferred and unauthorized,not failed |
| Prior client compatibility | Accepted bounded milestone remains;physical sustained qualification,PWA/native Apple/release/browser regression and final client selection remain open/deferred |
| Production stack / cloud / Prompt 02 implementation | NOT APPROVED by these measurements;stop at architecture review |

See [report](../technical-research/01B_Linux_Server_Feasibility_Report.md), [matrix](../technical-research/01B_Test_Matrix.md), [environment/setup](../technical-research/01B_Linux_Environment_Setup.md) and [handoff](../development-plan/handoffs/01B_Codex_Handoff.md). Raw evidence: `01b-20261227T132802Z`, finalLinux `run-20261227T135202Z`. Unknown real science cost/accuracy/storage remain unknown. Keep Genesis on-demand/six-timeline rules separate from persistent Exodus.
