# PREP-R evidence index — 28 December 2026

Final source: `b7714ccd26611a256703e1b29251b7cdcf28e9194c0347c5f338c2ba07ec00c8`; starting/current HEAD `6869bf200e81b1904f46de48a50cb0a8d6f00c06` plus uncommitted changes. Gate A ACCEPTANCE RECOMMENDED; Gate B optional live Kubernetes blocked. Earlier runs are preserved and not attributed to this final fingerprint.

| Evidence | Link | Scope |
|---|---|---|
| Consolidated completion | [Master](evidence/runs/prep-r-20261228T154231Z/completion.json) | Exact source/artifact/run IDs, profile dispositions and cleanup |
| Historical defect reproductions | [PR-01/02/03](evidence/runs/prep-r-20261228T154231Z/baseline-reproductions.json) | Historical zero-check PASS, stale deleted file, mocked unrecorded creation |
| Final native suite | [Summary](evidence/runs/prep-20261228T161747Z-144f0b/summary.json) | 79 top-level PASS; per-suite results/logs and exported hashes |
| Final Docker selection | [Summary](evidence/runs/prep-r-container-20261228T161926Z-ea2057/summary.json) | 5 suites PASS / 105 recorded outcomes (54 explicitly delegated native; 51 Docker checks); child runtime/recovery/native-delegation runs identified within |
| Actual user commands | [Commands](evidence/runs/prep-r-20261228T154231Z/final-command-checks.json), [summary](evidence/runs/prep-r-20261228T154231Z/final-command-summary.json) | 25 expected outcomes including safe negative/unavailable cases |
| Source parity / native preservation | [Final observation](evidence/runs/prep-r-20261228T154231Z/final-native-observation.json) | 59 raw-byte managed files, existing user process identities and actual probe scan |
| Built artifact receipt | [Image](evidence/runs/prep-r-20261228T154231Z/final-image.json) | Immutable image ID, source/base and declared worker/host hashes |
| Unrelated container preservation | [ArcadeDB](evidence/runs/prep-r-20261228T154231Z/unrelated-preserved.json) | ID/image/state/mount-set/start/finish unchanged |
| Kubernetes public TLS diagnosis | [TLS](evidence/runs/prep-r-20261228T154231Z/kubernetes-tls-diagnostic.json) | Original kubeconfig/node CA agree; Windows peer issuer differs; no credentials |
| Kubernetes bounded node observation | [Node](evidence/runs/prep-r-20261228T154231Z/kubernetes-node-observations.json) | Internal Ready, runtime limits and one idle control-plane sample; no app qualification |
| Kubernetes teardown | [Completion](evidence/runs/prep-r-20261228T154231Z/completion.json) | Exact owned node removed; no app forward/workload created |

Retained failures/intermediate evidence: [initial native 60 PASS](evidence/runs/prep-20261228T153814Z-941265/summary.json), [Docker clock-guard failure](evidence/runs/prep-r-container-20261228T154020Z-3f7e54/summary.json), [verified scoped recovery](evidence/runs/prep-r-container-20261228T154020Z-3f7e54/clock-guard-recovery.json), [corrected targeted recovery](evidence/runs/prep-r-container-20261228T154127Z-b6fe6b/summary.json), [74 PASS/1 FAIL registry-fixture run](evidence/runs/prep-20261228T160230Z-84e7e0/summary.json). Other intermediate passing runs remain in the same run tree.

Native exporter records original/sanitized hashes in each run's `export.json`. Native per-suite `*-result.json`, command logs and summary outcomes must exist for required export. Direct Windows evidence is bounded and machine-specific home/repo paths sanitized at completion; private runtime journals/specs, caches, kubeconfig and binaries are not part of this public index. Static template checks, delegated reruns and expected negative checks are labelled; they do not establish unexecuted runtime capabilities or new science.
