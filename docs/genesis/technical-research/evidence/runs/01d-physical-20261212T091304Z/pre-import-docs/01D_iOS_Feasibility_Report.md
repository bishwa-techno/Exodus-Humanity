# Prompt 01D - iOS/iPadOS feasibility from Windows

12 December 2026. **WORK IN PROGRESS. Local preparation is usable; stages 01D.1-3 are not accepted.** No native Metal, production stack, paid build or App Store conclusion.

## Scope and source identity

Prompt revision 2 is saved at [the authorized prompt](../development-plan/prompts/01D_iOS_Platform_Feasibility.md). Native-first and supplied revision-2 files under prototypes remain preserved. Branch `feasibility/01d-ios` was created from reviewed descendant `c4c94dc` after ancestry verification against `0f39aaf`. No reset, merge, commit or push. No AWS/EC2, scientific runtime, Android, database or production src changes.

Run: [01d-20261212T082539Z](evidence/runs/01d-20261212T082539Z/manifest.json). [Inventory](evidence/runs/01d-20261212T082539Z/inventory.json), [artifact identity](evidence/runs/01d-20261212T082539Z/artifact.json), [official sources](evidence/runs/01d-20261212T082539Z/official-sources.json) and [test matrix](01D_Test_Matrix.md) separate compile, serving, rendering and physical evidence.

## Devices and supported paths

User reports iPhone 14 Pro / iOS 27.1.1 and iPad 9th generation / iPadOS 26.6, both on the PC's Wi-Fi, both Expo Go client 58.0.8 supporting SDK58. These are user-provided prerequisites, not verified device exports. No serial, UDID or account identity is recorded. The user initially reported both devices trusted, then reported Safari entry-page loading on both with Not Secure. Full SSL trust was actually OFF and is being enabled; a trusted reopening and scene/export results are pending.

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

**Windows TLS validation FAIL:** the presented leaf was replaced by a certificate issued by `Norton Web/Mail Shield Untrusted Root`, with OU `generated by Norton Antivirus for untrusted server certificates`. It differs from our generated leaf, which validates locally. Verification was not disabled and no protection/trust settings changed. Direct-peer attempts fail as well as default client attempts. [TLS evidence](evidence/runs/01d-20261212T082539Z/tls-validation.json). Device HTTPS must be observed independently; no bypass of a Safari certificate warning is requested.

## Regression findings and limits

Five dependency-free JS tests pass: existing mesh/cadence/frame accounting plus bridge rejection and bounded/redacted logs. Artifact/route/MIME/security checks pass. Windows headless Chrome CDP regression did not qualify: early attempts included aborted WASM loading, a corrected test-harness reload defect, and later blank pages with `net::ERR_CONNECTION_RESET`. Failures were retained in separate JSONs; no workaround or fake GPU result was substituted. Norton interception is proven for TLS, but the HTTP reset's cause is not established. Current desktop GPU/PWA offline/update checks remain FAIL/NOT RUN as itemized in the matrix. Old desktop successes do not pass new code automatically. S1/S2 and unrelated Android suites were not rerun.

## Stages and next decision

- **01D.1 Safari:** current bundle and server prepared; both physical devices/modes, negative paths, lifecycle and measurements NOT RUN pending user observations/exports.
- **01D.2 PWA:** isolated `/pwa/` manifest/icons, standalone/safe-area detection, build-versioned opt-in cache and update/unregister controls prepared. Offline visual shell/JS/WASM, update recovery and ten lifecycle cycles need actual host tests; no offline authoritative simulation.
- **01D.3 Expo:** compatible candidate/runtime reported and locked source/iOS JS export ready; approved Metro is running. Actual Go pairing/account/native-control/WKWebView JS/WASM results on both devices NOT RUN.
- **01D.4 native/EAS:** conditional and NOT AUTHORIZED. [Signed device builds](https://docs.expo.dev/tutorial/eas/ios-development-build-for-devices/) have separate account/signing/provisioning requirements. Appropriate Apple membership, selected Mac/Xcode image, privacy, quotas/costs and build hooks require review before any job. [Apple's Xcode requirements](https://developer.apple.com/xcode/system-requirements/) apply; Windows/Linux EC2 cannot substitute. No native source or Apple target was added.

Recommendation: obtain fresh trusted-Safari exports first; then test home-screen and actual Expo WebView separately, diagnose failures, and compare equal workload/resolution without treating callback timing as displayed FPS. Keep PWA/Expo as candidates; no reason to jump to native Metal or select a final client stack from one host failure. See [checklist](01D_Device_Test_Checklist.md), [gate](../decisions/01D_iOS_Review_Gate.md) and [handoff](../development-plan/handoffs/01D_Codex_Handoff.md).
