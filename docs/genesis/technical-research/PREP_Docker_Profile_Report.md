# PREP Docker profile qualification - 28 December 2026

The user started Docker Desktop and explicitly requested Docker setup in addition to WSL. The optional local Linux-container profile is now qualified for the existing PREP legacy host/worker fixture. WSL remains the default. No new scientific algorithms, production services, final stack choice or R0 execution follows from this result.

This update supersedes the initial PREP checkpoint's unavailable-daemon/container-blocked statements. User review of PREP remains pending.

## Evidence and results

| Check | Result | Evidence |
|---|---|---|
| Final isolated Docker policy/lifecycle/reference checks | 22 PASS, 0 FAIL | [Container summary](evidence/runs/prep-docker-20261228T145224Z-a647d8/summary.json) |
| Full native suite after Docker changes | 43 PASS, 0 FAIL | [Native summary](evidence/runs/prep-20261228T145328Z-65b932/summary.json) |
| Actual Windows wrappers and bare WSL delegation | 11 expected command outcomes PASS | [Commands](evidence/runs/prep-docker-20261228T143835Z/command-checks.json) |
| No-service unit dispatch | Shared native unit suite, 23 PASS | Included in command evidence; container test command explicitly reports WSL delegation |
| Runtime/image provenance | Matching runtime, pinned base/packages, hashed artifacts | [Image](evidence/runs/prep-docker-20261228T143835Z/image.json), [versions](evidence/runs/prep-docker-20261228T143835Z/runtime-versions.json) |
| Final owned-container cleanup | No remaining owned containers | [Cleanup](evidence/runs/prep-docker-20261228T143835Z/cleanup.json) |
| Unrelated stopped ArcadeDB container | Identity, image, state, mounts and start/finish times unchanged | [Preservation](evidence/runs/prep-docker-20261228T143835Z/unrelated-preserved.json) |

Final source identity for both main suites: `41d19ce88354dfa818844bf2bde5f00ca0b74ad45e01eb9f5ad70811e268eda2`, base commit `2bc861d55890b261e8c8b4328c9bcd7a9a3e472a` plus reviewed uncommitted changes. Branch `feasibility/science-prep`; no commit, merge or push. Earlier native and Docker runs are preserved rather than replaced or summed into these totals.

The 22 container checks prove health/identity and idempotent start, configured/effective cgroup CPU/memory/PID limits and UID, read-only filesystem with writable temporary directory, capability/security options, loopback publication, unchanged independent reference, a valid calculation, native/container scientific-state equality, invalid/oversize/timeout responses and recovery, occupied-port preservation, two-instance isolation, identity-mismatch refusal, readiness-failure rollback, observed active delayed worker before stop, container namespace removal and repeat stop. [Per-check evidence](evidence/runs/prep-docker-20261228T145224Z-a647d8/checks.json).

Parity uses the exact same Linux worker artifact and seeded request: every scientific state field must be equal; runtime measurements are excluded. [Recorded states](evidence/runs/prep-docker-20261228T145224Z-a647d8/native-parity.json). The original SciPy reference file and tolerances are unchanged. A transport-only adapter substitutes `docker exec -i` for worker invocation; its five repeats at each original resolution and invalid-input checks remain intact. This remains a single fixed-central-mass orbit, with no coupled-evolution or long-term stability inference.

## Environment and image

Existing Docker Desktop 4.88.1 / Linux engine 29.7.2, linux/amd64, cgroup v2, six logical CPUs and approximately 5.79 GiB engine memory. Explicit `desktop-linux` context must resolve to a local named pipe; remote contexts are refused. Dedicated ExodusFeasibility WSL/toolchain remain unchanged.

Official base: `mcr.microsoft.com/dotnet/aspnet:10.0.12-noble@sha256:0fa044f682cb7d93a5a90401a00c626c66f7b00b86922be9441f869eae039f80`. Ubuntu 24.04.5 LTS; ASP.NET/Core runtime 10.0.12. Install only GNU time `1.9-0.2build1` through signed Ubuntu repositories; util-linux/setsid `2.39.3-9ubuntu6.6` is inherited from the immutable base. No SDK enters the image. Linux compilation uses the existing pinned native Rust/.NET tools; only worker and host runtime artifacts enter the ignored build context. Artifact hashes are recorded in the image receipt. The base/image remain cached for daily use; no pruning or unrelated resource deletion.

The bounded experiment budget was up to 1 GiB downloads / 2 GiB added disk. Image size is recorded separately; exact wire bytes and total incremental disk usage were not measured and must not be inferred from compressed or shared-layer size. No cloud, daemon installation, Windows feature, WSL integration, firewall, antivirus or trust-store change occurred.

## Isolation and command model

The same eight batch wrappers dispatch explicit `--profile container` to a backend adapter. Default/native commands still use the original controller. Since this WSL distro has no Docker socket/integration, its container CLI delegates through Windows Python Interop using generated private metadata. The tested bare Linux status command returned the same immutable container ID as Windows. No Docker integration setting was enabled.

Non-root UID/GID 10001, read-only root, 64 MiB temporary filesystem, two CPU quota, 512 MiB memory with no additional swap, 64-PID cap, dropped capabilities, no-new-privileges, init process and bounded local logs. No host source/home/socket mounts. Effective cgroup files and filesystem enforcement were checked, rather than relying only on requested flags. [Policy evidence](evidence/runs/prep-docker-20261228T145224Z-a647d8/container-policy.json).

The container binds `0.0.0.0` only inside its private bridge namespace under an explicit Docker-only guard. Host publication is `127.0.0.1:<chosen-port>:5091`; default host port 5092. The native app remains `127.0.0.1`. No host-network mode or global networking change is needed. Docker documents explicit localhost publication and per-container limits in its [port publishing](https://docs.docker.com/engine/network/port-publishing/) and [resource constraints](https://docs.docker.com/engine/containers/resource_constraints/) references; the runtime-only base follows Microsoft's [.NET container guidance](https://learn.microsoft.com/en-us/dotnet/core/docker/introduction).

Owned records include immutable container ID/image/creation time, exact unique name, workspace/stage/run labels, source/config and local health identity. Stop verifies these before SIGTERM/removal; readiness timeout rolls back only the just-created container. Tests keep another owned instance alive during rollback and stop while a delayed worker is visibly active. The stopped container's PID namespace is removed; no broad process or resource cleanup is used.

## Retained failure and limitations

The first image used `COPY --chmod=0444` for the application directory, removing directory traversal permission. Startup exited 155 and reached the readiness deadline. Exact owned-container cleanup succeeded. A disposable diagnostic confirmed permission denial; changing artifact directory permissions to 0555 fixed startup. [Failure/exit evidence](evidence/runs/prep-docker-20261228T143835Z/initial-image-failure.json). Earlier passing Docker runs and the original native exec-identity failure/recovery remain available.

This is local compatibility, effective quota configuration and lifecycle proof. It does not establish memory/PID/CPU exhaustion behavior, production hardening, server capacity, real-cloud or clean-OS reproduction. The full Python fault-worker suite remains qualified natively; it is not packaged in the minimal runtime image. Container `unit` and `regression` commands explicitly delegate to the shared/native suites; container `all` is the 22-check runtime/reference suite. The Scientific Test Bench, contracts, scenarios and agent stages remain unavailable. Prior client sustained/PWA/release/browser-quarantine qualifications and representative scientific/model validation remain open.

## Daily commands and next handoff

See the [runbook](../../../scripts/feasibility/science/README.md). From the repository root:

```powershell
.\scripts\feasibility\science\science-doctor.bat --profile container
.\scripts\feasibility\science\science-run.bat --profile container
.\scripts\feasibility\science\science-test.bat --profile container --suite all
.\scripts\feasibility\science\science-stop.bat --profile container
```

`run` starts the headless legacy endpoint at `http://127.0.0.1:5092`; there is no science visual yet. Stop with the same profile/instance. All experiment instances were stopped at handoff. Inspect live state before further work; preserve uncommitted files and failed evidence. Review PREP, then request R0 separately under the common contract.
