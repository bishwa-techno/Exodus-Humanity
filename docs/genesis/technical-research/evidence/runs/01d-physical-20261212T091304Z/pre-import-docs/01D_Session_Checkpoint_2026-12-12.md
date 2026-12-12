# 01D checkpoint - 12 December 2026

**IN PROGRESS / WAITING FOR PHYSICAL TRUSTED-ORIGIN RESULTS.** Stages01D.1-3 are not accepted. Local source/build/setup exists, with retained failures. No final stack/native Metal/production approval.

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

Next: receive confirmation of trusted Safari reopening, then fresh per-device JS/WASM visible-scene/capability/submission exports. Analyze actual errors before PWA install/offline/update/ten-cycle and sustained runs. Then actual Expo pairing/native controls/WKWebView test, same separate modes/protocol. Stage01D.4 EAS/native stays conditional: review actual web/PWA/WebView evidence and distribution need first, then separately approve any membership/account/signing/cloud/remote Mac path. No Apple-native acceptance from JS export; no Windows/WSL/EC2 substitute for Xcode. Existing EC2 is reserved for later separately scoped01B, no AWS access now.
