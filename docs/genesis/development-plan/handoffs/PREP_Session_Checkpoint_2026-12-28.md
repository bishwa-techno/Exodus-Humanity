# PREP checkpoint - 28 December 2026 (Asia/Calcutta)

**Later Docker update:** The user started and authorized existing Docker Desktop. Local PREP container setup/lifecycle/native parity now pass; see [Docker report](../../technical-research/PREP_Docker_Profile_Report.md). WSL remains default; no global settings changed. Earlier blocked-container statements below describe the initial checkpoint and are superseded. R0 still requires user acceptance.

Native PREP is complete for review: 43 final suite checks, 22 Windows command outcomes and five two-instance cycles pass. Work is uncommitted on feasibility/science-prep at base 2bc861d55890b261e8c8b4328c9bcd7a9a3e472a. R0 has not started; no new science, production, cloud, commit, merge or push.

Read the [handoff](PREP_Codex_Handoff.md), [report](../../technical-research/PREP_Environment_and_Launchers_Report.md), [matrix](../../technical-research/PREP_Test_Matrix.md) and [runbook](../../../../scripts/feasibility/science/README.md). They preserve commands, source identity, environment, the exec-identity failure and verified recovery, current capabilities and review gates.

Use science-run.bat for the current headless legacy service, science-test.bat --suite unit or all, and science-stop.bat for owned cleanup. Scientific contracts and Test Bench belong to later stages. Optional container qualification was initially blocked; after the user started Desktop it passed22checks, with native43checks also passing. The agent did not start a daemon. Preserve older Linux clones and failed runs. Inspect live Git/process state before acting; user acceptance of PREP remains pending.
