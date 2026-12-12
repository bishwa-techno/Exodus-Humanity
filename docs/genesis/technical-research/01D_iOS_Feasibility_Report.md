# Prompt 01D - iOS/iPadOS feasibility from Windows

**Current disposition, 12 December:** initial client-platform compatibility milestone complete following user review; full qualification deferred/unvalidated, Linux/server study outstanding. Both Safari and Expo have JS/WASM smoke on both devices. No unexpected crashes visually observed; internal reconnections unverified. No final stack or production approval. See [consolidated progress and remaining studies](01D_Platform_Checkpoint_2026-12-12.md); earlier dated entries retain historical status.

12 December 2026. **WORK IN PROGRESS. Physical browser rendering smoke is supported; full stages 01D.1-3 are not accepted.** No native Metal, production stack, paid build or App Store conclusion.

## Scope and source identity

Prompt revision 2 is saved at [the authorized prompt](../development-plan/prompts/01D_iOS_Platform_Feasibility.md). Native-first and supplied revision-2 files under prototypes remain preserved. Branch `feasibility/01d-ios` was created from reviewed descendant `c4c94dc` after ancestry verification against `0f39aaf`. No reset, merge, commit or push. No AWS/EC2, scientific runtime, Android, database or production src changes.

Run: [01d-20261212T082539Z](evidence/runs/01d-20261212T082539Z/manifest.json). [Inventory](evidence/runs/01d-20261212T082539Z/inventory.json), [artifact identity](evidence/runs/01d-20261212T082539Z/artifact.json), [official sources](evidence/runs/01d-20261212T082539Z/official-sources.json) and [test matrix](01D_Test_Matrix.md) separate compile, serving, rendering and physical evidence.

## Devices and supported paths

User reports iPhone 14 Pro / iOS 27.1.1 and iPad 9th generation / iPadOS 26.6, both on the PC's Wi-Fi, both Expo Go client 58.0.8 supporting SDK58. These are user-provided prerequisites, not verified device exports. No serial, UDID or account identity is recorded. The user initially reported both devices trusted, then reported Safari entry-page loading on both with Not Secure. Full SSL trust was actually OFF and is being enabled; the initial two and latest four exports report secure_context=true and actual submissions; the user confirms these were opened from Safari tabs. The earlier warning sequence remains historical, and no certificate issuer/chain is available in these exports.

Safari26 introduced WebGPU and changed home-screen web-app behavior; these OS reports are above that introduction, but feature detection, GPU adapter/device and this workload must pass independently on each device. [WebKit](https://webkit.org/blog/17333/webkit-features-in-safari-26-0/). Expo's [SDK58 compatibility table](https://docs.expo.dev/versions/v58.0.0/) and [WebView reference](https://docs.expo.dev/versions/v58.0.0/sdk/webview/) establish a candidate runtime, not WKWebView GPU success. Native signing is not needed for the existing Go app, but custom Rust/native modules cannot be added to Go. [Expo FAQ](https://docs.expo.dev/develop/development-builds/faq/).

The [Go mismatch instructions](https://docs.expo.dev/troubleshooting/expo-go-version-mismatch/) do not guarantee every historic runtime is freely installable on a physical iPhone; no such assumption was used. The installed SDK generation came from the user. Matching-account requirements are described by [Expo's sign-in guide](https://docs.expo.dev/troubleshooting/expo-go-sign-in-required/); no agent account creation/login or credentials were used.

## Local preparation and package review

Existing Windows tools: Rust/Cargo1.91.1, wasm-pack0.13.1, wasm32 target, Node24.11.1, npm11.6.2, Python3.11.9. The existing isolated visual runtime uses pinned Vite8.4.0/React19.3.1 and excludes TypeScript. Existing JDK/Android results are not new Apple evidence.

Current shared Rust/WASM and web production bundles build using cached tools. Added bounded diagnostics/log/export, fresh run/build IDs, copy/reload/reset, pixel scale, safe-area layout, negative-test routes and a bounded origin/schema-checked bridge. Kept eight bodies, seven illustrative orbit lines, seed42, presets and shared WGSL; no JS fallback substitutes for WASM. Existing desktop loopback launcher remains available. Full original TypeScript/Playwright regression remains blocked by unresolved quarantine; no flagged object was restored or antivirus exception added.

The disposable Expo probe pins Expo58.1.3, React19.3.0, RN0.88.2, WebView14.0.1 and safe-area-context5.11.1. Exact native-module pins were checked against the official verified npm Expo archive, rather than current main-branch guesses. Initial Expo58.0.0 metadata contained a pre-release RN entry; that candidate was superseded in evidence. Locked registry graph has 502 dependency entries, SHA-512 integrity values, no TypeScript, and was installed with lifecycle scripts disabled. `--legacy-peer-deps` was used with explicitly reviewed SDK pins; it is not an independent peer/runtime compatibility proof. No SDK installer/global framework project was introduced. Sources, licenses and integrities are in run metadata and the project lock. Direct packages declare MIT; transitive license counts are recorded, not shipping clearance.

Expo installation added 482 platform-applicable packages. Measured node_modules payload is 304,760,405 bytes, excluding cache/build output and filesystem overhead. Actual network bytes were not measured. The two reviewed Expo archives were sub-megabyte compressed packages; no Xcode, Apple SDK, emulator, EAS job or paid account download occurred. Retain at least 1GB practical workspace margin for caches; this is a planning allowance, not a measured download. Locked reinstall and scoped removal commands are in [probe instructions](../../../prototypes/rendering/expo/README.md).

Final iOS-targeted JavaScript export succeeds (610 modules, approximately 975KB JS, bytecode disabled for inspection). This is neither a native IPA nor evidence of RN running on iPhone. The probe has native controls, actual WebView host, approved HTTPS-origin/path navigation restrictions, bounded versioned messages and explicit recovery/share. No per-frame bridge traffic. Metro LAN8081 was separately approved and its status endpoint reports running; device pairing/login and WKWebView execution remain pending.

## HTTPS and security observations

User specifically approved a three-day local CA/certificate under ignored `.local`, a built-assets-only private LAN HTTPS listener on port8443 for up to60 minutes, and manual device trust/removal. Existing Git OpenSSL generated the certificate and validated the local leaf. No Windows root trust, firewall, Norton setting, tunnel or cloud change was made. Only the public `.cer` was offered for device transfer; keys are ignored/private. [Apple's trust procedure](https://support.apple.com/en-us/102390) requires enabling SSL trust after installing the profile.

The listener serves only an immutable generated asset allowlist, checks explicit private bind/port/duration, uses TLS1.2 minimum, bounds handshakes, and has a local token-file graceful stop independent of networking. It cannot serve repo/keys. Loopback checks verified all13 generated files byte-for-byte, MIME and sensitive-path/authenticated-stop restrictions: 15 assertions pass. This is serving evidence, not GPU/iOS proof.

**Windows TLS validation FAIL:** the presented leaf was replaced by a certificate issued by `Norton Web/Mail Shield Untrusted Root`, with OU `generated by Norton Antivirus for untrusted server certificates`. It differs from our generated leaf, which validates locally. Verification was not disabled and no protection/trust settings changed. Direct-peer attempts fail as well as default client attempts. [TLS evidence](evidence/runs/01d-20261212T082539Z/tls-validation.json). Device HTTPS is assessed independently: the two supplied browser exports report secure_context=true. No certificate-chain identity is exported, and no bypass of a Safari warning is requested.

## Regression findings and limits

Five dependency-free JS tests pass: existing mesh/cadence/frame accounting plus bridge rejection and bounded/redacted logs. Artifact/route/MIME/security checks pass. Windows headless Chrome CDP regression did not qualify: early attempts included aborted WASM loading, a corrected test-harness reload defect, and later blank pages with `net::ERR_CONNECTION_RESET`. Failures were retained in separate JSONs; no workaround or fake GPU result was substituted. Norton interception is proven for TLS, but the HTTP reset's cause is not established. Current desktop GPU/PWA offline/update checks remain FAIL/NOT RUN as itemized in the matrix. Old desktop successes do not pass new code automatically. S1/S2 and unrelated Android suites were not rerun.

## Stages and next decision

- **01D.1 Safari:** bounded render smoke now supported by all4 Safari device/mode exports on corrected metadata build da9fffbc52bddfdbbf17. Touch/pinch/presets, negative paths, ten-cycle lifecycle and sustained measurements remain unvalidated; full gate stays OPEN.
- **01D.2 PWA:** isolated `/pwa/` manifest/icons, standalone/safe-area detection, build-versioned opt-in cache and update/unregister controls prepared. Offline visual shell/JS/WASM, update recovery and ten lifecycle cycles need actual host tests; no offline authoritative simulation.
- **01D.3 Expo:** physical iPhone and iPad Go/WKWebView WASM reports now support rendering and diagnostics/share smoke. Expo JS on both devices, complete native controls/lifecycle and sustained measurements remain open; no full stage acceptance.
- **01D.4 native/EAS:** conditional and NOT AUTHORIZED. [Signed device builds](https://docs.expo.dev/tutorial/eas/ios-development-build-for-devices/) have separate account/signing/provisioning requirements. Appropriate Apple membership, selected Mac/Xcode image, privacy, quotas/costs and build hooks require review before any job. [Apple's Xcode requirements](https://developer.apple.com/xcode/system-requirements/) apply; Windows/Linux EC2 cannot substitute. No native source or Apple target was added.

Recommendation: retain the two captured Safari functional exports and the four user visual reports; next test remaining home-screen/Expo hosts and missing lifecycle/sustained criteria separately, diagnose failures, and compare equal workload/resolution without treating callback timing as displayed FPS. Keep PWA/Expo as candidates; no reason to jump to native Metal or select a final client stack from one host failure. See [checklist](01D_Device_Test_Checklist.md), [gate](../decisions/01D_iOS_Review_Gate.md) and [handoff](../development-plan/handoffs/01D_Codex_Handoff.md).


## Earlier physical Safari evidence received (first two files, historical)

User supplied two JSONs under `IOSTestJsons/` and reports both JS and WASM visibly working on both devices. Originals were preserved byte-for-byte; privacy-reviewed copies and [analysis](evidence/runs/01d-physical-20261212T091304Z/analysis.json) are under a new dated run. This is enough to record initial functional progress without requesting every duplicate download. It is not an explicit deferral of the remaining protocol.

| Attributed device/mode | Captured capability/rendering | Measurement limit |
|---|---|---|
| iPhone14Pro JS | RUNNING; secure_context/webgpu_available true;2114 submitted,0 skipped; Apple adapter |786x1390,DPR3,medium/scale1. INVALID_INTERRUPTED;6.537s measured; resize and2 hide/show pairs logged. Short cadence is not sustained performance.|
| iPad9 Rust/WASM | RUNNING; secure_context/webgpu_available true;1110 submitted,0 skipped;wasm_called=true;BrowserWebGpu |2160x1448,DPR2,medium/scale1.0s measured/cadence null;standalone=false despite PWA-candidate route. Not an installed PWA.|

Both exports report metadata ID `4a64e96d931dcd640fdf`. The iPad JSON contains a newer schema field absent from that archived JS, so exact source binding cannot be assumed from ID alone. The PWA cache strategy can return stale build.json while newer HTML loads a new hashed bundle. This risk is corrected by embedding the ID in the versioned HTML, read synchronously by the renderer. Prepared correction `da9fffbc52bddfdbbf17` compiles but is not physically retested or automatically deployed into the active immutable site. The original JSONs and metadata discrepancy remain preserved. Different devices/backing resolutions and incomplete intervals prevent a JS-versus-WASM speed conclusion. Empty input samples/null memory/thermal/late fields are not passes. Visibility logs do not establish ten verified lifecycle cycles.

Models and prior OS versions are user-attributed, not authenticated in JSON. Preserve user-agent strings verbatim: iPhone has OS18_7/Version27.2 differing from the Settings report; iPad advertises Macintosh. Do not reclassify it as a Mac or overwrite reported OS from UA alone. Separate exported field observations from device identity. No home-screen standalone, Expo Go WebView, native Metal, App Store or final stack acceptance follows.


## Latest physical browser review

[Four-file analysis](evidence/runs/01d-browser-20261212T094336Z/analysis.json) supersedes the earlier two-combination-only evidence. User explicitly confirmed opening these runs from Safari. All4 are RUNNING/secure/WebGPU, zero skipped/reconfigured/lost counters in the final snapshots, same medium seed42/eight-body workload and build `da9fffbc52bddfdbbf17`. Both WASM files confirm real wasm_called and BrowserWebGpu adapter. Actual submissions: iPad JS12417, iPad WASM2754, iPhone JS5338, iPhone WASM324. This supports all4 bounded rendering-smoke results.

All standalone flags are false; iPad was on the PWA-candidate route but not running as an installed home-screen app. PWA/Expo stages remain NOT RUN. Measurement windows are177.013s,15.879s,64.454s (interrupted) and0s respectively, not the required300s; all late trends and memory/thermal values are null. Snapshot counts do not prove long-term frame display or absence of leaks. No performance ranking or full30/60FPS acceptance is inferred.

User reports iPhone JS-to-WASM link navigation took a long time and multiple refreshes before rendering. Duration/cause and earlier failed states are absent from successful export; keep an OPEN startup/recovery issue. Added phase timing for module load, WASM initialization, adapter/device/pipeline creation and first submission, visible progress, and bounded local prior-attempt history. The15s notice does not time out/auto-reload or substitute a fallback. Prepared diagnostic build `3189d375980b36be5136` is not a demonstrated repair or new physical pass. Six dependency-free unit tests and bundle preparation pass.

Clarification: the physical protocol is30s warmup plus300s measurement (5min30s), three repeats where practical. Server uptime30/60min is separate. No requirement to wait30min for each smoke test.


## iPhone Expo Go/WKWebView result received

User pasted [Share result evidence](evidence/runs/01d-expo-20261212T101927Z/share-result-selected.json), normalized as selected fields with provenance/omissions explicit. The outer Expo Go/WKWebView development-shell label and inner expo-webview agree. RUNNING, secure_context=true,webgpu_available=true,wasm_called=true and1270 submitted/0 skipped frames support actual Rust/WASM BrowserWebGpu rendering in the iPhone WebView. Native Get diagnostics/report return/Share path is evidenced by this wrapper; no general native-control or ten-cycle conclusion is inferred.

Reported buildda9fffbc52bddfdbbf17 and medium32768 triangles/body x8,seed42 match the tested scene;786x1098 differs from the Safari viewport, so no direct FPS/resource comparison. Standalone=false is expected here and does not invalidate Expo host evidence. Actual Go runtime versions/model/OS remain user-provided, not authenticated by this JSON.

The export has0s measurement, NOT RUN benchmark,null cadence/early/late/memory/thermal. Input callback samples show values0-19ms but are not touch-to-photon or a qualified latency result. Physical iPhone ExpoWASM is a bounded smoke PASS; all other Expo device/mode/lifecycle/performance evidence is still required or explicitly deferred at review. No standalone signed Genesis IPA, custom native Rust/Metal, App Store or final-stack acceptance follows. The earlier Safari iPhone slow-startup issue is not resolved by a successful final Expo snapshot.


## iPad Expo Go/WKWebView WASM received

The [original JSON text export](evidence/runs/01d-expo-ipad-20261212T102409Z/ipad-expo-wasm.json) was preserved byte-for-byte and hashed. [Analysis](evidence/runs/01d-expo-ipad-20261212T102409Z/analysis.json) supports bounded iPad ExpoWASM rendering: secure context/WebGPU,wasm_called=true,BrowserWebGpu,433 submitted/0 skipped frames,received native diagnostics/share wrapper. It reports buildda9fffbc52bddfdbbf17 and2160x1096 medium/scale1. Standalone=false is normal in this host, not an installed-PWA test.

Measurement0s/benchmark NOT RUN and null cadence/late/memory/thermal remain unmeasured; input samples empty. Both devices now support the ExpoWASM portability candidate at smoke scope. ExpoJS and full controls/lifecycle/sustained tests remain open. No full01D.3 acceptance or native Rust Metal/release inference.


## iPhone Expo JS smoke received

[User-pasted JSON transcription](evidence/runs/01d-expo-iphone-js-20261212T102521Z/iphone-expo-js-transcribed.json) supports independent JS WebGPU rendering inside iPhone Expo Go/WKWebView: secure context,Apple adapter,138 submissions/0 skips,reported buildda9fffbc52bddfdbbf17 and native diagnostics/share envelope. This complements the iPhone/iPad WASM reports. iPad ExpoJS remains uncaptured.0s measurement and null cadence/memory/thermal mean no benchmark acceptance; standalone=false is normal in this host. No native Rust Metal or standalone signed-app inference. [Analysis](evidence/runs/01d-expo-iphone-js-20261212T102521Z/analysis.json).


## iPad JS-labelled file was prior WASM report

The next file claimed as iPad JS was an exact byte duplicate of the prior iPad WASM capture ([analysis](evidence/runs/01d-expo-duplicate-20261212T102902Z/analysis.json)); no additional device/mode gate passed. Mode/run/timestamp, not filename, determine classification. The Share UI retained the last capture, a possible workflow cause; the exact user sequence is not known. Native probe now invalidates stale snapshots on commands/navigation/reload/failure, matches explicit diagnostics request IDs, checks expected mode and labels the fresh mode. No automatic per-frame transfer is added. Two meaningful freshness/replay tests pass; final code is checked by iOS-targeted JS export, not native/device acceptance. iPad JS needs one fresh capture after scene visibility.


## Fresh iPad Expo JS ? 12 December 2026

[Original attachment](evidence/runs/01d-expo-ipad-js-20261212T103844Z/ipad-expo-js.json) preserved byte-for-byte; [analysis](evidence/runs/01d-expo-ipad-js-20261212T103844Z/analysis.json). Fresh run `7cb8aef4-cfb0-4ead-8dd0-0235cc4257e5`, build `3189d375980b36be5136`, mode=js, host=expo-webview, secure context/WebGPU true, RUNNING and 416 submitted frames with zero skipped/reconfigured/surface-lost frames support bounded rendering and fresh diagnostics/share smoke. All four Expo device/mode combinations now have smoke captures. Full controls/lifecycle/performance remain unvalidated; this is not exhaustive freshness-UI regression.

Startup reached first submission 31ms after its document marker (diagnostic log:548ms elapsed); neither is end-to-end launch latency or displayed-frame proof. Two previous JS attempts ended FAIL with `device lost: destroyed; ; reload to recover`, followed by pagehide. Cause/user sequence unknown; recovery remains OPEN. Final success does not erase failures or resolve the separate iPhone slow-WASM-start observation. Measurement0s/benchmark NOT RUN; cadence/memory/thermal unknown. Standalone=false is normal for Expo, not installed-PWA evidence. Earlier Expo captures used a different build; do not infer comparative performance. Previous missing-JS statements are historical and superseded by this capture.


### User clarification: deliberate device-loss testing

On 12 December, the user recalled simulating device loss and then reloading, possibly twice with different delays. This plausibly explains the two earlier `device lost: destroyed` entries; do not present them as established spontaneous crashes. The recollection is tentative and does not map each action to a recorded run. Raw errors/history remain preserved. The later successful JS snapshot supports rendering after those events, but exact recovery timing and repeated lifecycle acceptance remain unvalidated. This clarification supersedes earlier descriptions of the cause as wholly unknown; it does not resolve the separate iPhone slow JS-to-WASM startup observation or qualify sustained performance.


### User visual observation clarification

The user explicitly reports no visually observed unexpected crashes during these tests. They are unsure whether any internal reconnections occurred; internal reconnection behavior therefore remains unverified. Prior destroyed events plausibly correspond to deliberate device-loss tests per the earlier tentative recollection, and are not evidence of an observed unexpected crash. Preserve the raw diagnostic history. This distinction does not change the bounded rendering-smoke result or establish complete lifecycle/recovery/performance validation.
