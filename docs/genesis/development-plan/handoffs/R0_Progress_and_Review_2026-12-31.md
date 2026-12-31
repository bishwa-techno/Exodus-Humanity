# R0 progress and review â€” 31 December 2026

## Current state and recommendation

The 00B Docker evidence remediation passed before R0 implementation. R0.1â€“R0.6 bounded implementation is delivered under `prototypes/science-platform/` and the existing feasibility launchers. **Ready for R0 user/Ari review; overall R0 acceptance is not closed.** Manual interactive visual acceptance remains **NOT RUN**. Do not begin R1/R2 automatically.

Branch `feasibility/science-r0`, base/current HEAD `15c8ca7d4edc530014ecf6d3c6e9fb80e9ae69fd`. Source is uncommitted, fingerprint `d86da097b55b2057bdc2033880d4caf922be63346984f7363e630d9586ae186b`. No commit, merge, push, production code or cloud provisioning. The fingerprint covers declared managed runtime/fixture/schema/viewer bytes and HEAD; documentation is reviewed through the working diff, not included in that source fingerprint. Preserve all uncommitted/untracked work, including the user-supplied 00B prompt. No missing required reference documents were found.

Read the newer R0 execution prompt, common execution contract, v0.3 architecture package, stage plan v0.2, [working DEC-01â€“05](../../decisions/R0_Working_Decisions_DEC01-05.md), [architecture addendum](../../architecture/Genesis_Scientific_Services_Architecture_v0.3/06_R0_Implementation_Addendum_2026-12-31.md), [plan addendum](../R0_Execution_Addendum_2026-12-31.md), and [foundation runbook](../../../../prototypes/science-platform/foundation/README.md). The old R0 prompt and prior PREP-R handoffs remain historical. The current user explicitly authorized remediation **then R0**, overriding the remediation template's intermediate approval stop; R1/R2 remain unauthorized.

## Implementation by package

| Package | Delivered and observed | Acceptance |
|---|---|---|
| R0.1 | Finite SI f64 quantities, seven checked dimensions, separate semantic types, conversions, checked vector/point operations, typed errors. Rust compile-fail checks reject energy+torque and point+point. | Automated PASS |
| R0.2 | Static right-handed inertial translations, guarded frame/time operations, relative subtraction before f32, immutable projection. | Automated PASS; manual frame UI NOT RUN |
| R0.3 | Canonical signed i64 seconds strings plus normalized nanos, checked i128 duration, pre-epoch support, bounded local f64 interval, exact cross-language fine deltas. | Automated PASS |
| R0.4 | Bounded typed world/definition/snapshot/registry, representation and material descriptors, relationship integrity, validity, explicit/automatic/hybrid fixture selector, request/result/scenario/event/transfer metadata, strict version/field policy and independent boundary readers. No solver/commit. | Automated PASS |
| R0.5 | Independent S01â€“S08 analytical/synthetic fixtures, comparator, recorded Rust reports and six-panel Canvas inspector. Deliberate mismatch remains visibly red despite expected harness success. | Headless PASS; manual visual acceptance NOT RUN |
| R0.6 | Required registered suites, raw source/build identity, direct Docker artifacts/codecs, explicit delegation, owned loopback launch/status/stop, immutable serving and stale-source refusal. | Automated PASS; R0 review pending |

New directories: `prototypes/science-platform/foundation/` (`src`, `tests`, `fixtures`, `schemas`, `dotnet`) and `prototypes/science-platform/visual-foundation/`. Scripts added: scoped `evidence.py`, publisher tests, `r0.py`, `r0_server.py`, `r0_docker.py`, immutable-snapshot tests and Windows readiness helper/tests. Existing manifest/controller/bridge/suite/container staging and runbooks were extended. Outputs stay under ignored `.local`; the separate foundation lockfile reuses the cached pinned serde/serde_json dependency set. Existing legacy algorithms, Python/SciPy references, lockfiles, root AGENTS, product baseline and original architecture contents are preserved. Production `src/` and `tests/` are unchanged; experimental tests remain managed with the prototype.

## Final commands, identity and counts

Final gate: `docs/genesis/technical-research/evidence/runs/r0-final-20261231T140959Z/summary.json`, `commands.json`, `review-proof.json` and command logs. Every command below captured its actual exit code. All final runtime checks use source `d86da097b55b2057bdc2033880d4caf922be63346984f7363e630d9586ae186b`.

| Command phase | Actual exit | Wall seconds | Gate log |
|---|---:|---:|---|
| wsl-all | 0 | 65.594 | `wsl-all.log` |
| docker-all | 0 | 139.110 | `docker-all.log` |
| visual-start | 0 | 4.015 | `visual-start.log` |
| browser-smoke | 0 | 5.000 | `browser-smoke.log` |
| visual-status | 0 | 0.907 | `visual-status.log` |
| visual-stop | 0 | 0.453 | `visual-stop.log` |

Native all: **224 PASS, 0 FAIL/ERROR/BLOCKED/SKIP**, run `prep-20261231T141002Z-694fbb`, runner duration 64.119 s. This includes **19 internal Rust tests** (9 primitive/time, 8 contract/property tests, 2 compile-fail doctests), fmt/clippy and the unchanged legacy checks. Internal Rust assertions are grouped under one command check in the top-level count; do not double count them. The visual adapter has 9 Node cases plus catalog/source/lifecycle/immutability checks (16 registered checks). Windows readiness has three infrastructure unit cases, and transaction-bound cleanup has one; these are not scientific validations.

Docker all: **244 executed PASS checks**, run `prep-r-container-20261231T141106Z-e758b5`. **162 direct container checks; 82 explicitly delegated checks.** No unavailable suite was silently counted as passing.

| Suite | Checks | Execution location |
|---|---:|---|
| shared-unit-via-wsl | 64 | WSL / Windows delegation |
| reference | 22 | direct Linux container |
| integration | 21 | direct Linux container |
| shared-regression-via-wsl | 2 | WSL / Windows delegation |
| docker-recovery | 8 | direct Linux container |
| contract | 23 | direct Linux container |
| foundation-reference | 88 | direct Linux container |
| visual-fixture | 16 | WSL / Windows delegation |

The Docker delegated unit count includes its unit-only no-service assertion; native `all` also includes integration and therefore omits that extra assertion. Different aggregate totals are expected and do not imply identical work in both runtimes. Python reference generation/codec and Windows Node are not claimed to execute in Docker. Direct container R0 checks execute Rust and .NET, verify canonical fixture hashes and image artifact hashes, and compare native/container reports semantically. Legacy host still identifies as PREP; the manifest's R0 stage does not promote that host into a production Calculation Service.

Image ID `sha256:e5ac24679f8458f9ac78991a16ce4e3f5308f2e9a7aa95e3c2bbb921f716f548`. Official existing runtime base `mcr.microsoft.com/dotnet/aspnet:10.0.12-noble@sha256:0fa044f682cb7d93a5a90401a00c626c66f7b00b86922be9441f869eae039f80`. Runtime remains non-root 10001, read-only, no source mounts, loopback publication, cap-drop-all/no-new-privileges, 2 CPUs/512 MiB, bounded tmpfs/PIDs/logs. Payload files are read-only and their directories traversable. Actual artifact hashes are in the image receipt/context provenance and direct R0 container checks. Linux artifacts were built offline using Rust 1.91.1 and .NET SDK 10.0.401; WSL Python 3.12.3, existing Windows Node 24.11.1, Windows Python 3.11.9. No new framework, SDK or scientific dataset was installed.

Environment: existing Ubuntu 24.04.5 LTS WSL2, x86_64, kernel 6.6.87.2-microsoft-standard-WSL2, 6 logical CPUs and 6,068,964 KiB guest memory. Docker Desktop's existing Linux context is explicit. These are local experimental measurements, not production hosting or performance approval.

## F01â€“F12 expected/observed matrix

All entries below refer to `prep-20261231T141002Z-694fbb` unless a container/browser path is specified. Commands are `science-wsl.bat test --suite all` and `science-docker.bat test --suite all`, both actual exit 0. Individual cases and diagnostics are in the registered suite result JSON and `r0-contract.json` / `r0-foundation-reference.json`. No fixture threshold was substituted for legacy reference criteria.

| Gate | Test IDs / evidence | Expected and observed | Status |
|---|---|---|---|
| F01 | `math::tests::conversions_and_semantics`, `dimensions_checked`, compile-fail doctest | 1 km â†’ 1000 m; 0 degC absolute â†’ 273.15 K; delta 10 degC â†’ 10 K; incompatible unit/semantic/dimension, division zero and overflow reject. Observed assertions match. | PASS |
| F02 | `vector_checks`, `point_displacement`, `projection_preserves_detail`; frame mutations | 3-4-5 norm = 5; x cross y = +z; zero normalization/nonfinite reject; frame/time mismatch reject; 10^12 m + 0.25 m projects to 0.25 versus naive f32 zero; input unchanged. | PASS |
| F03 | `time::tests::*`, deterministic time properties, `codec-parity-s03-time.json`, Node exact-time case | Age 31557600000000000 s retains delta 1 ns and 1000000 ns in Rust/Python/.NET/browser. Carry/borrow, pre-epoch, noncanonical text, fraction range and overflow tested. | PASS |
| F04 | Registry test; eight codec parity cases; duplicate/missing/unknown-field mutations | Stable entity/state references and owned typed representations; duplicate/missing IDs, nested unknown fields and omitted required nullable fields reject. World definition and snapshot views remain coherent and immutable. | PASS |
| F05 | Expired/future component, frame/time mutation cases; validity functions | Expired/reversed interval, missing state/frame and incoherent time produce typed rejection; no stale value silently qualified. | PASS |
| F06 | S06 cases, `immutable_context_and_explicit_sources`, `nested_aggregates_and_multiple_field_views_count_once` | Explicit/auto/hybrid source sets match; unknown required field, duplicate physical source and both immediate/transitive aggregate inventory reject. Multiple field representations count once with explicit precedence. | PASS |
| F07 | Model validation; unavailable-model/bad-budget trials; scenario/event descriptor test | Version/regime/fidelity/SI/frame/assumptions/evidence required; unknown model and unbounded budget reject; known unimplemented science returns unavailable, scenario execution unsupported. | PASS |
| F08 | Immutable registry/request and transfer tests; S08 | Base revision/input unchanged; 100+10 kg â†’ 95+15 kg accepted proposal; 95+16 rejected E_BALANCE. No commit API exists. | PASS |
| F09 | S05 ordered samples, nonmonotonic/expired mutation, scenario/event metadata test; Node playback bound | Strict increasing exact samples inside validity; no extrapolation past last sample; invalid order rejects; event is only a candidate descriptor. | PASS |
| F10 | S04 strict codecs, registry/relationship/material validation | Planet, atmosphere/ocean zones, six geological regions, bounded field/network and hypothetical ecology descriptors load; material unknown remains null, not zero. No climate/biology calculation. | PASS |
| F11 | Independent generation checks, analytical ellipse invariant/acceleration, near-zero and deliberate-mismatch cases | Reference regeneration agrees within declared 1e-12 abs + 1e-12 relative f64 tolerance; IDs/time integers exact. Actual=2/reference=1 mismatch is detected, negative tolerance/unit mismatch rejected. | PASS |
| F12 | Required suite result files, direct container reports, source mutation/immutable-serving check, Windows readiness and cleanup tests | Nonempty actual dispatch and source-bound receipts; 224 WSL and 244 Docker-profile checks pass; edited fixture changes identity, old bytes remain immutable and stale restart refuses. Cleanup cannot stop a newer transaction. | PASS |

Representation descriptors are owned by the stable entity/state reference at schema v1, rather than being independently persisted objects. Registry definition/snapshot methods expose that ownership; no database/version migration implementation is implied. `sum_of_declared_mass_entries_kg` is a codec summary of entries, **not a physical aggregate mass** (composites include parent and child descriptors). It is checked for finite overflow in all three readers; source accounting uses the separate overlap guard.

## Visual evidence and acceptance

Browser evidence: `docs/genesis/technical-research/evidence/runs/r0-browser-20261231T141328Z/`, six PNG screenshots, DOM captures, stderr and `summary.json`. Installed Chrome headless, 1280Ã—1000, no browser download, isolated ignored user profile. All six panel loads and active-panel/readiness checks passed; screenshots were reviewed for the corrected labels/clipping, actual synthetic arrows and conspicuous mismatch. These are genuine rendered screenshots, **not manual interactive acceptance**. DOM captures retain raw diagnostics below the initial viewport.

| Gate | Automated observation / screenshot | Manual result |
|---|---|---|
| V01 | `objects.png`: synthetic bodies, axes, selected raw-data section, physical distance and exaggerated markers | NOT RUN |
| V02 | `frames.png`: relative landmark and raw expected/computed coordinates; exact time data; immutable adapter check | NOT RUN |
| V03 | `trajectory.png`: recorded circle, play/pause/step/scrub controls; adapter exact end boundary | NOT RUN |
| V04 | `context.png`: hybrid actual resolved sources, correctly labeled m/sÂ² arrow, exclusions and explicit unknown data | NOT RUN |
| V05 | `systems.png`: schematic region hierarchy and complete data/relationship table below the viewport | NOT RUN |
| V06 | `validation.png`: immediate red deliberate mismatch; typed negative diagnostics, separate harness status | NOT RUN |
| V07 | 9 Node cases plus owned asset/source/start/stop checks; Windows exact-identity readiness; 6 Chrome panel smokes | NOT RUN: user interaction, resize and console/network review |

The inspector is fixed-scale; plot units are logical canvas coordinates, resized with the browser. At the true S01 distance scale the moon and planet-a markers/labels overlap; use the selector to inspect each raw object. Marker size is exaggerated, never a physical radius claim. This small tool is not the full R1 label/animation/UI bench. In validation, expected VALID refers to a well-formed comparator operation; a red MISMATCH remains numerical disagreement even when that expected negative case passes the harness.

## Timings and payload sizes

From the actual independent codec parity cases. Times include subprocess startup and all three readers; they are not a production latency or throughput target. No GPU/thermal/performance qualification is inferred.

| Fixture | Canonical bytes | Three-codec elapsed seconds |
|---|---:|---:|
| s01-solar.json | 9076 | 0.096681 |
| s02-frames.json | 1043 | 0.095566 |
| s03-time.json | 854 | 0.088071 |
| s04-composite.json | 16005 | 0.097668 |
| s05-trajectories.json | 18574 | 0.097787 |
| s06-context.json | 12762 | 0.094766 |
| s07-trials.json | 5207 | 0.089040 |
| s08-transfer.json | 1021 | 0.087759 |

## Remediation history, retained failures and preservation

See `R0_Preflight_Docker_Remediation_2026-12-31.md` and `r0-evidence-remediation-20261231T130810Z/gate-result.json`. Scoped publisher tests passed 8 Windows + 8 WSL; three consecutive complete Docker references passed 22 each; native baseline all passed 87 and Docker baseline all passed 113. Original pre-remediation native all was 79. Original WinError5 failure files and complete temporary JSON are unchanged; final hashes are in this gate's `review-proof.json`. Historical lock owner remains unknown; controlled sharing-handle reproduction is not antivirus attribution. Lifecycle/state publication semantics were not replaced.

Meaningful R0 failures were preserved rather than overwritten: initial source sync refused generated codec bin JSON; only receipt-verified owned build output was archived into ignored storage, and manifest builds now explicitly output to `.local/science/r0-codec`. Early reference preparation failure lacked a declared suite result, so export correctly blocked rather than qualifying incomplete evidence. Subsequent exported failures include new-code fmt/clippy/test-runner fixes, a subprocess source-lock conflict (fixed by in-process viewer lifecycle checks), erroneous boundary-test expectations at integer overflow, strict byte-like comparison of regenerated libm values (changed to the declared numerical reference policy), and nontraversable Docker payload directories (files stay read-only). No earlier scientific acceptance threshold changed.

The first complete browser gate at `r0-final-20261231T140154Z` failed one cold Windowsâ†’WSL connection with ERR_CONNECTION_REFUSED despite successful native readiness. It was not called PASS and its owned server was stopped. The bridge now polls exact loopback identity for at most five seconds, checks current source and uses transaction-bound cleanup on new-start failure; reused instances are preserved. Final gate `r0-final-20261231T140959Z` passed. Nested ancestor/source overlap and codec summary overflow were also corrected with targeted tests. Failed and intermediate source fingerprints remain distinct from the final proof; do not combine their counts as one qualification.

All original documents, historical evidence and unrelated resources are preserved. The historical `user` state on port 5091 is stale metadata, not a current healthy R0 instance; it has not been reset/signaled. The previously observed unrelated ArcadeDB container remains outside this work. No antivirus/trust/firewall/driver/Windows-feature changes, cloud, Kubernetes deployment, SDK upgrade or package-provider substitution was made. Kubernetes remains optional and blocked by its prior TLS interception issue.

## Environment loading and reproduction

From Windows PowerShell:

```powershell
cd D:\Exodus\Exodus-Humanity
git status --short --branch
git rev-parse HEAD
.\scripts\feasibility\science\science-doctor.bat --sync
.\scripts\feasibility\science\science-test.bat --suite contract
.\scripts\feasibility\science\science-test.bat --suite foundation-reference
.\scripts\feasibility\science\science-test.bat --suite visual-fixture
.\scripts\feasibility\science\science-wsl.bat test --suite all
.\scripts\feasibility\science\science-docker.bat test --suite all
.\scripts\feasibility\science\science-visual.bat --source fixture --instance r0-visual
.\scripts\feasibility\science\science-status.bat --instance r0-visual
.\scripts\feasibility\science\science-stop.bat --instance r0-visual
```

Open the printed URL; it is intentionally a fresh loopback port, not a durable endpoint. The final smoke used `http://127.0.0.1:47259/` and was stopped; do not assume that port remains available. No final review server is intentionally left running. Start Docker Desktop before explicit Docker commands. Launchers supply the pinned environment and return after background readiness; no Node dev server or Ctrl+C wait is needed.

The current native checkout is `/home/genesis/projects/Exodus-Humanity-science-15c8ca7d4edc`, referenced by `.local/science/bridge.json`. If HEAD changes, doctor/sync prepares the corresponding checkout; use its printed path, never reset a previous one. For direct native diagnostics only:

```bash
wsl -d ExodusFeasibility -u genesis
cd /home/genesis/projects/Exodus-Humanity-science-15c8ca7d4edc
export PATH="$HOME/.cargo/bin:$HOME/.local/dotnet:$PATH"
export DOTNET_ROOT="$HOME/.local/dotnet"
export CARGO_TARGET_DIR="$PWD/.local/target-science"
python3 scripts/feasibility/science/controller.py doctor
```

The first line above is run in Windows; subsequent lines are run inside WSL. Prefer supported launchers to raw SDK commands; their output paths, source checks and environment are declared. Do not default-build the new .NET project into the mirrored source tree's bin directory and then remove files to force sync. Inspect any native conflict and preserve user changes.

## Next actions and stop

1. Perform the six-panel manual checklist in the foundation README, including all context modes, circle/ellipse controls, raw values, deliberate mismatch, viewport resize and browser console/network review. Record browser/hardware, screenshots and observations; manual gates currently remain NOT RUN.
2. Review DEC-01â€“05, schema v1, scientific assumptions, fixture tolerances, strict evolution policy and prototype limits. This is fixture/reference verification, not validation of a production orbital, climate, ecological or coupled scientific model.
3. Review the uncommitted changes and final evidence. Commit/merge/push only under a separate applicable user authorization. Do not reset/clean historic evidence or the user's native instance.
4. After R0 approval, plan the approved R1 graphics/animation bench and shared viewer adapter. R2 begins real elementary gravity only after model/error/work budget approval. No automatic transition, cloud provisioning, new platform or Kubernetes trust remediation.

## Final read-only cleanup verification

`r0-final-20261231T140959Z/cleanup.json` confirms the review instance STOPPED, no remaining owned Docker containers or R0 state files, unchanged legacy/production paths, preserved stale historical user metadata and the unrelated ArcadeDB container still exited. Installed Chrome was 159.0.8154.113. Final source fingerprint remains `d86da097b55b2057bdc2033880d4caf922be63346984f7363e630d9586ae186b`. All six screenshot files and the original failed JSON/temp hashes are recorded in `review-proof.json`. `git diff --check` passed; Git reported existing LF→CRLF normalization settings, so future commits may change byte identity and should be followed by source sync/requalification as appropriate.
