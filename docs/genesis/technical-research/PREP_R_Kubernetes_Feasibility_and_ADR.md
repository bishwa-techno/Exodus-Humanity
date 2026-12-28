# PREP-R local Kubernetes feasibility and ADR

28 December 2026. **Decision: defer usable local Kubernetes qualification; conditionally retain standalone kind as the next experiment.** The node could run within bounded resources, but Windows API TLS interception prevents the required trusted control path. No production Kubernetes/stack approval. Gate B is BLOCKED; Gate A is evaluated independently.

## Options and selected experiment

| Option | Assessment |
|---|---|
| Standalone kind on existing Docker Linux engine | Selected bounded experiment: named single node, explicit ownership/lifecycle, private kubeconfig and local image loading; no Desktop configuration change. |
| Docker Desktop integrated Kubernetes | Not inferred from working Docker; no cluster contexts were present. Enabling it would change Desktop settings and was not performed. |
| k3d/k3s | Not installed; a second distribution was unnecessary for the scoped comparison. Not installed or tested. |
| minikube Docker driver | Not installed; no evidence-based reason to install it alongside kind. |
| Docker/Compose | Existing Docker profile retained; Compose neither required nor represented as Kubernetes. |
| Managed/cloud Kubernetes | Deferred and unauthorized; no AWS, registrations, credentials, provisioning or charges. |

The user specifically approved the isolated kind experiment: up to 2 GB downloads, 5 GB added disk, about 3 GB shared Docker/WSL memory and two CPUs where supported; one privileged kind control-plane node, an unprivileged application, no Desktop/global WSL/firewall/security changes and teardown after testing. The privilege approval applies to that node only, not an application workload or a production host.

## Software identity and setup

- Existing Docker Desktop 4.88.1, Linux engine 29.7.2, cgroup v2, linux/amd64; six logical CPUs / 6,214,623,232 bytes engine memory. WSL/Docker share this capacity; it is not a separate free pool.
- WSL re-measurement: six CPUs, `MemTotal 6068968 kB`, initial `MemAvailable 5533776 kB`. Initial Windows free disk: approximately 15.64 GB C: and 7.53 GB D: (decimal bytes). One existing native user service and stopped ArcadeDB resource were preserved.
- Project-local kind **v0.33.0**, official Windows amd64 binary, **10,844,160 bytes**, SHA-256 `4b22adaa135368c5a465d56bbd8e520cbea87272a06ca00b6078e7b81515c9fc`, verified against its official checksum before use. No PATH/global installation.
- Existing Windows kubectl **v1.36.1**, reused rather than upgraded.
- Node image **Kubernetes v1.36.4**, `kindest/node:v1.36.4@sha256:099e049362a1526b2db71494e1947aae99bd16290d7c895f2b7ea312e3cbfaed`. This is a documented prebuilt image for the selected kind release, rather than a floating latest tag.
- Existing app image recipe remains pinned ASP.NET 10.0.12 / Ubuntu 24.04 with the same compiled Linux host/Rust worker. No independent science algorithm build or registry push was introduced.

kind and its provenance live under ignored `.local/science/kubernetes/tools/`; cluster credentials remain only in ignored `.local/science/kubernetes/kubeconfig`. No kubeconfig, certificate private key or credential is committed/exported. Version/digest configuration is checked in at [pins.json](../../../prototypes/science-platform/kubernetes/pins.json).

## Actual runtime observations and blocker

The named cluster `genesis-science-644fdcdfbdf1` was created with one control-plane node and a loopback-only API published at a dynamically selected port. Node creation/immutable ID/image/time were journaled. Its outer Docker constraints were set promptly to two CPUs, 3 GiB memory and no extra swap. The node was privileged as specifically approved for kind.

A bounded **node-local, original-CA** read showed kubelet **v1.36.4** and Node Ready. The node's reported allocatable capacity still reflected the shared host (six CPUs / `6068968Ki`), while its effective outer Docker cgroup was only two CPUs / 3 GiB. Scheduler-reported allocatable must therefore not be used as proof of safe usable application capacity. No application or science test was deployed.

One Docker-stats control-plane-only sample showed **630.8 MiB / 3 GiB**, **15.23% Docker CPU**, and 246 PIDs. These are observations at one point, not averages, minima or production sizing. The engine reported node-image size 384,772,218 bytes. Exact wire bytes and total incremental shared/unpacked disk were not measured; the image size is not claimed as download size. No application cold-start/warm-request latency or throughput was measured.

Windows kubectl failed certificate verification. Public-certificate comparison established:

1. The kubeconfig CA matched `/etc/kubernetes/pki/ca.crt` inside the owned node.
2. The certificate presented on Windows loopback was instead issued by **Norton Web/Mail Shield Untrusted Root**, with an issuer attribute describing generation for untrusted server certificates.
3. No antivirus rule, trust store or TLS-verification behavior was changed. Retrieving public certificate metadata for diagnosis did not authenticate to the API or perform an insecure API request.

Evidence: [public TLS diagnostic](evidence/runs/prep-r-20261228T154231Z/kubernetes-tls-diagnostic.json), [node observations](evidence/runs/prep-r-20261228T154231Z/kubernetes-node-observations.json), and [master completion/teardown](evidence/runs/prep-r-20261228T154231Z/completion.json). The exact journal-owned node was removed using the explicit cluster-delete operation; no test cluster is retained. The downloaded tool/base image remain cached. Unrelated containers/volumes were not pruned or changed.

## Artifacts retained, with qualification limits

[Prototype directory](../../../prototypes/science-platform/kubernetes/README.md) contains single-node kind configuration, immutable pins and a plain versioned JSON Deployment/ClusterIP/ConfigMap template. The backend renders data placeholders without shell/code evaluation. Three native offline checks validate single-replica security/exposure fields, single-node loopback configuration and unavailable profile state. These are **not** live admission, client API dry-run, deployment, enforcement or parity tests.

The prototype adapter is integrated with the existing bridge/controller and `science-kubernetes.bat`, with separate cluster-create/delete, namespaced workload journals, intended labels/UID guards and Windows kernel-handle forward ownership. It remains unavailable. Deployment, Windows forwarding, application cleanup/recovery, Pod replacement, DNS/HTTP Job and scientific parity paths were not executed due to the prerequisite TLS failure. They must be qualified before enabling the profile; static presence is not proof of safety/correctness.

Intended application policy: one legacy host replica; imagePullPolicy Never after loading the existing local image; non-root 10001; read-only root; 64 MiB tmp volume; no host/socket mounts or unnecessary service-account token; dropped capabilities, no privilege escalation and runtime-default seccomp; bounded CPU/memory requests/limits and health-only startup/readiness/liveness probes. `/health` proves process/API responsiveness only; separate instance/source/config identity and scientific tests are required. Native defaults remain loopback and Docker remains operational.

Pod PID limits/log rotation are kubelet/runtime settings rather than ordinary Pod CPU/memory resource fields. The private kind configuration proposes them, but they were not verified for an application pod. No NetworkPolicy enforcement is claimed; no supporting-plugin proof was performed. No NodePort, LoadBalancer, Ingress, host networking or public listener was introduced.

## Commands, blocked behavior and exact next attempt

Available now, from repository root:

```powershell
.\scripts\feasibility\science\science-kubernetes.bat doctor
# Expected: BLOCKED, exit 2, TLS reason; no setup or network mutation.
.\scripts\feasibility\science\science-kubernetes.bat status --instance demo
.\scripts\feasibility\science\science-kubernetes.bat cluster-delete
# Safe repeated teardown: STOPPED/no mutation once no owned cluster remains.
```

The setup/application commands exist but are deliberately unavailable under the saved blocked profile:

```powershell
# Future reviewed attempt only, after the blocker is resolved and prerequisites rechecked:
.\scripts\feasibility\science\science-kubernetes.bat cluster-create
.\scripts\feasibility\science\science-kubernetes.bat start --instance demo --port 0
.\scripts\feasibility\science\science-kubernetes.bat test --suite all
.\scripts\feasibility\science\science-kubernetes.bat logs --instance demo
.\scripts\feasibility\science\science-kubernetes.bat stop --instance demo
.\scripts\feasibility\science\science-kubernetes.bat cluster-delete
```

Equivalent Linux entry point is the same controller with `--profile kubernetes`; generated metadata delegates through Windows Python to the same adapter. No Linux Docker integration/client installation is implied. The kind creation recipe is a single named node, reviewed image/config and dedicated kubeconfig; cluster creation is never hidden in ordinary doctor/start. The saved profile blocks a new attempt rather than silently bypassing TLS or falling back to Docker/native services.

Unblock sequence: review the certificate evidence with the user's security/IT/vendor support; establish a supported local API connection that validates the intended CA under approved security policy; re-measure available memory/disk and confirm no conflicting cluster/user workloads; explicitly request a bounded resumed qualification; recheck binary/digest/context identities; execute the setup and complete K01–K10/K12/K13 on the final source, preserving failures and reporting optional K11 separately. No recommendation to disable antivirus/TLS verification or import an untrusted interception root. Re-enabling a manifest flag alone cannot establish qualification.

## Architecture decision and recurrence

Kubernetes remains an **optional deployment plane**, not a dependency of numerical libraries or the scientific scenario scheduler. Fast typed Calculation Service requests should use co-located/shared Rust kernels; no network/MCP call per integration step and no LLM in that path. The Simulation Service remains responsible for scenario orchestration, accepted state/time/revisions and future agent capability. Domain-service splitting and independent scaling need measured workload/latency justification.

A future one-replica stateless calculation API may map to Deployment + ClusterIP. Simulation coordinators need externally durable accepted state/checkpoints before replica replacement can imply continuity. Finite workloads may suit Jobs or bounded worker deployments; Kubernetes scheduling does not supply scientific determinism, exactly-once effects, idempotency, replay or checkpoint correctness. The in-memory legacy host must not be scaled to imply shared/durable jobs. No database, broker, mesh/operator, MCP gateway or LLM was selected or implemented.

Revisit optional deployment tests at R1 integration if usable; repeat calculation parity with representative R2/R3 workloads, scenario supervision at R5, and measured worker isolation/scaling later. Keep pure unit tests offline and WSL/Docker normal profiles. Future decisions remain: persistence/checkpoints/cancellation/replay, resource/work budgets and queues/backpressure, authentication/secrets, observability, storage/backup, network enforcement, multi-node capacity and cloud costs. No vendor/infrastructure commitment follows from this experiment.

Official sources checked 28 December 2026: [kind Quick Start](https://kind.sigs.k8s.io/docs/user/quick-start/), [kind v0.33.0 release and node digests](https://github.com/kubernetes-sigs/kind/releases/tag/v0.33.0), [kind known issues/version skew](https://kind.sigs.k8s.io/docs/user/known-issues/), [Docker Desktop Kubernetes](https://docs.docker.com/desktop/use-desktop/kubernetes/), [Kubernetes probes](https://kubernetes.io/docs/concepts/workloads/pods/probes/), [resource management](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/) and [security contexts](https://kubernetes.io/docs/tasks/configure-pod-container/security-context/). These guide the design; local execution evidence defines what passed.
