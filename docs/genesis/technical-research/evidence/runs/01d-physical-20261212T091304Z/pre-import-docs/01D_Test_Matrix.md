# Prompt 01D test matrix

12 December 2026. Run `01d-20261212T082539Z`. **Local preparation does not pass any physical-device gate.** Device OS/Go versions and CA trust are user-reported. No 01D stage acceptance or deferral recorded.

| Device | Host | Mode | Render/interaction | Lifecycle | Sustained metrics | Evidence/limit |
|---|---|---|---|---|---|---|
| iPhone14Pro iOS27.1.1 | Safari | JS | NOT RUN | NOT RUN | NOT RUN | No fresh device observation/export received |
| iPhone14Pro iOS27.1.1 | Safari | Rust/WASM | NOT RUN | NOT RUN | NOT RUN | No fresh device observation/export received |
| iPhone14Pro iOS27.1.1 | Home-screen PWA | JS | NOT RUN | NOT RUN | NOT RUN | No fresh device observation/export received |
| iPhone14Pro iOS27.1.1 | Home-screen PWA | Rust/WASM | NOT RUN | NOT RUN | NOT RUN | No fresh device observation/export received |
| iPhone14Pro iOS27.1.1 | Expo Go WKWebView | JS | NOT RUN | NOT RUN | NOT RUN | No fresh device observation/export received |
| iPhone14Pro iOS27.1.1 | Expo Go WKWebView | Rust/WASM | NOT RUN | NOT RUN | NOT RUN | No fresh device observation/export received |
| iPad9 iPadOS26.6 | Safari | JS | NOT RUN | NOT RUN | NOT RUN | No fresh device observation/export received |
| iPad9 iPadOS26.6 | Safari | Rust/WASM | NOT RUN | NOT RUN | NOT RUN | No fresh device observation/export received |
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
| iPhone/iPad profile/trust | PROFILE INSTALLED; FULL TRUST BEING ENABLED | User later found full SSL trust OFF after Not Secure on both; trusted reopening pending |
| Safari entry-page load | USER-REPORTED LOADING WITH NOT SECURE | Neither trusted TLS nor rendering passed; physical tests paused at secure-origin gate |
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
