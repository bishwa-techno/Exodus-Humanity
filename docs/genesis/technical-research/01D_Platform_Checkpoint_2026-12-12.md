# Platform feasibility checkpoint - 12 December 2026

## Decision and scope

Following the user review, the **initial client-platform compatibility milestone is complete**. This closes the bounded question of whether the experimental scene can run on the tested client routes. It does not mean every criterion in Prompt 01D passed, that the whole platform/server study is complete, or that a final stack or production implementation is approved. Remaining mobile qualification and optional PWA work are deferred from this initial milestone, not recorded as passes. Linux/server feasibility remains a separate study.

Exodus and Genesis remain distinct. These findings concern Exoplanet: Genesis Mode A experimental clients; no scientific model, production application, final technology selection or cloud infrastructure was implemented today.

## Findings and evidence

| Area | Finding | Practical limit |
|---|---|---|
| Safari on iPhone 14 Pro and iPad 9 (models user-attributed) | JS and Rust/WASM each rendered; four exports record secure contexts and GPU submissions | Safari tabs, not installed PWAs; no complete sustained measurement |
| Expo Go / WKWebView on both devices | JS and Rust/WASM each have rendering and requested diagnostics/share evidence | Development shell hosting web rendering; not a signed Genesis app or native Rust/Metal view |
| Fresh iPad Expo JS | 416 submissions, secure context/WebGPU true, build3189d375980b36be5136, run7cb8aef4-cfb0-4ead-8dd0-0235cc4257e5 | Benchmark NOT RUN, 0s measurement; cadence/memory/thermal unknown |
| Observed reliability | User explicitly saw no unexpected crashes | Internal reconnections were not observed/instrumented sufficiently to establish their absence |
| Device-loss history | Two earlier destroyed errors plausibly reflect the user's deliberate device-loss/reload tests | User's recollection is tentative; exact action-to-run mapping and recovery durations are not established |
| iPhone Safari JS-to-WASM switch | Eventually loaded after a long wait and multiple refreshes, per user | Cause remains open; successful final rendering is not a startup repair verification |
| Desktop/browser and Android (prior evidence) | Existing desktop/browser proofs, ARM64/x86-64 Android APK builds, 32 emulator assertions and user-reported phone execution remain valid within their recorded scope | Today's iOS work did not rerun or broaden those results |

The iPad user agent presents Macintosh; classification follows the user's device attribution, not a claim of a Mac test. Device models/OS versions are user-reported. Standalone=false is expected in Expo and disqualifies a claim of installed-PWA testing for Safari exports. Mixed build IDs and viewport sizes do not establish comparative performance.

## Work completed today

- Prepared separate Safari/PWA routes, versioned build assets, bounded startup history/timing, capability reporting, failure injection and requested diagnostics.
- Built the minimal Expo native-controls/WKWebView probe and its iOS JavaScript bundle; no IPA, Apple SDK, native Rust/Metal, signing or store build was produced.
- Ran the approved temporary private-LAN HTTPS/certificate and Metro experiments. Full device CA trust had initially been off; it was enabled manually by the user before successful secure-context captures.
- Preserved original supplied files and clearly labelled conversation transcriptions. Rejected a supposed iPad JS file that was byte-identical to earlier WASM, then recorded the genuinely fresh JS report.
- Fixed stale sharing by clearing prior snapshots, matching diagnostics request IDs and expected mode, and requiring a fresh capture. Two focused freshness/replay tests and the final iOS-targeted JS export passed. Fresh iPad JS sharing was subsequently captured; this is not exhaustive control regression.
- Fixed build identity binding to generated HTML. Latest iPad JS physically captures the startup-diagnostic build; it does not verify the earlier iPhone issue is fixed.
- Local web unit and asset/route checks passed within their recorded evidence. Full original TypeScript/Playwright regression remains blocked by unresolved quarantine; desktop connection-reset attempts are retained as failures, not GPU passes.
- The HTTPS scene server expired during testing while Metro remained running. Restarting the approved HTTPS server restored the listener; do not infer an application crash from that connection error.

## Remaining platform studies

| Priority/workstream | Work still required | Acceptance evidence / boundary |
|---|---|---|
| Next independent study: Linux/server 01B | Reproduce headless scientific/process fixtures, portable cancellation/cleanup and job behavior on Linux; establish deployment assumptions and realistic resource/cost questions | Separate agreed prompt and explicit authorization for any AWS access/provisioning/cost. Local fixture timings do not establish production job or cloud economics |
| Client qualification before final stack | Comparable workload/build/resolution on representative physical Android/iPhone/iPad; 30s warmup plus 300s measurement, repeats where practical; full controls, orientation, background/lock/reload and repeated lifecycle/recovery tests | Complete retained exports; distinguish rAF cadence from displayed FPS and input callback proxy from touch-to-photon. Memory/thermal remain unknown without a valid source; original ten-cycle criterion is not passed |
| Browser clean reproduction | Resolve the flagged dependency provenance/quarantine through an authorized investigation, then clean-checkout build/regression and maintained tool/dependency/license review | No AV exclusions/restores or false-positive assumption. Keep isolated visual-runtime success separate from full original frontend verification |
| Startup/recovery investigation | Reproduce the iPhone Safari JS-to-WASM delay with the timing/history build; separate deliberate device loss, reload and internal recovery/reconnections | Correlated actions/run IDs and timestamps; no spontaneous-crash claim from deliberately destroyed devices |
| Installed PWA, if retained as delivery candidate | Add to Home Screen; verify standalone host, scope, offline behavior, cache/update controls and lifecycle on both devices/modes | Not tested by Safari tabs or Expo. Deferred, not failed or passed; may be explicitly dropped if that delivery route is not chosen |
| Mobile host selection | Compare actual host integration, controls/bridge ownership, disposal/security and release behavior; extend Android UI-host integration as needed | Current Expo evidence is a WebView development shell, not proof of a custom native Rust surface, Dawn or Metal integration |
| Native Apple/release route, conditional | Signed independent app/release profiling, native Metal/custom Rust view or EAS investigation only if needed after host review | Requires a separate prompt and account/signing/Mac/cloud/cost approval as applicable; not required to claim the completed web-host compatibility smoke |

Scientific orbital/intervention, coupled planetary evolution, authoritative event/job integration and six-timeline branching POCs remain separate, incomplete architecture work. Their acceptance criteria must be agreed before implementation; closing this client milestone does not close them.

## Evidence navigation

- [iOS report](01D_iOS_Feasibility_Report.md), [device/host matrix](01D_Test_Matrix.md), [iOS review gate](../decisions/01D_iOS_Review_Gate.md).
- [Four Safari exports/analysis](evidence/runs/01d-browser-20261212T094336Z/analysis.json).
- [iPhone Expo WASM](evidence/runs/01d-expo-20261212T101927Z/share-result-selected.json), [iPhone Expo JS](evidence/runs/01d-expo-iphone-js-20261212T102521Z/analysis.json).
- [iPad Expo WASM](evidence/runs/01d-expo-ipad-20261212T102409Z/analysis.json), [fresh iPad Expo JS and user clarifications](evidence/runs/01d-expo-ipad-js-20261212T103844Z/analysis.json).
- [Duplicate capture/freshness correction](evidence/runs/01d-expo-duplicate-20261212T102902Z/analysis.json).

## Next-session safety and state

Branch at documentation checkpoint: `feasibility/01d-ios`; HEAD `c4c94dc0c56cbb463521511949d874b09608fef7`. Many tracked modifications and untracked evidence/prototypes exist. Inspect live status/branch/HEAD; preserve all files, raw failures and user originals. No commit, push, merge, reset or clean was performed for this documentation task.

Check listeners/process ownership before assuming Metro/HTTPS is running; temporary HTTPS expires after at most60 minutes. Use existing graceful stop controls for owned servers. Remove only the Genesis temporary CA profile from both devices when testing is finished; this is still a manual user action, not confirmed complete. Do not renew exposure or trust merely because this handoff exists. Private certificates/keys, local server state and private logs remain ignored under `.local`; do not publish them.

Existing approvals do not authorize antivirus/firewall/Windows-feature/driver changes, cloud/native signing work or production implementation. Next session should read root AGENTS/README, this checkpoint, the architecture/product baselines, coverage review and iOS gate, then wait for the user's next scoped feasibility prompt. Documentation proposals do not authorize execution.
