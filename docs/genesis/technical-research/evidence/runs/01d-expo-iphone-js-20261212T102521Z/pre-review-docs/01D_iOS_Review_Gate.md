# Prompt 01D iOS/iPadOS review gate

12 December 2026. **OPEN. No stages accepted or explicitly deferred yet.** User activated revision2 Windows-first Safari/PWA/Expo investigation; prior native-first prompt is historical.

| Item | Status | Limit |
|---|---|---|
| Reviewed descendant and isolated branch | PASS | No reset/merge/commit/push |
| Existing Windows/WASM/web build preparation | PASS | No production/science changes; no Apple SDK installed |
| Devices/Go/Wi-Fi prerequisites | USER-REPORTED AVAILABLE | iPhone14Pro/iOS27.1.1; iPad9/iPadOS26.6; Go58.0.8 SDK58 |
| Temporary CA/HTTPS8443 and Metro8081 | SPECIFICALLY AUTHORIZED | Built assets/private Wi-Fi only; no firewall/Windows trust/antivirus/tunnel/cloud changes |
| Captured Safari secure-context/GPU capability | PASS for two supplied runs | secure_context=true and webgpu_available=true; earlier profile/trust warning preserved; certificate chain not exported |
| Windows actual peer TLS | FAIL | Norton untrusted replacement certificate; verification retained; no exception added |
| Current desktop GPU/PWA regression | FAIL / NOT QUALIFIED | Browser connection resets and retained failed attempts; byte-serving success is distinct |
| JS unit and asset/security assertions | PASS | Five JS tests; fifteen asset/MIME/route/security checks, no physical inference |
| 01D.1 bounded Safari render smoke | PARTIAL EVIDENCE RECEIVED | All4 new Safari exports support submissions on corrected metadata build da9fffbc52bddfdbbf17; both WASM invocations confirmed. Earlier ambiguity retained historically. |
| 01D.1 complete functional/lifecycle/performance gate | OPEN / NOT VALIDATED | No ten-cycle/pinch/negative-test/sustained proof. Latest intervals177.013/15.879/64.454(interrupted)/0s; no complete300s or comparable memory/thermal evidence |
| 01D.2 home-screen PWA JS/WASM | PREPARED / NOT RUN physically | Manifest/icons/scoped versioned cache and controls exist; installation/offline/update/lifecycle require device evidence |
| 01D.3 iPhone Expo Go WKWebView WASM | PASS bounded physical smoke | [Pasted evidence](../technical-research/evidence/runs/01d-expo-20261212T101927Z/analysis.json):secure context,actual WASM,1270 submissions,diagnostics/share path. No sustained/lifecycle acceptance |
| 01D.3 iPad Expo Go WKWebView WASM | PASS bounded physical smoke | [Original export](../technical-research/evidence/runs/01d-expo-ipad-20261212T102409Z/ipad-expo-wasm.json):actualWASM,secure context,433 submissions,diagnostics/share;0s measured |
| 01D.3 remaining Expo modes/full gate | OPEN / NOT VALIDATED | ExpoJS on both devices,complete native controls/lifecycle/comparable metrics remain open |
| Memory/thermal iOS footprint | UNMEASURED / BLOCKED | No comparable source/instrumentation; null, not JS heap or subjective temperature |
| 01D.4 native Metal/EAS/signing | CONDITIONAL / NOT AUTHORIZED | Separate paid/account/signing/build-infrastructure review; no Mac/EC2 substitute |
| Final client stack/App Store/production | NOT APPROVED | Web, PWA and Go are separate candidates, not native Metal acceptance |

Accept or explicitly defer 01D.1-3 individually after actual evidence review. Matching workload/build/resolution, 30s warmup/300s measurement x3 where practical and ten normal lifecycle cycles apply per device/host/mode. Unknown values stay null. Compile/serve, user trust statements and Expo JS export cannot pass rendering/performance. Diagnose browser/WebView failures before choosing native; no new native implementation follows automatically.

See [report](../technical-research/01D_iOS_Feasibility_Report.md), [matrix](../technical-research/01D_Test_Matrix.md), [physical checklist](../technical-research/01D_Device_Test_Checklist.md) and [handoff](../development-plan/handoffs/01D_Codex_Handoff.md). Linux01B remains after iOS review with separate AWS/OS/security/cost authorization; scientific discussion may proceed independently.


Physical evidence: [import analysis](../technical-research/evidence/runs/01d-physical-20261212T091304Z/analysis.json). Treat iPad PWA-route-in-tab export with standalone=false as browser proof only. Both modes on both devices are user-reported visible, but only two combinations have instrumented snapshots. Full stage acceptance/explicit deferral remains pending; fewer downloads were not interpreted as approval to waive criteria.

Build-ID cache discrepancy was found during evidence review. Versioned-HTML identity fix is prepared, not physically retested. See the import analysis; this does not negate recorded submissions or qualify an exact source/performance result.

Latest [four-file browser analysis](../technical-research/evidence/runs/01d-browser-20261212T094336Z/analysis.json): user confirmed Safari, all standalone=false. Startup/recovery gate has an OPEN iPhone JS-to-WASM slow-load/multiple-refresh observation. Final success does not close it; diagnostic timing build is prepared, not a proven repair. No PWA/Expo/native acceptance or criteria waiver follows.

For Expo, standalone=false is normal. Do not apply the PWA standalone=true criterion to a WKWebView; also do not treat Expo Go as an independently signed Genesis native app.
