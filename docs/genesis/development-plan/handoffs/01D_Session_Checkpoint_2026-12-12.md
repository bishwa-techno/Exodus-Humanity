# 01D checkpoint - 12 December 2026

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

**IN PROGRESS / PHYSICAL BROWSER SMOKE RECEIVED; FULL GATES OPEN.** Stages01D.1-3 are not accepted. Local source/build/setup exists, with retained failures. No final stack/native Metal/production approval.


## Latest physical evidence update

User reports JS and WASM visually working on both devices. Two exports from `IOSTestJsons/` were preserved and reviewed: iPhone JS2114 submissions and iPad WASM1110 withwasm_called=true, both secure_context/webgpu_available true. This supersedes the earlier Not Secure/enabling-trust blocker below for these captured browser capability runs; no certificate chain is exported. Other two combinations are user-reported only.

iPhone benchmark INVALID_INTERRUPTED,6.537s; iPad0s/cadence null. No sustained/ten-cycle/input/memory/thermal acceptance. iPad host is home-screen-candidate but standalone=false: a browser-tab route, not installed PWA. Models/OS remain user-attributed; retain differing/reduced UA fields without inventing device identity.

Both metadata IDs say4a64e96d931dcd640fdf, but iPad contains a later schema marker. Exact build binding remains unverified; PWA could cache old build.json while loading newer HTML/JS. Fixed ID delivery in versioned HTML instead of a separate metadata fetch. Prepared build `da9fffbc52bddfdbbf17` compiles, not physically retested and not automatically swapped into an active immutable listener. Next prepare/stop/serve explicitly before collecting exact-build evidence; no need to repeat every download for this initial smoke result.

[Physical import analysis](../../technical-research/evidence/runs/01d-physical-20261212T091304Z/analysis.json) and canonical exports retain source hashes; originals unchanged. Full01D.1 functional/lifecycle/sustained, standalone PWA, actual Expo WebView and native/EAS remain OPEN or NOT RUN; user reducing downloads is not a criteria waiver. Initial preparation details below are historical where superseded by this update.

## Git and scope

Root `D:\Exodus\Exodus-Humanity`; branch `feasibility/01d-ios`, created safely from `c4c94dc` (reviewed descendant of `0f39aaf`). The old handoff HEAD was superseded by user commits before this task. Preserve all tracked/untracked work; no reset/clean/merge/commit/push. Revision2 prompt is now `docs/genesis/development-plan/prompts/01D_iOS_Platform_Feasibility.md`; prior prototype prompt revisions remain intact. Read root AGENTS, master vision, Genesis baseline/kickoff/architecture, [01D report](../../technical-research/01D_iOS_Feasibility_Report.md), [matrix](../../technical-research/01D_Test_Matrix.md), [gate](../../decisions/01D_iOS_Review_Gate.md) and [checklist](../../technical-research/01D_Device_Test_Checklist.md).

## User-provided device/runtime and permissions

- iPhone14Pro, iOS27.1.1; iPad9, iPadOS26.6. Both Expo Go58.0.8 supporting SDK58. Same private Wi-Fi; private device/laptop IPs are in the conversation/local runtime only, not public evidence.
- User approved a three-day local CA/certificate under ignored `.local/ios-certificates`, asset-only HTTPS on private PC port8443 for at most60 minutes, and manual trust/removal on devices. No Windows trust-store, firewall, antivirus, tunnel or cloud changes.
- User separately approved Expo Metro LAN8081. A visible user-controlled terminal was opened; `/status` readiness passed. User handles any existing-account sign-in in CLI/Go; no account creation, paid membership or credential transfer is authorized.
- User initially said both devices trusted, then reported Safari entry-page load on both with **Not Secure**. Follow-up found full SSL trust was OFF; user is enabling it. Current pending question asks whether warning is gone and requests four JS/WASM scene results. Do not claim trusted TLS/rendering/performance from entry-page load. Stop on warnings; no bypass.

## Prepared and verified

- Current Rust/WASM and isolated Vite/React production bundle builds; final build `6108ac43cffcc0bc87b9`. Shared scene/core/WGSL unchanged; added reset/scale/reload/copy, bounded log, fresh build/run export, host/standalone/capability detection and explicit injected failure paths. Failed secure contexts can report diagnostics without relying on crypto.randomUUID.
- `/pwa/` is an explicit opt-in manifest/icon/worker scope; versioned cache, paired hashed assets, offline visual shell only, update and unregister/clear controls. Safari `/poc/` is not controlled by PWA worker. Physical offline/update/lifecycle behavior NOT RUN.
- Five JS unit tests pass; 15 local asset byte/MIME/path/stop restrictions pass. Actual desktop Chrome GPU regression failed/was not qualified: aborted stream and connection reset/blank page, plus a separately corrected harness reload defect. All attempts retained; final diagnostic-only update built, not treated as a new GPU pass. Full original TypeScript/Playwright remains blocked by quarantine.
- Windows HTTPS verification observed a leaf replaced by **Norton Web/Mail Shield Untrusted Root**, unlike the generated leaf, which verifies locally. No TLS validation disabled or security changes made. Device TLS may differ; pending observations required. Do not attribute HTTP resets to Norton without further evidence.
- Expo exact pins:58.1.3 / React19.3.0 / RN0.88.2 / WebView14.0.1 / safe-area5.11.1. Chosen from verified Expo package table (initial58.0.0 table used pre-release RN and was superseded). Locked graph502 entries, registry integrity, no TypeScript; install482 packages with scripts disabled. Final iOS JavaScript export610 modules succeeds, not a native IPA/device result. About305MB module payload, cache/transfer additional and not measured as network bytes.
- Native controls/WebView source restricts approved HTTPS origin and `/poc/`, messages/version/size, navigation and file access; gestures/render loop stay in web host. Go native-module capability is limited to its prebuilt libraries. No custom native Rust module/source/signing or Apple target was added.
- Local graceful stop now uses a private token-file request rather than HTTPS, so the observed Windows certificate replacement does not prevent shutdown. Actual owned server stop/exit0 verified. Handshake/IO and total server duration are bounded.

## Current running services and commands

HTTPS asset server was refreshed to final build with a **30-minute** bound; URL was provided privately in chat. It may expire before the next session. Metro8081 is in a visible terminal and remains user-controlled until Ctrl+C. Inspect current status before reusing/stopping; never stop unrelated Node/Chrome/emulator processes.

```powershell
cd D:\Exodus\Exodus-Humanity
# Preparation/build only; no device listener.
.\scripts\feasibility\ios-web.bat --prepare
# Replace with actual PC private Wi-Fi address; no device IPs.
$pcLanIp = Read-Host 'PC private Wi-Fi IPv4'
.\scripts\feasibility\ios-web.bat --serve --bind $pcLanIp --port 8443 --allow-lan --cert .local/ios-certificates/server.pem --key .local/ios-certificates/server.key --ca .local/ios-certificates/ca.pem --minutes 30
# Another terminal: local graceful stop, no PID termination.
.\scripts\feasibility\ios-web-stop.bat
# Dedicated visible Expo LAN terminal/QR (after approved setup):
.\scripts\feasibility\expo-visual.bat
```

Do not run prepare concurrently with an active mutable desktop build. Mobile sites are immutable snapshots; stop/restart on the same origin to test updates. Current certificate generation refuses overwrite; after expiration review/recreate only with applicable authorization and remove old device trust. Transfer only `.local/ios-certificates/Genesis-01D-Temporary-CA.cer`, never `.key`. Remove the specific test profile under General/VPN & Device Management and verify trust removal when finished. Windows trust/firewall/Norton remain unchanged.

## Evidence and next step

Run [01d-20261212T082539Z](../../technical-research/evidence/runs/01d-20261212T082539Z/manifest.json) has inventory, official sources, device prerequisites/approvals, package integrity/license/lock review, artifact hashes, build/asset checks, Windows TLS failure and separate desktop attempts. Raw profiles, IPs, tokens, private keys and any account console output remain ignored. `physical-observations.json` preserves the Not Secure/full-trust-OFF sequence. No benchmark results were overwritten; S1/S2/Android/AWS were not run.

Next: retain captured functional progress and review which remaining lifecycle/performance/PWA/Expo gate to test. The captured smoke does not require all four duplicate downloads; exact-build acceptance needs a later coherent-ID export. Analyze actual errors before PWA install/offline/update/ten-cycle and sustained runs. Then actual Expo pairing/native controls/WKWebView test, same separate modes/protocol. Stage01D.4 EAS/native stays conditional: review actual web/PWA/WebView evidence and distribution need first, then separately approve any membership/account/signing/cloud/remote Mac path. No Apple-native acceptance from JS export; no Windows/WSL/EC2 substitute for Xcode. Existing EC2 is reserved for later separately scoped01B, no AWS access now.


### User clarification: deliberate device-loss testing

On 12 December, the user recalled simulating device loss and then reloading, possibly twice with different delays. This plausibly explains the two earlier `device lost: destroyed` entries; do not present them as established spontaneous crashes. The recollection is tentative and does not map each action to a recorded run. Raw errors/history remain preserved. The later successful JS snapshot supports rendering after those events, but exact recovery timing and repeated lifecycle acceptance remain unvalidated. This clarification supersedes earlier descriptions of the cause as wholly unknown; it does not resolve the separate iPhone slow JS-to-WASM startup observation or qualify sustained performance.


### User visual observation clarification

The user explicitly reports no visually observed unexpected crashes during these tests. They are unsure whether any internal reconnections occurred; internal reconnection behavior therefore remains unverified. Prior destroyed events plausibly correspond to deliberate device-loss tests per the earlier tentative recollection, and are not evidence of an observed unexpected crash. Preserve the raw diagnostic history. This distinction does not change the bounded rendering-smoke result or establish complete lifecycle/recovery/performance validation.
