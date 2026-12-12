# Prompt 01D test matrix

**Current disposition, 12 December:** initial client-platform compatibility milestone complete following user review; full qualification deferred/unvalidated, Linux/server study outstanding. Both Safari and Expo have JS/WASM smoke on both devices. No unexpected crashes visually observed; internal reconnections unverified. No final stack or production approval. See [consolidated progress and remaining studies](01D_Platform_Checkpoint_2026-12-12.md); earlier dated entries retain historical status.

12 December 2026. Run `01d-20261212T082539Z`. **Bounded physical browser rendering smoke is now supported; full stages remain OPEN.** Four new exports support JS and WASM rendering on both user-attributed devices, all from Safari as explicitly confirmed. Standalone PWA remains unverified. Separate iPhone and iPad Expo/WKWebView WASM reports now support physical smoke on both devices; Expo JS and WASM smoke is captured on both devices; full lifecycle/performance remain open. No lifecycle/performance or stage acceptance/deferral is inferred.

| Device | Host | Mode | Render/interaction | Lifecycle | Sustained metrics | Evidence/limit |
|---|---|---|---|---|---|---|
| iPhone14Pro (user-attributed) | Safari tab | JS | PASS captured rendering smoke; complete interaction unverified | NOT VALIDATED (ten cycles) | INVALID_INTERRUPTED; 64.454/300s | [JSON](evidence/runs/01d-browser-20261212T094336Z/exports/iphone14pro-safari-js.json): 5338 submissions; secure context; standalone=false |
| iPhone14Pro (user-attributed) | Safari tab | Rust/WASM | PASS captured rendering smoke; complete interaction unverified | NOT VALIDATED (ten cycles) | NOT RUN; 0.000/300s | [JSON](evidence/runs/01d-browser-20261212T094336Z/exports/iphone14pro-safari-wasm.json): 324 submissions; secure context; standalone=false; user reported slow switch/multiple refreshes before recovery |
| iPhone14Pro | Home-screen PWA | JS | NOT RUN | NOT RUN | NOT RUN | Latest exports were confirmed opened from Safari; no separate host evidence |
| iPhone14Pro | Home-screen PWA | Rust/WASM | NOT RUN | NOT RUN | NOT RUN | Latest exports were confirmed opened from Safari; no separate host evidence |
| iPhone (model user-attributed) | Expo Go WKWebView | JS | PASS bounded render + diagnostics/share | NOT VALIDATED | NOT RUN;0/300s | [Pasted JSON transcription](evidence/runs/01d-expo-iphone-js-20261212T102521Z/iphone-expo-js-transcribed.json):138 submissions,secure_context=true,host=expo-webview |
| iPhone (model user-attributed) | Expo Go WKWebView | Rust/WASM | PASS bounded rendering + diagnostics/share return | NOT VALIDATED | NOT RUN; 0/300s | [Selected pasted report](evidence/runs/01d-expo-20261212T101927Z/share-result-selected.json):1270 submissions,wasm_called=true,secure_context=true,host=expo-webview |
| iPad9 (user-attributed) | Safari tab | JS | PASS captured rendering smoke; complete interaction unverified | NOT VALIDATED (ten cycles) | NOT RUN; 177.013/300s | [JSON](evidence/runs/01d-browser-20261212T094336Z/exports/ipad9-safari-js.json): 12417 submissions; secure context; standalone=false |
| iPad9 (user-attributed) | Safari tab | Rust/WASM | PASS captured rendering smoke; complete interaction unverified | NOT VALIDATED (ten cycles) | NOT RUN; 15.879/300s | [JSON](evidence/runs/01d-browser-20261212T094336Z/exports/ipad9-safari-wasm.json): 2754 submissions; secure context; standalone=false |
| iPad9 | Home-screen PWA | JS | NOT RUN | NOT RUN | NOT RUN | Latest exports were confirmed opened from Safari; no separate host evidence |
| iPad9 | Home-screen PWA | Rust/WASM | NOT RUN | NOT RUN | NOT RUN | Latest exports were confirmed opened from Safari; no separate host evidence |
| iPad9 (user-attributed) | Expo Go WKWebView | JS | PASS bounded render + fresh diagnostics/share | NOT VALIDATED; likely deliberate device-loss tests (user recollection) | NOT RUN; 0/300s | [Fresh original](evidence/runs/01d-expo-ipad-js-20261212T103844Z/ipad-expo-js.json):416 submissions; build3189d375980b36be5136 |
| iPad (model user-attributed) | Expo Go WKWebView | Rust/WASM | PASS bounded render + diagnostics/share | NOT VALIDATED | NOT RUN; 0/300s | [Original export](evidence/runs/01d-expo-ipad-20261212T102409Z/ipad-expo-wasm.json):433 submissions,wasm_called=true,secure_context=true |

For each row also record secure context, navigator.gpu, adapter/device, actual submissions, fresh export/build ID, touch/preset/scale, resize/orientation, recovery and failure reasons. PWA adds installation/standalone, lock/unlock, offline and update/cache controls. WebView adds pairing/account/native controls, origin/message rejection and process recovery when testable.

| Local assertion | Status | Evidence/meaning |
|---|---|---|
| Reviewed ancestry and isolated branch | PASS | `c4c94dc` descendant; no reset/merge/push |
| Tool/disk inventory | PASS | `inventory.json`; no Apple SDK/local Mac assumed |
| Existing Rust/WASM and production web build | PASS | `artifact.json`, immutable files/build ID; no typecheck |
| Dependency-free JS tests | PASS | Five tests; mesh/outcome/cadence, bridge/origin/schema/size and bounded/redacted logs |
| Asset byte/MIME and sensitive-path/stop restrictions | PASS | `asset-server-checks.json`, 15 assertions; not rendering |
| Local certificate generation/leaf verification | PASS | Approved three-day CA/leaf; no Windows trust or AV changes |
| Windows actual HTTPS peer trust | FAIL | `tls-validation.json`: Norton untrusted-root replacement; no TLS bypass |
| Captured browser secure-context capability | PASS in all4 latest Safari exports | secure_context=true,webgpu_available=true throughout; no certificate issuer/chain is exported |
| Safari entry/load/visible scenes | USER-REPORTED WORKING for all4 combinations | Earlier Not Secure/full-trust-OFF sequence preserved; two later exports provide secure-context/submission evidence |
| Current Chrome GPU regression | FAIL | `desktop-cdp-attempt1.json`, retries2-4; aborted stream/connection reset; test reload defect also preserved |
| PWA offline/update/lifecycle in current desktop harness | NOT RUN to completion | Harness failed before qualifying these stages; static cache strategy is not a pass |
| Full original TypeScript/Playwright | BLOCKED | Quarantine unresolved; no restore/exclusion |
| Exact Expo SDK58 package provenance/lock | PASS within metadata review | Verified registry archive, exact native-module table, 502 locked dependency entries, TypeScript absent |
| Expo local installation | PASS | 482 applicable packages, scripts disabled; not runtime proof |
| Final Expo iOS JavaScript export | PASS | `expo-bundle-final.json`; not Expo web/native IPA/physical execution |
| Approved Metro LAN8081 readiness | PASS | `metro-status.json`; pairing/account/native host pending |
| Signed native app/static Rust Apple library/Metal | NOT RUN | Separate conditional approval/Apple infrastructure/signing required |
| Physical memory/thermal instrumentation | BLOCKED / UNMEASURED | No authorized Mac/Instruments or comparable actual footprint/temperature source; values null |
| Safari/PWA/WebView 30s+300s x3 and ten cycles | NOT RUN | Await user interaction/exports; never infer from server/compile checks |
| S1/S2, Android regression, AWS/EC2 | NOT RUN intentionally | Unrelated, preserved; no cloud access |

Raw local Chrome profiles, addresses, keys, account/device IDs and server tokens remain ignored; see [report](01D_iOS_Feasibility_Report.md) and [test sheet](01D_Device_Test_Checklist.md).


## Earlier physical import 01d-physical-20261212T091304Z (historical)

[Analysis](evidence/runs/01d-physical-20261212T091304Z/analysis.json) retains source/canonical hashes, exact timestamps, device attribution and limits. Both exports report metadata ID `4a64e96d931dcd640fdf`, which has a retained manifest. However, the iPad export contains a newer schema marker absent from that archived JS; exact bundle binding is unverified. A separately cached build.json can be stale under the PWA worker. The renderer now reads ID from versioned HTML; prepared fix build `da9fffbc52bddfdbbf17` is not physically retested. Both are medium mesh,seed42,eight bodies,scale1, but different devices/resolutions: iPhone786x1390,DPR3 (render DPR capped2); iPad2160x1448,DPR2. No JS/WASM performance comparison is valid. iPhone short cadence58.82FPS/p95 17ms belongs to an interrupted6.537s sample, not sustained acceptance. iPad cadence/late/memory/thermal/input metrics are null or empty.

The iPad `host=home-screen-candidate` reflects a route; `standalone=false` prevents counting an installed PWA PASS. iPhone UA contains OS18_7/Version27.2 while prior Settings report was27.1.1; iPad uses Macintosh UA. Retain these as separate sources; models/OS are not authenticated by the exports. All home-screen standalone/Expo/native/lifecycle/sustained gates remain unvalidated.


## Latest four-file browser import: 01d-browser-20261212T094336Z

[Analysis](evidence/runs/01d-browser-20261212T094336Z/analysis.json). All4 report coherent metadata ID `da9fffbc52bddfdbbf17`, secure_context/webgpu_available true, positive submissions and standalone=false; both WASM runs have wasm_called=true. This is the corrected HTML-ID build, distinct from earlier ambiguous metadata. Originals and prior evidence are preserved.

Available partial callback cadence is about58.82FPS/p95 17ms for iPad JS, iPad WASM and iPhone JS. iPhone JS is invalidated by hide/show interruption; other intervals are shorter than300s, late trend is null throughout and iPhone WASM cadence is null. These are not sustained target passes or a JS/WASM speed ranking. iPhone JS has10 input-to-callback samples, maximum22ms, not a full interaction/latency validation. No memory/thermal footprint is measured.

**Open finding:** iPhone JS-to-WASM navigation was slow and needed several manual refreshes before eventual success (user report). No timing or failed-attempt export identifies cause; final RUNNING does not pass startup/recovery reliability. New diagnostic build `3189d375980b36be5136` adds phase timings, a non-failing15s still-initializing message and at most7 prior attempts retained locally per tab. It compiles and6 unit tests pass, but does not yet prove a fix for the delay.

The benchmark is30 seconds warmup plus300 seconds measurement (5min30s uninterrupted), three repetitions where practical. The30/60-minute values refer to server lifetime, not per-test duration. Incomplete tests are retained as incomplete, not failed merely because the full duration was not attempted.


## iPhone Expo Go/WKWebView WASM share result

[Analysis](evidence/runs/01d-expo-20261212T101927Z/analysis.json). User pasted the native Share result wrapper and embedded WebView report: host=expo-webview, secure_context/webgpu_available true,wasm_called=true, BrowserWebGpu,1270 submissions/0 skips,medium seed42/eight bodies,786x1098,DPR3,reported buildda9fffbc52bddfdbbf17. This supports the iPhone WKWebView WASM rendering and bounded requested-diagnostics/share path, not every native control.

Standalone=false is expected for this WebView host, not a failure and not installed-PWA evidence. Production web build sits inside the Expo development shell; no independent native release/Rust Metal inference. measurement_s=0,benchmark NOT RUN,cadence/late/memory/thermal null. Input callback proxies present (observed0-19ms) are not touch-to-photon or a full latency gate. Remaining iPhone ExpoJS/iPad ExpoJS+WASM and lifecycle/sustained tests remain unvalidated.

The evidence file is a selected-field transcription of the chat paste, not a byte-identical original JSON file; full feature/log-detail/input sequences were explicitly omitted. Prior user files and all earlier evidence remain unchanged.


## iPad Expo Go/WKWebView WASM export

[Analysis](evidence/runs/01d-expo-ipad-20261212T102409Z/analysis.json), [byte-preserved original](evidence/runs/01d-expo-ipad-20261212T102409Z/ipad-expo-wasm.json). RUNNING,secure_context/webgpu_available true,wasm_called=true,BrowserWebGpu,433 submissions/0 skips. Native Share envelope matches innerexpo-webview. Reported buildda9fffbc52bddfdbbf17,medium/scale1,seed42/eight bodies,2160x1096. User attributes this to iPad; Macintosh UA is retained without inventing model/OS.

Standalone=false is expected for Expo WebView.0s measurement,NOT RUN benchmark,null cadence/late/memory/thermal,empty input samples. No sustained/interaction/lifecycle/standalone-PWA/native Rust conclusion. Together with the iPhone report, both devices now have ExpoWASM smoke evidence; ExpoJS remains uncaptured.


## iPhone Expo Go/WKWebView JS received

[Analysis](evidence/runs/01d-expo-iphone-js-20261212T102521Z/analysis.json), [normalized pasted report](evidence/runs/01d-expo-iphone-js-20261212T102521Z/iphone-expo-js-transcribed.json). RUNNING/secure_context/webgpu_available true,expo-webview,138 submitted/0 skipped frames,Apple adapter,medium/scale1,786x1098,reported buildda9fffbc52bddfdbbf17. Independent JS mode, not a WASM claim.0s measurement/null cadence/late/memory/thermal/empty input samples; no sustained or complete functional/lifecycle pass. Standalone=false expected in Expo. iPhone now has both Expo mode smoke reports; iPad WASM is captured, iPad JS remains open.


## Duplicate iPad submission and capture freshness

[Review](evidence/runs/01d-expo-duplicate-20261212T102902Z/analysis.json): `text-4748-AD2A-43-0.txt` is byte-identical to earlier `text-4958-BAB9-7F-0.txt`, with modewasm,run56062e95-0127-439d-9913-dd43f0e1f424,time2026-12-12T10:20:05.240Z,433 submissions. It is not new JS evidence; originals preserved and JS remains pending.

The probe previously retained its last captured report across mode changes. Exact user action sequence is unknown, but this workflow trap is corrected: mode/settings/navigation/reload/error invalidates Share; fresh explicit request ID must match; stale/replayed replies are rejected; captured mode must match requested mode and is shown in status. Requires device retest; helper freshness tests and iOS JS export are separate local validation, not an iPad JS pass.


## Fresh iPad Expo JS ? 12 December 2026

[Original attachment](evidence/runs/01d-expo-ipad-js-20261212T103844Z/ipad-expo-js.json) preserved byte-for-byte; [analysis](evidence/runs/01d-expo-ipad-js-20261212T103844Z/analysis.json). Fresh run `7cb8aef4-cfb0-4ead-8dd0-0235cc4257e5`, build `3189d375980b36be5136`, mode=js, host=expo-webview, secure context/WebGPU true, RUNNING and 416 submitted frames with zero skipped/reconfigured/surface-lost frames support bounded rendering and fresh diagnostics/share smoke. All four Expo device/mode combinations now have smoke captures. Full controls/lifecycle/performance remain unvalidated; this is not exhaustive freshness-UI regression.

Startup reached first submission 31ms after its document marker (diagnostic log:548ms elapsed); neither is end-to-end launch latency or displayed-frame proof. Two previous JS attempts ended FAIL with `device lost: destroyed; ; reload to recover`, followed by pagehide. Cause/user sequence unknown; recovery remains OPEN. Final success does not erase failures or resolve the separate iPhone slow-WASM-start observation. Measurement0s/benchmark NOT RUN; cadence/memory/thermal unknown. Standalone=false is normal for Expo, not installed-PWA evidence. Earlier Expo captures used a different build; do not infer comparative performance. Previous missing-JS statements are historical and superseded by this capture.


### User clarification: deliberate device-loss testing

On 12 December, the user recalled simulating device loss and then reloading, possibly twice with different delays. This plausibly explains the two earlier `device lost: destroyed` entries; do not present them as established spontaneous crashes. The recollection is tentative and does not map each action to a recorded run. Raw errors/history remain preserved. The later successful JS snapshot supports rendering after those events, but exact recovery timing and repeated lifecycle acceptance remain unvalidated. This clarification supersedes earlier descriptions of the cause as wholly unknown; it does not resolve the separate iPhone slow JS-to-WASM startup observation or qualify sustained performance.


### User visual observation clarification

The user explicitly reports no visually observed unexpected crashes during these tests. They are unsure whether any internal reconnections occurred; internal reconnection behavior therefore remains unverified. Prior destroyed events plausibly correspond to deliberate device-loss tests per the earlier tentative recollection, and are not evidence of an observed unexpected crash. Preserve the raw diagnostic history. This distinction does not change the bounded rendering-smoke result or establish complete lifecycle/recovery/performance validation.
