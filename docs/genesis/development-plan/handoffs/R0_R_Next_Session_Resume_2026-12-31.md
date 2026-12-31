# Next session — R0-R acceptance review

Later documentation checkpoint: read [R0_R_Visual_Documentation_2026-12-31.md](R0_R_Visual_Documentation_2026-12-31.md). The user subsequently committed R0-R as `1523dd2e8f3eb3f265cac2e995017eba0aa5eea9`; current source is `fb0f1426947663030e89c44ad4c974da0dc7b7481399e2de4d254e9ce92b005d`. The offline atlas captures that source; the dirty-source qualification described below remains historical and is not post-commit proof. Manual acceptance remains pending.

Saved 31 December 2026, Asia/Calcutta. Repository `D:\Exodus\Exodus-Humanity`; branch `feasibility/science-r0-r`, base HEAD `74254de6794b9065f1083c4d0cd2044a49431437`, substantial uncommitted/untracked changes. Tested dirty managed source `65b0f922a97fce70f95d7264ecf59cd6cf1beeda60111fb2f731275a8a997ba3`. No commit/merge/push authorized or performed. Preserve all source and historic failed evidence; never reset/clean to force sync.

Read root AGENTS/README, then prior PREP/R0 handoffs in chronological order and latest `R0_R_Progress_and_Acceptance_2026-12-31.md`. Read the common execution contract and `01A_R0_R_Scientific_Foundation_Hardening_and_Acceptance.md`, scoped `R0_R_Hardening_Decisions.md`, architecture v0.3 hardening addendum, plan v0.2 execution addendum, foundation README and proposed `R0_Foundation_Promotion_Plan.md`. Keep Genesis separate from Exodus. Documentation proposals do not authorize further implementation.

R0-R automated qualification passed: `r0r-final-20261231T161710Z`, WSL all654 checks; Docker all588 (497 direct,91 delegated). Native hardening runs actual Rust/Python/.NET on80 inputs; Docker directly runs Rust/.NET. Original S01–S08 and legacy science/reference thresholds unchanged. Rust alone supplies scientific authority; transport reader validity and expected-negative harness PASS never publish or scientifically accept a world. Verified math/domain time fields are private and DTO conversion is fallible. V2 accounting has41 synthetic effect/coverage/role cases; descriptor selection only, no force engine. Six Chrome159.0.8154.113 panel smokes at1280×1000 passed in `r0r-browser-20261231T162506Z`. Manual V01–V07 remains NOT RUN and was requested from user. Overall acceptance is conditional pending actual observations and Ari/user approval.

Start with git status/branch/HEAD, inspect current resources, then `scripts\feasibility\science\science-doctor.bat --sync` when current source should be prepared. Native pointer `.local/science/bridge.json` currently targets `/home/genesis/projects/Exodus-Humanity-science-74254de6794b` in existing Ubuntu24.04 WSL2 `ExodusFeasibility`. Reuse installed pins: Rust1.91.1, .NET SDK10.0.401, Python3.12.3. No new SDK/packages/trust/firewall/AV/Windows-feature/global WSL/cloud/Kubernetes actions authorized by the handoff.

**Review instance intentionally left running:** `r0r-visual`, http://127.0.0.1:45121/, source65b0f922…, recorded report SHA256 `b0a4ae7e8841c305b95ecd5a2d7bce90ccef286504614718755e6723e6f76b88`. Check before assuming it is live. Launch/reuse/status/stop:

```powershell
.\scripts\feasibility\science\science-visual.bat --source fixture --instance r0r-visual
.\scripts\feasibility\science\science-status.bat --instance r0r-visual
.\scripts\feasibility\science\science-stop.bat --instance r0r-visual
```

A restarted viewer may choose a new port; use the printed URL. Preserve older user `r0-visual` on41299/source d86da097… from the previous checkout, and historical stale `user` metadata on5091. Last read-only check confirmed both viewers responding, zero workspace-owned Docker containers, unrelated arcadedb-sandbox still exited. Do not stop unrelated processes. Existing screenshot limitations: close moon/planet labels overlap and long validation tokens wrap; manual usability/resize review is pending, not silently passed.

Run required focused suites via `science-test.bat --suite contract|foundation-reference|visual-fixture|hardening` (one actual name per invocation); direct Docker via `science-docker.bat test --suite contract` or `--suite hardening`; complete profiles via `science-wsl.bat test --suite all` and `science-docker.bat test --suite all`. Exact commands/exits/counts/artifact receipt/failure history are in the full handoff and final evidence directory. No need to repeat unchanged checks merely to load context.

Next action is user/Ari review and actual V01–V07 observations with browser/version/viewport and source identity. No R1/R2, library relocation or production work. After a separately authorized commit, doctor/sync and full WSL/Docker qualification against that exact HEAD remain mandatory and currently NOT RUN. Do not relabel dirty-source evidence as post-commit proof.
