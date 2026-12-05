# Technology recommendations and evidence register

Updated 5 December 2026 (Asia/Calcutta), following Prompt 00 and bounded 01A work. **No final technology stack or production architecture is selected. Overall feasibility is incomplete.** See the [requirements coverage review](../technical-research/01_Feasibility_Coverage_Review.md).

| ID | Direction | Decision status | Evidence and remaining gate |
|---|---|---|---|
| C01 | Exodus flagship remains independent of Genesis scope, timeline caps and scheduling | Accepted product constraint | Supplied vision/baseline unchanged; no shared-engine restriction introduced |
| C02 | Genesis Mode A mobile/tablet scientific sandbox; server-authoritative science and local rendering | Accepted direction | Logical allocation agreed; production contracts/implementation not approved |
| C03 | Six timelines including original, one active, inactive frozen, no merging | Accepted product constraint | No branching/persistence proof yet |
| C04 | Godot excluded; Unity future PC/console consideration | Accepted user constraint | No Godot/Unity work |
| P01 | Continue Rust/wgpu shared rendering investigation | Recommended candidate, not selected stack | Shared core works in Windows, browser WASM and standalone Android emulator; phone smoke user-reported. Physical sustained behavior, iOS and UI-host integration remain open |
| P02 | Retain independent JS WebGPU comparison baseline | Recommended candidate | Historical Chrome GPU smoke; current isolated Vite/React visual bundle and route/assets verified. Full current TypeScript/Playwright/GPU regression not rerun |
| P03 | Prove standalone Android surface/lifecycle before RN bridge | Bounded prototype executed; acceptance remains partial | ARM64/x86-64 release link, APK/full lint/signature/alignment; 32 emulator assertions/ten cycles. User-installed phone smoke is useful but lacks recorded device metrics |
| P04 | RN UI/custom Rust native view, Dawn and embedded WebView | Open, separate integration proof required | No RN host/Dawn/WebView build. Standalone Java/JNI proves a native adapter, not RN; Dawn is not evidence of this Rust core reuse |
| P05 | Rust headless science with independent Python references | Recommended candidate | Single test-particle orbit fixture/convergence only. Full orbital interventions, encounters, planetary coupling, scientific limits and long-horizon behavior unproven |
| P06 | ASP.NET Core vs Axum application boundary | Open | Only bounded local ASP.NET/Rust fixture executed. No second host stack, server economics or Linux result justifies a final choice |
| P07 | Process isolation vs FFI | Proposed process boundary for further proof | Local rejection/timeout/disconnect checks pass; byte/output bounds and portable process-tree cleanup need hardening. FFI ABI/ownership/crash tradeoffs unmeasured |
| P08 | Linux server reproduction and hardening (01B) | Recommended independent next workstream | No clean Linux Rust/.NET execution, concurrency or cost evidence. No provider or infrastructure approval |
| P09 | Keep prototype dependencies/tools isolated | Applied experimental practice | Production src unchanged; ignored SDK/cache/key/output paths. Browser visual runtime uses existing pinned Vite/React without TypeScript; not a production workspace |
| P10 | Database, transport, deployment, quotas and scientific algorithms | Open | Contracts, hybrid regimes, event boundaries, storage/cost/security budgets and validation not complete |

## Consequences of today's findings

The evidence supports continuing Rust/wgpu evaluation across actual adapters. It does not yet support preferring an RN integration, claiming physical mobile budgets, selecting the server framework or closing scientific feasibility. Keep the platform proof distinct from the five kickoff POCs: rendering partial; orbital fixture prerequisite only; coupled planetary evolution unrun; scientific integration prerequisite only; branching unrun.

The browser visual launchers now build current source in an isolated Vite/React environment and open an interactive screen. TypeScript/Playwright are excluded, direct package integrity is compared with the existing repository lock, and no antivirus exclusion/quarantine restore was performed. This resolves interactive-build availability; it does not resolve the flagged TypeScript package or restore full frontend verification. No false-positive conclusion is recorded.

The user reports a phone install and working app after APK transfer through WhatsApp. Treat this as user-reported physical smoke, distinct from the instrumented emulator record. Do not label physical execution wholly unattempted, but do not infer model/ABI/GPU, exact installed hash, sustained FPS, thermal behavior, PSS or latency.

Process isolation retains termination and crash-domain advantages at a measured launch/JSON boundary. FFI could reduce some overhead but needs explicit ABI/versioning, allocator/ownership and panic containment and shares the host crash domain. No measured FFI advantage or worker-pooling choice is established here.

## Review gates

1. Reproduce clean-checkout builds and review maintained tool versions, binary/transitive license notices and distribution obligations for selected platforms. Current pins are experimental measured versions, not a recommendation to ship those versions indefinitely.
2. Record representative physical Android/tablet and intended iOS behavior: same workload/preset/resolution, lifecycle, sustained cadence/input proxy/PSS/thermal context. Compare against provisional budgets without converting them into approved requirements.
3. Prove one real mobile UI host with bounded bridge traffic, safe native surface ownership and disposal; compare alternatives in those actual hosts. Obtain a separate bounded prompt before implementation.
4. Reproduce scientific/process fixtures on Linux, harden portable cancellation/process cleanup and measure realistic job/queue/storage costs. Do not provision cloud resources from a future-cloud intention alone.
5. Agree full orbital, coupled evolution, event/job integration and branching acceptance criteria; validate scientific assumptions and uncertainty. Review results before an approved production prompt.

[Android review gate](01A_Android_Review_Gate.md), [01A report](../technical-research/01A_Android_Feasibility_Report.md) and [today's checkpoint](../development-plan/handoffs/01A_Session_Checkpoint_2026-12-05.md) give the current evidence and continuation steps. Historical timing observations remain in the [evidence index](../technical-research/01A_Evidence_Index.md); no 5 Gyr compute, cloud-cost or shipping-readiness claim follows from them.
