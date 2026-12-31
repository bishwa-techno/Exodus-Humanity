# Science feasibility launcher runbook — PREP / PREP-R / R0

## R0-R hardening — 31 December 2026

The current foundation adds a required `hardening` suite to both `all` profiles. Run `science-test.bat --suite hardening` for actual Rust/Python/.NET structural/authority corpus checks, or `science-docker.bat test --suite hardening` for direct Rust/.NET checks inside the restricted image. Complete projections and corpus/schema bytes are checked; scientific authority remains Rust-only. Original fixture/reference/PREP regression tests remain required.

For manual review use `science-visual.bat --source fixture --instance r0r-visual`, then status/stop with that same instance. It displays the current recorded Rust report and shared corpus diagnostics, with separate structural, scientific and harness results and v2 contribution/effect metadata. Open the printed loopback URL. Preserve older user instances. See the [foundation runbook](../../../prototypes/science-platform/foundation/README.md) and [R0-R acceptance handoff](../../../docs/genesis/development-plan/handoffs/R0_R_Progress_and_Acceptance_2026-12-31.md). Automated browser captures do not close manual V01–V07, and no next-stage or production acceptance is implied.

## R0 implementation — 31 December 2026

See the [R0 foundation runbook](../../../prototypes/science-platform/foundation/README.md) for the implemented finite SI/vector/frame/time library, strict typed fixture contracts, independent reference catalog and read-only inspector. New required suites are `contract`, `foundation-reference` and `visual-fixture`; the old `reference` suite remains unchanged. `science-visual.bat --source fixture --instance r0-visual` starts only the owned loopback inspector and prints its URL; `science-status.bat --instance r0-visual` and `science-stop.bat --instance r0-visual` inspect/stop it safely. No persistent Node development server is needed.

Docker directly executes the new Rust/.NET artifact/fixture checks. Its visual adapter suite explicitly delegates to WSL/Windows Node; container UI and full R1 graphics remain unavailable. Manual visual acceptance is tracked separately from automated adapter/headless-browser evidence. The following PREP/PREP-R sections are historical context, not the current R0 feature list. Current approval and outstanding gates are in the dated R0 progress/review handoff.

## PREP-R review update — 28 December 2026

Read the [remediation report](../../../docs/genesis/technical-research/PREP_R_Remediation_Report.md), [matrix](../../../docs/genesis/technical-research/PREP_R_Test_Matrix.md) and [current progress handoff](../../../docs/genesis/development-plan/handoffs/PREP_R_Progress_and_Review_2026-12-28.md) for current results. Historical PREP counts/source paths below are retained as context; the current native pointer is `.local/science/bridge.json`, with prepared checkout `/home/genesis/projects/Exodus-Humanity-science-6869bf200e81` at this checkpoint.

Suites now declare trusted handler, build prerequisites, applicable profiles, required/all policy and order. `all` is derived from that registration; zero checks, unknown handlers, required skips/blocks, missing evidence and failures cannot pass. Native `all` includes the new synthetic infrastructure regressions alongside earlier toolchain/reference/lifecycle/legacy checks. Docker `all` includes explicit shared native unit/regression delegation and its isolated reference/integration/recovery suites. Never interpret delegated checks or static Kubernetes checks as live tests in that runtime.

Current-invocation native results must export successfully with the same source ID and declared suite/log files. An unavailable selection cannot export an earlier successful run as its own result. Test success plus export failure is a non-success qualification, retaining the original Linux evidence location. Ordinary doctor validates versions, venv dependencies/source and actual prepared image/runtime policy without setup or hidden downloads. Windows status distinguishes an older running source.

An existing `user` WSL instance on 5091 was present before PREP-R and preserved. For review, use a separate name/free port rather than replacing it:

```powershell
.\scripts\feasibility\science\science-wsl.bat run --instance review --port 0
.\scripts\feasibility\science\science-wsl.bat status --instance review
.\scripts\feasibility\science\science-wsl.bat stop --instance review
.\scripts\feasibility\science\science-docker.bat run --instance review --port 0
.\scripts\feasibility\science\science-docker.bat status --instance review
.\scripts\feasibility\science\science-docker.bat stop --instance review
```

Source sync reconciles a complete raw-byte managed inventory, including deletions/renames and YAML/config inputs, with conflicts refused and a lock shared by application/build/test/start. Unexpected native edits, partial transfers or pending source transactions block execution. Backups/audit remain under native `.local/science/sync-transactions`. Explicit rollback, only after reviewing the journal and while its before/after bytes still match:

```bash
cd /home/genesis/projects/Exodus-Humanity-science-6869bf200e81
python3 scripts/feasibility/science/snapshot_recover.py --root "$PWD"
```

No reset/clean or arbitrary deletion. Pending lifecycle operations are reported ATTENTION; `stop` reconciles proven-owned resources and otherwise returns a blocker with records retained. Missing supervisor descendant proof is not STOPPED. Native detached startup uses a short reaped launcher and an authorized supervisor; Docker journals intended identity before create. Older live user services remain untouched unless explicitly selected for stop/rebuild.

### Optional Kubernetes is blocked

`science-kubernetes.bat` is a thin shortcut to the same command family, but its application/setup profile is unavailable: Windows kubectl received a Norton-generated untrusted certificate for the local API. The approved single kind node was Ready internally, then was removed. No antivirus/trust/TLS-bypass change. See the [ADR](../../../docs/genesis/technical-research/PREP_R_Kubernetes_Feasibility_and_ADR.md) for pinned tools, measurements and exact unblock criteria.

```powershell
.\scripts\feasibility\science\science-kubernetes.bat doctor
# BLOCKED/exit 2, read-only; no cluster auto-created.
.\scripts\feasibility\science\science-kubernetes.bat status --instance demo
.\scripts\feasibility\science\science-kubernetes.bat cluster-delete
# Explicit repeated owned-cluster teardown is safe.
```

`cluster-create` is separate from application start/stop and currently fails closed pending reviewed resumed qualification. Node/config/template/adapter static presence is not deployment or scientific parity proof. Pure unit delegation can run without a cluster; blocked Kubernetes `all` cannot fall back to it and report qualification. WSL and Docker remain the usable profiles. The R1 science visual remains unavailable; existing browser rendering is independent.

28 December 2026. This is the one continuing lifecycle entry point for the staged Science Simulator experiments. It currently exposes only the existing 01B legacy host and fixed-central-mass Rust worker. The Scientific Calculation/Simulation Services, R0 contracts and R1 Test Bench are not implemented.

## Everyday Windows commands

### Separate environment launchers

Double-click `science-wsl.bat` for native WSL or `science-docker.bat` for Docker containers. Both default to `run`, verify readiness, start the current headless fixture in the background, print its endpoint and pause so the output remains visible. Closing that console does not stop the service. Docker Desktop must already be running for Docker commands. WSL remains the default of the original launchers.

For terminal use, give an explicit action (no pause):

```powershell
.\scripts\feasibility\science\science-wsl.bat doctor
.\scripts\feasibility\science\science-wsl.bat run
.\scripts\feasibility\science\science-wsl.bat status
.\scripts\feasibility\science\science-wsl.bat test --suite all
.\scripts\feasibility\science\science-wsl.bat stop

.\scripts\feasibility\science\science-docker.bat doctor
.\scripts\feasibility\science\science-docker.bat run
.\scripts\feasibility\science\science-docker.bat status
.\scripts\feasibility\science\science-docker.bat test --suite all
.\scripts\feasibility\science\science-docker.bat stop
```

Both support the existing actions/options, including `logs`, `--instance demo`, `--port 0` and rebuild options. Each fixes its profile and rejects a conflicting `--profile` argument. They are shortcuts to the same bridge/controller/manifest, with no separate lifecycle implementation. Default endpoints: WSL `http://127.0.0.1:5091/health`, Docker `http://127.0.0.1:5092/health`. They can coexist; stop each using its matching launcher and instance name.

### Visual test available now

The earlier browser rendering POC is available independently of either science environment:

```powershell
.\scripts\feasibility\browser-visual.bat
# From a second terminal, when finished:
.\scripts\feasibility\browser-stop.bat
```

It builds and opens a browser selection screen for the JS/WebGPU and Rust/WASM scenes. Select each scene and try dragging to orbit, zooming, resizing and the scene's available recreation/device-loss controls. Keep the launcher console open while viewing. This is the existing illustrative rendering POC: it does not display results from the WSL/Docker science endpoint or establish science-service visual parity. No science service needs to run for this test. The R1 Scientific Test Bench and recorded-science playback remain unavailable; `science-visual.bat` reports that explicitly. See the [platform visual-testing guide](../../../prototypes/platform-feasibility/README.md) for Android and additional rendering commands.

### Original action launchers

From `D:\Exodus\Exodus-Humanity`:

```powershell
.\scripts\feasibility\science\science-doctor.bat
.\scripts\feasibility\science\science-start.bat
.\scripts\feasibility\science\science-status.bat
.\scripts\feasibility\science\science-test.bat --suite unit
.\scripts\feasibility\science\science-test.bat --suite all
.\scripts\feasibility\science\science-run.bat
.\scripts\feasibility\science\science-logs.bat --component legacy-orbit-host
.\scripts\feasibility\science\science-stop.bat
```

`start` returns after verified readiness; it does not hold the terminal open. `run` starts the whole current implemented set and reports HEADLESS with an API endpoint, manifest, source/build identity, log location and exact stop commands. The Rust worker is ready on demand; it is not an idle persistent science engine. `status` reports source/identity mismatch explicitly. Repeated start reuses the same healthy matching instance; repeated stop is safe. An incompatible live instance requires explicit stop or `--rebuild`, not silent replacement.

Default legacy port is 5091; use `--port 0` to allocate an available loopback port, or choose another unprivileged port. Occupied ports fail without terminating their owners. `--instance demo` provides a separate named user instance. Include the same instance name in status/stop/logs commands. Startup/stop cannot silently fall back to another profile.

Live health and legacy calculation example:

```powershell
$instance = .\scripts\feasibility\science\science-start.bat --port 0 | ConvertFrom-Json
$endpoint = $instance.components[0].endpoint
Invoke-RestMethod "$endpoint/health"
Invoke-RestMethod "$endpoint/run" -Method Post -ContentType 'application/json' -Body '{"steps":4096,"seed":42}'
.\scripts\feasibility\science\science-stop.bat
```

Executed health response:`{"status":"ok","smokeOnly":true}`. Output is the existing one-orbit fixture, not a new scientific API contract or full orbital POC.

## Equivalent native Linux commands

The prepared checkout is`~/projects/Exodus-Humanity-science-2bc861d55890`. Doctor prints the current path. Windows and bare native commands use the same local workspace namespace via generated metadata:

```bash
cd ~/projects/Exodus-Humanity-science-2bc861d55890
python3 scripts/feasibility/science/controller.py doctor
python3 scripts/feasibility/science/controller.py start --port 0
python3 scripts/feasibility/science/controller.py status
python3 scripts/feasibility/science/controller.py test --suite unit
python3 scripts/feasibility/science/controller.py test --suite all
python3 scripts/feasibility/science/controller.py run
python3 scripts/feasibility/science/controller.py logs --component legacy-orbit-host
python3 scripts/feasibility/science/controller.py stop
```

The thin Windows wrappers invoke bridge.py; only source transport differs. The same controller, manifest, supervisor, tests and ownership rules run natively. Default profile`wsl`means native Linux execution when called inside WSL. `--profile container` selects the qualified local Docker Desktop adapter below. A stopped daemon is not started automatically.

## Tests and honest unavailable capabilities

- `unit`: offline launcher validation, Rust fmt/clippy/tests and existing host terminal-publication assertions; no API service is started, and existing user instances are unchanged.
- `reference`: existing pinned SciPy/analytical reference, pytest and pip-check. Scientific inputs/equations/tolerances are unchanged.
- `integration`: unique isolated managed instances, not the default user instance. Lifecycle, occupied ports, stale/forged identities, rollback, active-worker cleanup, synthetic registration and source mismatch checks.
- `regression`: reused 01B host/job tests, each managing its own bounded instances.
- `all`: all four available mandatory suites above. Container parity and missing scientific suites are listed separately, never counted as passes.
- `contract`, `visual`, `scenario`, `agent`currently return NOT AVAILABLE (exit3). Unknown profile/error is BLOCKED (exit2), failed tests exit1, successful commands exit0. Successful negative tests do not mean an unimplemented feature passed.

`science-visual.bat --source fixture|live|reference`currently reports NOT AVAILABLE. The Science Test Bench belongs to R1; no new recorded scientific playback or GPU observation is claimed. Existing`browser-visual.bat`still serves the separately labelled earlier renderer; it is not managed or stopped by the science lifecycle. A synthetic registration HTML route exists only for extension tests and is not the Test Bench.

Test results and concise counts print under Linux`.local/science/evidence/prep-*`; Windows test invocations also export bounded, sanitized JSON/logs into`docs/genesis/technical-research/evidence/runs/<run-id>/`. Original private logs remain in Linux. `export.json`records original/sanitized hashes. Runtime launch specs/PID records, environment, keys and caches are not exported. Build/service logs are bounded; service log rotation retains at most three 512 KiB files per component.

## Setup versus normal launch

Existing tools are reused: dedicated ExodusFeasibility Ubuntu 24.04.5LTS WSL2, Rust 1.91.1, .NETSDK 10.0.401, LinuxPython 3.12.3 and the approved scientific venv. WindowsPython 3.11.9/Node 24.11.1 remain available. LinuxNode is absent and no PREP bench requires it. Doctor performs read-only version/path/port/readiness checks and does not install a missing Rust toolchain.

`science-doctor.bat --sync`is an explicit source-preparation step. Normal start/run/test/visual transport the reviewed source if needed; they do not install/update SDKs or packages. Current source is bundled from the active reviewed branch into a new per-commit native checkout, then only declared source files are hash-checked/applied. Unexpected Linux edits abort sync. The older dirty 01B checkouts are preserved. The working scientific venv is reused via an ignored symlink rather than reinstalled. No build outputs are placed on/mnt/d.

Default builds use input/output hash receipts and skip unchanged tasks. `science-start.bat --rebuild`forces declared build commands, still allowing language caches. `science-start.bat --clean-rebuild`builds from a new native checkout/output tree with the same reviewed source and cached prerequisites. It deletes no old tree, does not reset Git and does not claim a clean OS/uncached tool installation. Bare Linux start/run supports the same flags.

Machine-local source pointers/build receipts are under ignored`.local/science`. Runtime state/logs are in the experimental user's`.local/state/genesis-science/<workspace>/instances/<name>`. Process identity includes UID, boot, PID start time and exact command; readiness additionally verifies socket ownership and local instance/source/config response. Stable exec identity avoids the observed transient empty/proc cmdline race. Stop uses pidfd signalling, scoped supervision/subreaping and bounded cleanup; it does not kill by global name, terminate a distro or remove unrelated containers.

Run one source-sync/build command at a time per checkout. Running user and isolated test instances may coexist; same-instance lifecycle operations are locked and report busy rather than double-start. Logs/state for earlier runs remain for review; cleanup/retirement should be explicitly scoped. No permanent service manager, firewall/antivirus setting, Windows feature, global WSL configuration or cloud deployment was changed.

## Extending later stages

The checked-in manifest is`prototypes/science-platform/manifest.json`. For a new accepted stage:register source roots/extensions, build task arrays and input/output fingerprints, component ID/maturity/dependencies/command/environment, loopback health/identity and capability/API entries, suites and visual routes. Keep command arguments as arrays; no shell interpolation. Implement only approved capabilities; unsupported suites remain unavailable. Every service must return the local identity tuple instance/source/config/component; fixture/live/reference source remains explicit.

`prototypes/science-platform/fixtures/registration.json`demonstrates extending a manifest with a synthetic component, suite context and UI route without changing any .bat wrappers. Its default set is synthetic-only and used explicitly by tests. Normal launches never substitute it for the legacy service. To add a real visual, register its component/route and source semantics after R1 acceptance; `run`and`visual`then use the same lifecycle.

The optional Docker profile was subsequently qualified after the user started and authorized the existing Docker Desktop runtime. WSL remains the default; see below. No daemon/global settings were changed.

After PREP review, invoke R0 with the common execution contract. No automatic stage transition or production approval follows from these launchers.


## Local Docker profile - 28 December update

From the Windows repository root:

```powershell
.\scripts\feasibility\science\science-doctor.bat --profile container
.\scripts\feasibility\science\science-run.bat --profile container
.\scripts\feasibility\science\science-status.bat --profile container
.\scripts\feasibility\science\science-logs.bat --profile container
.\scripts\feasibility\science\science-test.bat --profile container --suite all
.\scripts\feasibility\science\science-stop.bat --profile container
```

Default health URL: `http://127.0.0.1:5092/health`. Existing `POST /run` accepts `{"steps":4096,"seed":42}`. `run` starts in the background and prints the endpoint and stop command. It is headless until R1. Use `--instance demo --port 0` for an independent instance/free port, and the same profile/instance to stop it. No silent profile fallback.

Native command equivalent: `python3 scripts/feasibility/science/controller.py status --profile container`. The approved WSL distro has no Docker socket/integration: generated private metadata delegates via Windows Python Interop to the same adapter. WSL integration/network settings remain unchanged. Default native lifecycle still runs entirely in Linux.

Setup reused Docker Desktop's existing `desktop-linux` local named-pipe context and Linux engine, pulled a digest-pinned official ASP.NET 10.0.12/Ubuntu 24.04 runtime, and installed only pinned GNU time in that image. Only prepared Linux host/worker artifacts enter the build context: no SDK, source, scientific venv, secrets or host mounts. Normal starts reuse a source-matching image receipt. Changed source builds a new local image with cached runtime layers. Missing reviewed base blocks rather than silently pulling it; restoration is a separate approved setup task. `--rebuild` restarts the owned instance from current artifacts; `--clean-rebuild` uses Docker `--no-cache`, without deleting/pruning images or native trees. Neither establishes clean-OS reproduction. Run only one source-sync/image-build at a time.

The non-root container uses a read-only root, 64 MiB writable temporary filesystem, two CPUs, 512 MiB memory/no additional swap, 64 PIDs, dropped capabilities, no-new-privileges, init and local logs limited to three 512 KiB files. No sockets or host mounts. Its private bridge listener binds container interfaces under an explicit Docker-only marker guard; Windows host publication is exclusively `127.0.0.1`. Native host binding remains loopback. This is experimental runtime compatibility, not production hardening or sizing.

Container `all` executes isolated Docker lifecycle/policy/native-parity/reference checks. `integration` omits the independent reference; `reference` includes it with runtime checks. `unit` delegates to the shared no-service WSL unit/toolchain suite; `regression` explicitly delegates to the existing native 01B suite. They do not claim the full Python fault-fixture regression inside this minimal image. Also run default `science-test.bat --suite all` for the full native suite. Future scientific suites/visuals remain unavailable.

Private receipts and ownership records: `.local/science/docker`. Container test evidence goes directly into `docs/genesis/technical-research/evidence/runs/`. Stop checks immutable ID, image ID, creation timestamp, exact name and workspace/stage/run labels before stopping/removing that one container. Exit state/bounded logs remain. No pruning, global process kill, unrelated cleanup, daemon startup or settings changes. See the [Docker report](../../../docs/genesis/technical-research/PREP_Docker_Profile_Report.md).
