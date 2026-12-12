# Prompt 01D engineering handoff

## Current end-of-session status (supersedes historical updates below)

Initial client-platform compatibility milestone COMPLETE following user review: JS and Rust/WASM smoke captured on iPhone/iPad in both Safari and Expo. Full platform/server study remains incomplete. Remaining client qualification/PWA work is deferred from this milestone, not passed. No unexpected crashes visually observed; internal reconnections unverified; prior destroyed errors plausibly deliberate tests. No final stack/production approval.

Read the [consolidated checkpoint and remaining platform studies](../../technical-research/01D_Platform_Checkpoint_2026-12-12.md) first. It includes current evidence, findings, remaining01B/client/release work, security cleanup and branch preservation. Next execution requires the user's scoped prompt.

## Historical progress updates

## Latest fresh iPad JS evidence

Fresh Expo JS capture:416 submissions,secure/GPU true,build3189d375980b36be5136,run7cb8aef4-cfb0-4ead-8dd0-0235cc4257e5. All four Expo device/mode smoke captures now exist. [Analysis](../../technical-research/evidence/runs/01d-expo-ipad-js-20261212T103844Z/analysis.json). Two prior attempts failed device-lost/destroyed; cause unknown, recovery OPEN. Benchmark0s/NOT RUN; no full lifecycle/PWA/signed-native/stage acceptance. Prior missing-JS statements below are historical.

## Latest capture correction

The iPad JS-labelled file was byte-identical to prior WASM (same run/time/mode), so iPadJS remains pending. [Review](../../technical-research/evidence/runs/01d-expo-duplicate-20261212T102902Z/analysis.json). Original files preserved. Native Share retained prior capture; exact user actions unknown. Probe now clears snapshot on mode/settings/navigation/reload/error, requires matching fresh request ID and expected mode, rejects stale/replayed messages and shows Fresh JS/WASM before enabling Share. Local helper tests pass; device retest remains. Reload Expo project if Fast Refresh did not apply. User next steps: JS, wait scene, Get diagnostics, wait Fresh JS captured, Share result. No repeat of already-recorded WASM necessary.

## Prior updates (historical where superseded)

## Latest iPhone Expo JS evidence

User pasted iPhone Expo Go/WKWebView independent JS WebGPU report: RUNNING,secure context/WebGPU,Apple adapter,138 submissions/0 skips,buildda9fffbc52bddfdbbf17,786x1098. Native diagnostics/share envelope supports bounded bridge/export path.0s measurement/null cadence/memory/thermal; standalone=false normal in WebView. No sustained/lifecycle/full-control/native Rust acceptance. [Analysis](../../technical-research/evidence/runs/01d-expo-iphone-js-20261212T102521Z/analysis.json).

Expo smoke now covers iPhone JS+WASM and iPad WASM; iPadJS remains uncaptured. PWA/full-stage/science/server gates unchanged. Normalized conversation transcription, not original-file byte identity. No runtime service/code changes, commit or push.

## Prior updates (historical where superseded)

## Latest iPad Expo WASM evidence

User supplied original text JSON now byte-preserved/hashed: iPad Expo Go/WKWebView WASM RUNNING,secure context,actualwasm_called,BrowserWebGpu,433 submissions/0 skips,buildda9fffbc52bddfdbbf17,2160x1096. Standalone=false normal in this host.0s measurement/null cadence/late/memory/thermal; no sustained/full interaction/lifecycle acceptance. [Analysis](../../technical-research/evidence/runs/01d-expo-ipad-20261212T102409Z/analysis.json).

ExpoWASM smoke now evidenced on both devices. ExpoJS/PWA/full-stage gates remain open; earlier Safari startup issue unresolved. No original file/code/service changes made for this import; no commit/push/native/cloud work.

## Prior updates (historical where superseded)

## Latest Expo physical smoke update

User pasted an iPhone Expo Go/WKWebView Rust/WASM Share result. Outer host matches innerexpo-webview, secure context and WebGPU true,wasm_called=true,BrowserWebGpu,1270 submissions/0 skips,buildda9fffbc52bddfdbbf17,786x1098. Bounded rendering plus diagnostics-return/share smoke now supported. Standalone=false is normal in this host, not a PWA failure.

measurement_s=0,benchmark NOT RUN,cadence/late/memory/thermal null; no sustained/lifecycle/full latency/native release conclusion. Other Expo modes/devices still open. [Analysis](../../technical-research/evidence/runs/01d-expo-20261212T101927Z/analysis.json) explicitly identifies selected-field transcription of a chat paste, not an original-file byte copy. No user source files overwritten. Earlier Safari startup/recovery issue remains open.

## Prior session updates (historical where superseded)


## Latest four-file Safari update

User confirmed Safari, not Home Screen. All4 JS/WASM exports now show actual rendering, secure contexts and corrected metadata IDda9fffbc52bddfdbbf17; both WASM calls true. Counts iPadJS12417/iPadWASM2754/iPhoneJS5338/iPhoneWASM324. All standalone=false; PWA/Expo remain untested. Partial measured seconds177.013/15.879/64.454(interrupted)/0; no complete300s, late trend/memory/thermal data. Protocol is30s+300s, not30min (server lifetime is separate).

Open iPhone JS-link-to-WASM startup issue: long wait and multiple refreshes before eventual render, user-reported; cause/elapsed/failed attempts not captured. Added startup-phase timing and at most7 previous local attempts per tab, plus a15s still-initializing notice with no forced failure/reload. Diagnostic build `3189d375980b36be5136` compiles and6 unit tests pass; not physically retested or a proven latency fix. Old captured builds/evidence stay preserved.

[Latest analysis](../../technical-research/evidence/runs/01d-browser-20261212T094336Z/analysis.json). Next installed-host smoke must be launched from the Home Screen icon with standalone=true; Safari rendering and PWA-route loading do not count. One targeted iPhone startup diagnostic can be collected later rather than repeating all4 merely for smoke. No full stage acceptance, native/EAS/AWS changes, commit or push.

## Earlier checkpoint details (historical where superseded)

12 December 2026. **WORK IN PROGRESS, not accepted.** Start with [today's full checkpoint](01D_Session_Checkpoint_2026-12-12.md), [report](../../technical-research/01D_iOS_Feasibility_Report.md), [matrix](../../technical-research/01D_Test_Matrix.md) and [manual sheet](../../technical-research/01D_Device_Test_Checklist.md).

Branch `feasibility/01d-ios`, HEAD `c4c94dc` at start. Uncommitted work includes revised prompt/index, web diagnostics/bridge/style and build identity, scoped PWA, asset-only HTTPS and certificate helpers, Expo source/locks and visual launcher, independent desktop harness, evidence and docs. No production/Rust-science/Android/AWS changes, commit or push.

Tools/builds, JS unit checks, asset/security checks, pinned Expo installation/iOS JS export and Metro readiness are usable bounded evidence. Windows TLS sees Norton untrusted replacement; desktop Chrome regression is not qualified. User now reports all four browser scenes visually working. Imported iPhone JS/iPad WASM exports show secure contexts and2114/1110 submissions (WASM invocation confirmed). iPhone is interrupted6.537s, iPad0s; no sustained/lifecycle acceptance. iPad route is not standalone. Two other combinations remain user-reported. Build-ID metadata inconsistency led to a prepared versioned-HTML identity fix; exact source binding/new fix physical retest remains open. Do not mark Safari/PWA/Expo passed, infer iOS memory/temperature, change protection/trust/firewall, or proceed to native/paid jobs automatically.

Approved network services: built-assets HTTPS8443 (current run30-minute bound), visible Metro LAN8081. HTTPS local stop is `scripts/feasibility/ios-web-stop.bat`; Metro Ctrl+C in its own terminal. User's device trust/Expo account actions remain user-controlled. Keep private IPs/tokens/keys/account details out of Git. See checkpoint for exact commands, profile removal and all blockers.

Source evidence run `01d-20261212T082539Z`; immutable final prepared build `6108ac43cffcc0bc87b9`. Prior attempts and old01A evidence preserved. Next stages remain independently accepted or explicitly deferred only after actual physical evidence review.

Latest import: `01d-physical-20261212T091304Z`, [analysis](../../technical-research/evidence/runs/01d-physical-20261212T091304Z/analysis.json). Originals in `IOSTestJsons/` unchanged. Prepared ID fix build `da9fffbc52bddfdbbf17` is not automatically the active listener or a device-tested build. Avoid repeating unnecessary downloads for initial smoke; remaining gates are still explicit.


### User clarification: deliberate device-loss testing

On 12 December, the user recalled simulating device loss and then reloading, possibly twice with different delays. This plausibly explains the two earlier `device lost: destroyed` entries; do not present them as established spontaneous crashes. The recollection is tentative and does not map each action to a recorded run. Raw errors/history remain preserved. The later successful JS snapshot supports rendering after those events, but exact recovery timing and repeated lifecycle acceptance remain unvalidated. This clarification supersedes earlier descriptions of the cause as wholly unknown; it does not resolve the separate iPhone slow JS-to-WASM startup observation or qualify sustained performance.


### User visual observation clarification

The user explicitly reports no visually observed unexpected crashes during these tests. They are unsure whether any internal reconnections occurred; internal reconnection behavior therefore remains unverified. Prior destroyed events plausibly correspond to deliberate device-loss tests per the earlier tentative recollection, and are not evidence of an observed unexpected crash. Preserve the raw diagnostic history. This distinction does not change the bounded rendering-smoke result or establish complete lifecycle/recovery/performance validation.
