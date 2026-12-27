# Genesis architecture feasibility coverage review

**Current server update,27December2026:** boundedLinuxWSL compatibility/process/job proof executed:90PASS,0FAIL,1safely skipped;70fresh Windows/Linux numeric comparisonsPASS. [Measured01B report](01B_Linux_Server_Feasibility_Report.md) and its review gate supersede older no-Linux-evidence statements below. Ubuntu24.04LTSx86-64 is the tested/recommended next server-test baseline; deployment/provider/final server stack remain open. New Linux queue/process evidence is still a prerequisite fixture,not scientific event/job integration. Scientific orbital/interventions,coupled evolution,contracts/checkpoints and branching POCs remain incomplete. Initial client compatibility accepted; deeper mobile/PWA/native/release/browser checks remain deferred/open. AndroidRN deferred by user;formerAWS instance removed,cloud work not authorized.

**Current disposition, 12 December:** initial client-platform compatibility milestone complete following user review; full qualification deferred/unvalidated, Linux/server study outstanding. Both Safari and Expo have JS/WASM smoke on both devices. No unexpected crashes visually observed; internal reconnections unverified. No final stack or production approval. See [consolidated progress and remaining studies](01D_Platform_Checkpoint_2026-12-12.md); earlier dated entries retain historical status.

5 December 2026 (Asia/Calcutta). **Overall feasibility is incomplete. Bounded platform/toolchain proofs are substantially established; scientific and product architecture feasibility is not established.** No final stack or production approval follows from this review.

Reviewed against [Architecture Kickoff](../Architecture_Kickoff.md), [Product Baseline](../Product_Baseline.md) and the [preliminary architecture baseline](../architecture/Genesis_Architecture_Baseline.md). These reference documents retain their original contents; their original ?no benchmarks yet? statements describe their creation date. This review records subsequent evidence without changing product scope.

## Kickoff POC coverage

| Workstream | Required proof | Current evidence | Status / remaining work |
|---|---|---|---|
| POC 01: client rendering | Procedural scene, camera, overlays, Rust/WASM and native mobile, sustained representative-device behavior | Shared WGSL/mesh/pipeline in desktop, browser WASM and standalone Android; independent JS baseline; Android emulator 32/32 assertions; user reports APK works on a phone | **PARTIAL**. No sustained physical-device benchmark, representative device matrix, iOS host or selected mobile UI integration |
| POC 02: orbital mechanics | Star + three planets + moon + minor body, four interventions, encounter detection, conservation, prediction horizon, CPU cost | Rust velocity-Verlet and SciPy/analytic fixed-central-mass one-test-particle fixture; convergence and deterministic repeats | **NOT COMPLETED**. Fixture is a prerequisite, not a many-body/intervention/encounter POC |
| POC 03: coupled planetary evolution | Irradiation, internal heat, atmosphere, climate, water/ice, escape; reference cases and convergence | No coupled model implementation or results | **NOT RUN** |
| POC 04: integration | Authoritative job advances science, interrupts at collision, emits versioned states/events; client playback, payload/latency/cancellation bounds | Local ASP.NET/Rust bounded JSON process fixture, rejection/timeout/disconnect cleanup | **PARTIAL prerequisite only**. No scientific state/event protocol, collision interruption, client playback or Linux reproduction |
| POC 05: branching | Six timelines, shared immutable history, checkpoints, reproducibility, comparable-age comparison, storage cost | Agreed product rules only | **NOT RUN** |

The kickoff explicitly calls for agreed acceptance thresholds before full POC implementation. Product performance targets and numerical limits remain hypotheses; experimental smoke thresholds do not approve those targets or a new implementation prompt.

## First architecture discussion and product obligations

| Area | Finding | Open gate |
|---|---|---|
| Rust/wgpu portability | Windows native, browser WASM and standalone Java/JNI Android packaging/emulator execution proven within stated fixtures | Actual RN host, Dawn/WebView alternatives, iOS/Metal, representative physical devices and lifecycle ownership review |
| Scientific runtime | Headless Rust plus Python/SciPy reference tooling works for the single-orbit fixture | Model equations, coupling, hybrid/secular regimes, bounded encounters, degradation/horizon policy; REBOUND not evaluated |
| Contracts and clocks | Explicit units/frames, scientific vs visual time, versioned states/events/commands and lineage are documented proposals | Schemas, revision/idempotency, checkpoint publication, event ordering, cancellation and interoperability tests |
| Cost and deployment | On-demand bounded jobs remain the direction; local process overhead measured in historical runs | Linux reproduction, latency/queue/concurrency quotas, CPU/storage per interval/player, ownership/security validation; no cloud-cost result |
| Product targets | Mobile 30/60 FPS, <200 ms response, <500 MB, aggregate 5 Gyr <10 s and numerical caps remain provisional | Sustained equal-workload physical measurements and full model benchmarks; emulator PSS cannot pass phone memory target |
| Science/assessment scope | One detailed planet; astrobiology potentials and scorecard requirements retained | Scientific assumptions/ranges/references, timestep/event-sampling convergence, scoring validity and uncertainty representation |
| Timelines and offline behavior | Six total, one active, inactive frozen, no merge; cached viewing vs authoritative evolution distinction retained | Persistence/branching/cancellation proof. Genesis scheduling must not constrain Exodus persistent evolution |
| Decision process | Updated candidate register and Android gate separate evidence from approval | User/architecture review of incremental POC criteria and technology tradeoffs; no production prompt approved |
| Reproducibility/licenses | Experimental pins, locks, archive checks and some dependency metadata retained | Clean-checkout build, patched-tool review, selected target/binary/transitive notices and distribution obligations |

## Today's additional evidence

- **Android emulator**: API36 x86-64 with existing WHPX/host Vulkan; 32 corrected assertions pass, including ten pause/resume plus rotation cycles, zero-size, recreation and injected loss/recovery. Normal cycles: zero failures, one retained native window. Sampled PSS peak about 56 MiB is emulator-only, short-run evidence.
- **Physical phone**: user reports manually transferring the APK through WhatsApp, installing and running it. This establishes a user-reported smoke observation, not instrumented ARM64/device/performance acceptance. Model, OS/GPU, exact installed artifact and measurements were not supplied. USB ADB remains unavailable in the observed setup; manual testing is still possible.
- **Interactive browser**: isolated pinned Vite/React runtime excludes TypeScript and Playwright; current Rust/WASM and web production bundles build. Selection page, both mode routes, all assets and WASM MIME checks passed. Browser was opened for viewing. HTTP/build success is not a fresh automated GPU/render/lifecycle assertion for both modes. Original TypeScript/Playwright suite remains blocked pending dependency review.
- **Launchers**: `browser-visual.bat`, mode-specific browser launchers and `android-visual.bat` perform complete build-to-screen workflows. Android visual mode skips tests/clippy/lint; its success must not replace the earlier full-check record. Both phone and emulator commands are in the [visual-testing README](../../../prototypes/platform-feasibility/README.md).
- **Shutdown fix**: stopped two verified stuck Exodus visual servers. Replaced the Windows-uninterruptible indefinite event wait with timed polling. Added token-protected graceful stop, a screen button and `browser-stop.bat`. Controlled endpoint/exit/cleanup checks passed; actual keyboard Ctrl+C was not independently exercised by that harness.

Evidence: [session manifest](evidence/runs/01a-session-review-20261205T165834Z/manifest.json), [session observations](evidence/runs/01a-session-review-20261205T165834Z/session-observations.json), [browser build](evidence/runs/01a-session-review-20261205T165834Z/browser/last-build.json), [HTTP/assets](evidence/runs/01a-session-review-20261205T165834Z/browser/verification.json), [latest Android launch](evidence/runs/01a-session-review-20261205T165834Z/android-visual/launch.json), and [original emulator assertions](evidence/runs/01a-resume-20261205T142234Z/emulator-tests-retry1/device-checks.json). Pre-review documents and previous failed attempts remain archived separately.

## Recommended continuation

1. Review the bounded rendering results. Collect phone model/OS, manual interaction/lifecycle observations and a dated JSON export tied to the APK; then perform equal-resolution/preset sustained tests (30 s warmup, 300 s measurement, three repetitions where practical). Test pinch, quality/scale and early/late behavior; capture power/thermal context honestly.
2. Restore a reviewed route to full browser typecheck/runtime regression without declaring the quarantine harmless. The isolated visual runtime makes viewing possible but does not close that gate. Reproduce from a clean checkout before relying on developer caches.
3. Approve a small RN/native-view or other mobile-host comparison prompt and iOS plan if retained as targets. Standalone Java/JNI is not RN integration; browser Chrome is not embedded WebView/Safari evidence.
4. Prepare a separately approved Linux/server reproduction and process-hardening prompt (01B), and agree equations, regimes, contracts and acceptance criteria for orbital POC 02. Local tooling success alone does not justify choosing Axum/.NET, a database or cloud topology.
5. Continue coupled evolution, scientific integration and branching POCs incrementally. Review scientific accuracy, performance and costs before production architecture approval. No new implementation work is authorized by these recommendations.


## 12 December Apple feasibility continuation

[01D revision2](../development-plan/prompts/01D_iOS_Platform_Feasibility.md) is active on a separate branch. Safari/PWA/Expo source, local setup and iOS JS bundle preparation are available, but trusted-origin physical rendering/lifecycle/performance remain open; this does not close POC01 or any scientific/server gate. See [01D report](01D_iOS_Feasibility_Report.md) and [matrix](01D_Test_Matrix.md). The 5 December coverage remains historical evidence.

Physical01D update: user reports all four Safari JS/WASM combinations visible; iPhone JS/iPad WASM exports support secure contexts and GPU submissions. Rendering POC remains partial: incomplete/interrupted measurements, no standalone/Expo/lifecycle acceptance and exact-build metadata issue. [Import analysis](evidence/runs/01d-physical-20261212T091304Z/analysis.json). No scientific/server/branching gate changed.

Latest01D update: all4 corrected-build Safari exports support bounded rendering smoke. Standalone=false throughout and user confirmed Safari. Sustained windows incomplete/interrupted; iPhone mode-switch startup requires multiple refreshes (user report), diagnosis open. [Latest analysis](evidence/runs/01d-browser-20261212T094336Z/analysis.json). POC01 remains partial; no PWA/Expo/science/server acceptance.

01D now also has one iPhone Expo Go/WKWebView Rust/WASM smoke report (1270 submissions,secure context,diagnostics/share return). No native Rust Metal, installed PWA, sustained-performance or broader scientific/server gate closes. [Evidence](evidence/runs/01d-expo-20261212T101927Z/analysis.json).
