# Prompt 01D test matrix

12 December 2026. Run `01d-20261212T082539Z`. **Bounded physical browser rendering smoke is now supported; full stages remain OPEN.** User reports JS and WASM visually working on both devices. Two supplied exports support iPhone JS and iPad WASM; other two combinations remain user-reported. No lifecycle/performance or stage acceptance/deferral is inferred.

| Device | Host | Mode | Render/interaction | Lifecycle | Sustained metrics | Evidence/limit |
|---|---|---|---|---|---|---|
| iPhone14Pro (Settings OS reported27.1.1) | Safari tab | JS | PASS captured render smoke; interaction unverified | Visibility events logged; no10-cycle proof | INVALID_INTERRUPTED,6.537s only | [JSON](evidence/runs/01d-physical-20261212T091304Z/exports/iphone-safari-js.json):2114 submissions, secure context |
| iPhone14Pro (Settings OS reported27.1.1) | Safari tab | Rust/WASM | USER-REPORTED visible | NOT VALIDATED | NOT RUN | No matching export supplied; user reports visual success |
| iPhone14Pro iOS27.1.1 | Home-screen PWA | JS | NOT RUN | NOT RUN | NOT RUN | No fresh device observation/export received |
| iPhone14Pro iOS27.1.1 | Home-screen PWA | Rust/WASM | NOT RUN | NOT RUN | NOT RUN | No fresh device observation/export received |
| iPhone14Pro iOS27.1.1 | Expo Go WKWebView | JS | NOT RUN | NOT RUN | NOT RUN | No fresh device observation/export received |
| iPhone14Pro iOS27.1.1 | Expo Go WKWebView | Rust/WASM | NOT RUN | NOT RUN | NOT RUN | No fresh device observation/export received |
| iPad9 (Settings OS reported26.6) | Safari tab | JS | USER-REPORTED visible | NOT VALIDATED | NOT RUN | No matching export supplied; user reports visual success |
| iPad9 (Settings OS reported26.6) | Safari tab on PWA-candidate route | Rust/WASM | PASS captured render smoke; interaction unverified | NOT VALIDATED | NOT RUN,0s measured | [JSON](evidence/runs/01d-physical-20261212T091304Z/exports/ipad-safari-tab-wasm.json):1110 submissions,wasm_called=true,standalone=false |
| iPad9 iPadOS26.6 | Home-screen PWA | JS | NOT RUN | NOT RUN | NOT RUN | No fresh device observation/export received |
| iPad9 iPadOS26.6 | Home-screen PWA | Rust/WASM | NOT RUN | NOT RUN | NOT RUN | No fresh device observation/export received |
| iPad9 iPadOS26.6 | Expo Go WKWebView | JS | NOT RUN | NOT RUN | NOT RUN | No fresh device observation/export received |
| iPad9 iPadOS26.6 | Expo Go WKWebView | Rust/WASM | NOT RUN | NOT RUN | NOT RUN | No fresh device observation/export received |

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
| Captured browser secure-context capability | PASS in the two supplied exports | secure_context=true,webgpu_available=true on both; no certificate issuer/chain is exported |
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


## Physical import 01d-physical-20261212T091304Z

[Analysis](evidence/runs/01d-physical-20261212T091304Z/analysis.json) retains source/canonical hashes, exact timestamps, device attribution and limits. Both exports report metadata ID `4a64e96d931dcd640fdf`, which has a retained manifest. However, the iPad export contains a newer schema marker absent from that archived JS; exact bundle binding is unverified. A separately cached build.json can be stale under the PWA worker. The renderer now reads ID from versioned HTML; prepared fix build `da9fffbc52bddfdbbf17` is not physically retested. Both are medium mesh,seed42,eight bodies,scale1, but different devices/resolutions: iPhone786x1390,DPR3 (render DPR capped2); iPad2160x1448,DPR2. No JS/WASM performance comparison is valid. iPhone short cadence58.82FPS/p95 17ms belongs to an interrupted6.537s sample, not sustained acceptance. iPad cadence/late/memory/thermal/input metrics are null or empty.

The iPad `host=home-screen-candidate` reflects a route; `standalone=false` prevents counting an installed PWA PASS. iPhone UA contains OS18_7/Version27.2 while prior Settings report was27.1.1; iPad uses Macintosh UA. Retain these as separate sources; models/OS are not authenticated by the exports. All home-screen standalone/Expo/native/lifecycle/sustained gates remain unvalidated.
