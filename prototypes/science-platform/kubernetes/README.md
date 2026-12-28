# Local Kubernetes experiment — PREP-R

**BLOCKED / NOT QUALIFIED.** The approved single-node kind experiment reached internal Node Ready, but Windows kubectl received a Norton-generated untrusted certificate instead of the cluster CA. No trust/antivirus/TLS bypass changes were made. The owned cluster was torn down; no application deployment, forwarding or scientific parity was executed.

- `kind.json`: one control-plane node, loopback API; proposed private kubelet PID/log bounds.
- `pins.json`: reviewed kind/client/node versions and immutable identities, with blocked disposition.
- `deployment.template.json`: data-only template for one legacy fixture Deployment, internal ClusterIP Service and explicit runtime marker ConfigMap. Placeholders must be rendered; do not apply this literal template.
- Shared adapter/tests: `scripts/feasibility/science/kubernetes_backend.py` and `kubernetes_tests.py`. Offline structural checks passed; live application code paths remain unqualified and public start/test/setup fail closed under the blocked profile.

Use `scripts\feasibility\science\science-kubernetes.bat doctor` to see the blocker, `status --instance demo` to inspect a workload, and explicit `cluster-delete` for owned cluster teardown. Normal doctor/start never creates a cluster. See the [ADR and measured limits](../../../docs/genesis/technical-research/PREP_R_Kubernetes_Feasibility_and_ADR.md), [matrix](../../../docs/genesis/technical-research/PREP_R_Test_Matrix.md) and [common runbook](../../../scripts/feasibility/science/README.md) before any resumed experiment. WSL and Docker remain the usable profiles.
