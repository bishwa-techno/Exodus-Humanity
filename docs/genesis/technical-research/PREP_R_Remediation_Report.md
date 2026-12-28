# PREP-R remediation report — 28 December 2026

## Review disposition and source identity

**Gate A: ACCEPTANCE RECOMMENDED. Gate B: BLOCKED for live Kubernetes application qualification.** Kubernetes is optional under the supplied prompt and does not prevent consideration of R0 after mandatory remediation passes and the user accepts PREP. R0 was not executed.

Started from the reviewed `feasibility/science-prep` HEAD `6869bf200e81b1904f46de48a50cb0a8d6f00c06`, with only the supplied remediation prompt untracked. Work is isolated on `feasibility/science-prep-r`; current HEAD remains that SHA, with uncommitted source/docs/evidence. No reset, clean, commit, merge or push. Final executable-source fingerprint: `b7714ccd26611a256703e1b29251b7cdcf28e9194c0347c5f338c2ba07ec00c8`. Final prepared image: `sha256:08cba244d05ace76fd716e675b3ea5b508fb1f534a683edb6957b8abaf641053`.

The initial WSL user instance on port 5091 (recorded PID 400, prior source `e5929aaf…`) was preserved, as was the unrelated stopped ArcadeDB container. All remediation test instances and the temporary kind cluster were cleaned up. Saved live-state evidence, rather than a general promise about subsequent user activity, defines this checkpoint.

## Findings, corrections and regressions

Historical reviewed code was exercised in disposable roots: PR-01 returned PASS with zero checks; PR-02 retained a removed managed source after the second same-commit sync; PR-03 mocked creation followed by capture failure requested no cleanup and reported STOPPED. No actual process was created for the historical PR-03 reproducer. See [baseline reproductions](evidence/runs/prep-r-20261228T154231Z/baseline-reproductions.json).

| Finding | Correction | Regression evidence |
|---|---|---|
| PR-01: unimplemented/zero-test suite can pass; hardcoded all | Explicit trusted handler registry; manifest declares prerequisites, profiles, inclusion, requirement and order. All selection derives from applicable registered entries. No runtime imports or shell commands from a supplied manifest. Zero assertions, missing handlers, required skips/blocks, errors and unexpected successes cannot pass. Justified optional skips are distinct. | Synthetic registered suite runs directly and via all; missing handler, zero assertions, failure/exception, required skip/block/expected failure and unexpected success return non-success. Profile-specific selection and future unavailable suites tested. |
| PR-02: stale source after deletion | Complete raw-byte inventory shared by Windows capture, Linux sync, verification, builds and staging. Reconcile prior/current inventories including removed roots; reject conflicts, symlink paths, unexpected/partial/tampered archives and mid-transfer Windows changes. One lock coordinates sync/build/test/start. | Add/modify/delete/rename, synchronized untracked removal, native-edit/unrelated-file preservation, policy-root removal, symlink escape, tampered/partial transfer, controlled concurrent sync, clean-clone deletion and byte parity tests. |
| PR-03: creation before recoverable ownership | Pending instance/component journal precedes creation. Native supervisor records bootstrap identity and cannot spawn a worker before authorization. Short reaped launcher replaces abandoned background Popen handles. Worker birth/pidfd and unconditional supervisor cleanup cover later failures. Docker journals intended name/run/labels/image before create and reconciles success followed by return/inspect/write/interrupt failure. | Real isolated native capture/publication/interruption/second-component failures; new-controller pending discovery; supervisor-death refusal; active-worker stop; warning-free start/stop. Real Docker creation/inspect/publication/interruption failures, forged labels, context guard and no-survivor checks. |
| PR-04: shallow doctor | Validate active Rust/.NET versions, Python minimum, scientific venv Python/dependency pins and pip check, complete source inventory, actual local engine/context, prepared image identity and active instance runtime policy. Windows distinguishes current source from last applied/running source. No installation or sync from ordinary doctor. | Wrong SDK, old Python, missing venv and missing actual image despite receipt return BLOCKED. Existing read-only doctor regression retained. |
| PR-05: swallowed export failure / subprocess warnings | Missing evidence pointer/summary is an error; bridge qualification returns non-success if export fails even when tests pass, preserving original evidence location. Per-suite result files, ordered checks, timing/commands/count categories retained. Nested test timers restore outer deadlines. | Mocked child-success/export-failure returns exit 2; missing-pointer exporter nonzero; controlled start/stop produces no ResourceWarning. Existing command pipes are closed/reaped; no warning suppression. |

## Source transaction and lifecycle details

`snapshot.py` validates the reviewed roots/extensions/names and exact file bytes. CRLF/LF are not silently normalized: Windows transfers exact bytes, while baseline Git bytes are used only to establish whether an existing native file is an unchanged approved baseline. Snapshots also include JSON/YAML/config deployment inputs. Metadata and archives must agree with the incoming manifest policy.

Application is staged with backups and a pending transaction. A mixed or interrupted tree cannot be advertised as ready or used by a build. Explicit `snapshot_recover.py --root <native-checkout>` rolls back only when current bytes match the journal's before/after values and all backups verify; a new user edit blocks recovery. Audit files remain. A fresh clean-build clone removes baseline managed paths absent from the reviewed snapshot before verifying complete identity. Artifact staging copies declared outputs only and refuses unexpected context content; it is not an SDK/source copy.

Build receipts include complete source identity, declared inputs/outputs, pins and actual active Rust/.NET versions. Source updates are serialized with native builds/test transactions/start; one source-sync/image-build operation should run at a time per checkout. A user-owned older service remains visibly outdated rather than silently replaced.

Native pending recovery verifies operation, command, namespace and supervisor identity and requires exit/no-survivor proof. Loss of the supervisor with missing descendant proof reports ATTENTION/BLOCKED; the controller does not invent proof or signal a reused PID. A synthetic negative test explicitly demonstrates this refusal and cleans only its known test child while preserving the unproved-controller record.

Docker pending recovery verifies the local context, unique intended name/run labels, source/image, immutable ID when recorded and creation identity before removal. Creation bounds use Docker engine time; comparison against Windows time was found unsuitable because the clocks differed slightly. No global kill, prune, distro shutdown or unrelated cleanup.

## Final validation

| Layer | Result | Evidence |
|---|---|---|
| Final native full suite | 79 PASS, no mandatory failure/block/skip | [Native summary](evidence/runs/prep-20261228T161747Z-144f0b/summary.json) |
| Final Docker selection | 5 suites PASS / 105 recorded outcomes (54 explicitly delegated native; 51 Docker checks) | [Container summary](evidence/runs/prep-r-container-20261228T161926Z-ea2057/summary.json) |
| User-facing commands, source parity and cleanup | 25 expected command outcomes PASS; source parity and scoped cleanup verified | [Completion index](evidence/runs/prep-r-20261228T154231Z/completion.json) |
| Kubernetes static checks | Included in native unit suite; template/loopback/blocking guards pass | No live application qualification inferred |
| Kubernetes node/runtime attempt | Node Ready internally; Windows TLS blocked; node removed | [TLS diagnosis](evidence/runs/prep-r-20261228T154231Z/kubernetes-tls-diagnostic.json), [node observations](evidence/runs/prep-r-20261228T154231Z/kubernetes-node-observations.json) |

Docker `all` now runs applicable registered suites. Unit/regression handlers explicitly delegate to shared native checks with required exported child evidence; reference/integration/recovery run in isolated Docker fixtures. Do not add nested assertions or delegated reruns into a claim of unique scientific coverage. Original 01B host/job assertions remain nested within their command checks. Scientific reference data, equations, thresholds, physical assumptions and production `src/` are unchanged.

Earlier passing and failed runs remain: initial native 60 PASS (`prep-20261228T153814Z-941265`), the clock-guard failure and verified recovery (`prep-r-container-20261228T154020Z-3f7e54`), corrected targeted recovery (`prep-r-container-20261228T154127Z-b6fe6b`), a 74 PASS/1 FAIL run caused by a test-fixture registry omission (`prep-20261228T160230Z-84e7e0`), and corrected intermediate 75 PASS (`prep-20261228T160411Z-9f2b0d`). Later final source identities are not attributed to those historical runs. The initial historical-reproducer harness needed its missing directory fixture and Windows-mount evidence permissions corrected; these were harness/export setup issues, not hidden runtime passes.

## Optional Kubernetes and remaining scope

See [Kubernetes feasibility/ADR](PREP_R_Kubernetes_Feasibility_and_ADR.md) and [test matrix](PREP_R_Test_Matrix.md). The user approved bounded kind setup, including its privileged node container, but no antivirus/trust changes or TLS verification bypass. Windows sees a Norton-generated untrusted issuer despite matching kubeconfig/node CA. The cluster is removed, the profile is unavailable, and its live suite cannot return PASS by falling back to shared unit/static checks. Prototype adapter/manifests are retained for review; unexecuted deployment/forward/recovery paths are not certified.

No R0 contracts, R1 science graphics bench, new scientific algorithms, production services, cloud, databases, brokers, LLM integration or mandatory microservice decomposition. Prior client sustained/PWA/native/release/browser quarantine, forced blocked-stdin, real-server security/capacity and representative-science limitations remain open. Review Gate A independently of optional Gate B; the user decides formal PREP acceptance and whether to request R0.

Daily native/Docker/Kubernetes availability commands and safe recovery/setup boundaries are in the [launcher runbook](../../../scripts/feasibility/science/README.md) and [dated progress handoff](../development-plan/handoffs/PREP_R_Progress_and_Review_2026-12-28.md).

Complete [managed source hashes](evidence/runs/prep-r-20261228T154231Z/final-source.json) and [changed-file inventory](evidence/runs/prep-r-20261228T154231Z/changed-files.json) are included for review.
