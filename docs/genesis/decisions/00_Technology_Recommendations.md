# Prompt 00 — Technology recommendations, not approvals

2 December 2026. The architecture baseline remains a preliminary input. The following table distinguishes inherited constraints from proposals and evidence. No final stack is selected.

| ID | Direction | Status | Evidence or decision gate |
|---|---|---|---|
| C01 | Keep Exodus flagship independent of Genesis caps, time rules and scope | Accepted product constraint | Supplied master vision and product baseline, unchanged |
| C02 | Genesis Mode A mobile/tablet sandbox; server-authoritative science, local rendering | Accepted direction | Supplied baseline; no production implementation authorized |
| C03 | Six timelines including original, one active, inactive frozen, no merging | Accepted product constraint | Not implemented in these probes |
| C04 | Godot excluded; Unity deferred | Accepted user constraint | No Godot/Unity setup performed |
| P01 | Continue Rust/wgpu shared rendering core investigation | Proposed | Windows Vulkan + browser WASM work; Android/iOS/RN and sustained performance still gates |
| P02 | Keep JS WebGPU as independent comparable baseline | Proposed | Locked React/TS build and browser functional checks; same scene/shader/workload |
| P03 | Prefer a standalone Android surface/lifecycle proof before RN bridge | Proposed next POC | Requires SDK/NDK/JDK compatibility and license/download approval, physical device |
| P04 | RN UI remains a candidate; compare custom Rust view with Dawn path | Open | No RN build; Dawn does not prove this Rust core is reused |
| P05 | Rust headless science plus Python reference tools | Proposed | One-orbit numerical/toolchain fixture passes; no scientific engine approval |
| P06 | ASP.NET Core or Axum application boundary | Open | Only tiny ASP.NET/Rust process smoke measured; no reason to add a second stack now |
| P07 | Subprocess isolation before deciding on FFI | Proposed | Bounded JSON, exit/rejection/timeout/disconnect cleanup proven locally; overhead observed, not optimized |
| P08 | Reproduce scientific/host suite on future Linux cloud server | Proposed next independent proof | Current WSL lacks required runtimes; no provider or infrastructure selected |
| P09 | Keep dependencies and pinned tools scoped to disposable prototypes | Applied experimental practice | Production `src/` unchanged; manifests/locks are probe inputs, not a root production workspace |
| P10 | Databases, transports, deployment topology, quotas and scientific algorithms | Open/deferred | Not decided by Prompt 00 |

Process isolation has a measurable launch/JSON boundary and allows termination of a misbehaving worker without sharing a native address space. FFI could reduce that boundary, but would require explicit C ABI/versioning, allocator/ownership rules, panic containment and safe deployment pairing; it also shares the host's crash/memory domain. These are engineering tradeoffs, not measured FFI advantages. The tiny process test does not decide worker-per-job versus pooled workers or checkpoint cancellation semantics.

Proposed review gates before choosing a stack:

1. Reproduce pinned builds from a clean checkout; use supported patched toolchains and complete selected binary/transitive license notices. Current older host patches are experimental evidence only.
2. Render the same scene on physical midrange Android, stronger Android/tablet and Safari/iOS targets; verify sustained metrics and lifecycle. Native compile or browser smoke cannot substitute.
3. Prove one mobile UI integration route with low JS/native traffic and correct surface ownership. Compare Dawn/WebView only against measured, documented capabilities of those actual hosts.
4. Reproduce Rust/SciPy and bounded process tests on the intended Linux server environment with new timing/evidence; add Unix cancellation cleanup assertions.
5. Have the user/architecture thread review evidence, assumptions, budgets and unresolved alternatives before approving the next full scientific POC or production development prompt.

No recommendation changes product scope, authorizes provisioning, approves production architecture or implies 5 Gyr simulation feasibility. See [feasibility report](../technical-research/00_Platform_Feasibility_Report.md) for sources, limitations and exact observations.
