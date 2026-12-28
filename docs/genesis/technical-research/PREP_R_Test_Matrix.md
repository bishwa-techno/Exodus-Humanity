# PREP-R test matrix — 28 December 2026

Final source `b7714ccd26611a256703e1b29251b7cdcf28e9194c0347c5f338c2ba07ec00c8`; HEAD `6869bf200e81b1904f46de48a50cb0a8d6f00c06` plus uncommitted remediation. Status applies only to observed scope. Expected negative-test PASS means a guard refused the unsafe/incomplete operation, not that an unavailable feature works.

| Requirement | WSL/native | Docker | Evidence/scope |
|---|---|---|---|
| PR-01 registered suites, all inclusion and zero-test protection | PASS | PASS | Synthetic dispatcher tests; manifest-derived profile selection; actual future contract/visual/scenario/agent remain unavailable |
| Failure/exception/skip/block/unexpected-success accounting | PASS | PASS shared runner/validated dispatch | Required non-success cannot be accepted; justified optional skips separate |
| PR-02 additions/modifications/deletions/renames, untracked removal | PASS | Consumes same verified snapshot | Raw-byte inventory and disposable source tests |
| User edits, symlink escape, extra/partial/tampered transfer | PASS refusal | Consumes same guard | No unrelated deletion/overwrite |
| Serialized source application/build, interrupted rollback | PASS | Staging under same native source lock | Recoverable journal/backups; conflicting user edit blocks rollback |
| Deleted baseline file absent from clean rebuild | PASS | Declared artifact outputs only | Fresh isolated clone regression; no removed source resurrected |
| PR-03 capture/creation/inspect/publication/interruption failure | PASS | PASS | Pending journals and verified owned cleanup |
| Missing supervisor proof / foreign or forged identities | PASS refusal | PASS refusal | ATTENTION/nonzero; no foreign signal/removal |
| Two-instance isolation, port collision and active-worker stop | PASS | PASS | Original managed tests retained; bounded isolated fixtures |
| PR-04 read-only doctor/pins/venv/source/image validation | PASS | PASS | Wrong/missing versions/resources blocked; no hidden installation |
| PR-05 required export failure | PASS nonzero regression | Native delegation must export | Original evidence location retained; no fabricated replacement result |
| Rust fmt/Clippy/unit, Python independent reference | PASS | PASS reference; explicit native toolchain delegation | Original equations/tolerances unchanged |
| Original host/job regression | PASS nested | PASS explicit native delegation | 29/16 legacy assertions represented by their command checks |
| Full final selection | 79 PASS | 5 suites PASS / 105 recorded outcomes (54 explicitly delegated native; 51 Docker checks) | [Native](evidence/runs/prep-20261228T161747Z-144f0b/summary.json), [Docker](evidence/runs/prep-r-container-20261228T161926Z-ea2057/summary.json) |
| Commands/source parity/owned cleanup | 25 expected command outcomes PASS; source parity and scoped cleanup verified | 25 expected command outcomes PASS; source parity and scoped cleanup verified | [Master completion](evidence/runs/prep-r-20261228T154231Z/completion.json) |

## Kubernetes matrix

| ID | Status | Observed result / limitation |
|---|---|---|
| K01 | PARTIAL / BLOCKED | Pinned single-node kind created; v1.36.4 Ready via node-local trusted kubectl. Windows API doctor blocked by Norton TLS issuer. No end-to-end READY claim. |
| K02 | NOT RUN | Application image load/deployment/actual pod artifact proof blocked before deployment. Template/security configuration tested offline only. |
| K03 | NOT RUN | No in-cluster application DNS/HTTP probe executed. |
| K04 | BLOCKED | Windows kubectl cannot verify local API certificate; managed application forward not started. |
| K05 | NOT RUN | No Kubernetes scientific parity/reference run. Native/Docker parity does not imply it. |
| K06 | PARTIAL | Effective outer node 2 CPU/3 GiB/no extra swap observed; app requests/limits/nonroot/read-only/tmp/seccomp/PID/log behavior not live-verified. |
| K07 | NOT RUN | Live app failure/rollback not qualified; prototype remains unavailable. |
| K08 | NOT RUN | Pod replacement and forward recovery untested. |
| K09 | NOT RUN | No live two-instance/context/namespace guard matrix; static template and disabled-profile checks only. |
| K10 | NOT RUN for app | No app namespace/forward created. Cluster pending-node ownership verified for teardown. |
| K11 | NOT RUN optional | No synthetic Job matrix or durability claim. |
| K12 | PARTIAL | One control-plane-only sample: approximately 630.8 MiB / 3 GiB and 15.23% Docker CPU; no cold-app/warm-request latency samples, throughput or production sizing. |
| K13 | PASS scoped teardown | Exact journal-owned node removed; final no-node/container/forward checks in master cleanup. Cached node image/tool retained. |

Static JSON/template checks are neither client API dry-run validation nor server admission/execution. One node cannot establish HA, multi-node scheduling, autoscaling, node-failure resilience, production security or multi-tenant isolation. Gate A is mandatory native/Docker closure; Gate B remains optional and blocked, not silently reduced to static tests.
