# 01D physical-device test sheet

12 December 2026. Run independently on iPhone14Pro/iOS27.1.1 and iPad9/iPadOS26.6 (user-reported), then separately for Safari, home-screen PWA and Expo Go WKWebView. Both Go clients are reported as58.0.8 / SDK58. Do not supply serials, UDIDs, credentials or unredacted account screenshots.

## Prerequisites and trust

The user approved a temporary three-day test CA and built-assets HTTPS service, and installed the profiles. Full SSL trust was later found OFF and is being enabled on both devices; verify a trusted reopening before any rendering acceptance. The laptop's private URL was supplied in chat; use `https://<PC-LAN-IP>:8443/`, not device localhost. Keep all devices on the same private Wi-Fi. No firewall/root/antivirus changes are automatic. If unreachable, record the exact error; do not create a tunnel, enable public exposure or disable protection. If a certificate warning appears, stop; never click through to count a secure-context pass.

Public file only: `.local/ios-certificates/Genesis-01D-Temporary-CA.cer`. The `.key` files never leave the PC. Manual profile SSL trust is separate from installation: [Apple instructions](https://support.apple.com/en-us/102390). Windows tests currently see Norton's untrusted replacement certificate; device results must be reported independently. At the end, remove only the Genesis test profile in Settings / General / VPN & Device Management and verify its full trust is gone. Do not change unrelated profiles.

## 01D.1 Safari: first physical gate

1. Open the HTTPS entry URL in Safari. Record whether it opens without a warning. Choose **Safari JS WebGPU**.
2. Open **Device diagnostics / log**. Record secure_context, webgpu_available, visible scene/status, backing dimensions/DPR, build ID and any adapter/error data. HTTP load alone is not render success. Watch that submitted frames increase; those are not displayed-frame measurements.
3. Drag and pinch; switch low/medium/high and100/75/50% pixel scale. Resize/rotate; leave and return; try loss followed by Reload/recover. Record issues. Do not use an interrupted interaction run as a sustained benchmark.
4. Export JSON, including failures. Safari normally downloads to Files / Downloads. Alternatively use Copy JSON and paste into a local text file. Name/sort evidence by device, host, mode, build and repetition. The export contains fresh run/build IDs; ensure it belongs to this mode/run.
5. Repeat steps1-4 for **Safari Rust/WASM**. It must show wasm_called=true and actual submissions. Do not count JS fallback; none is intended.
6. Separately test injected failures using `...?mode=js&testFailure=unavailable-gpu`, `adapter`, and `fetch`; repeat with `mode=wasm`. Confirm a visible injected error and zero submissions. These are deliberately injected paths, not proof that actual hardware lacks support. Reload a normal URL afterward.
7. Save screenshots of the scene/status and failures after removing personal notification/account/address details. Return the exported JSONs and sanitized screenshots in this conversation or the agreed repository evidence inbox; do not publish private network logs.

## Sustained protocol: each host/device/mode independently

1. Use a production web bundle and the same seed42/eight-body scene, mesh preset and backing resolution. Record actual dimensions and differences. Expo remains a development native shell; do not compare it to release performance without that caveat.
2. Set quality/scale first, then **Reset measurement**. Let it warm for30 seconds, remain visible and untouched for another300 seconds, then export immediately. Three repetitions where practical; record skipped repetitions and reasons. No lifecycle/error experiments in this run.
3. Compare callback median FPS, p95 interval, drops>50ms, submitted/skipped/reconfigured counts, first/last60s trends and input proxy. Input proxy is not touch-to-photon. A resize/background/loss invalidates uninterrupted measurement; reset and repeat.
4. Record battery/charging, room/ambient observations and any subjective warmth in a separate note. Do not enter subjective warmth as measured temperature. Actual process memory and thermal profiling may remain unavailable without an authorized Mac/Instruments path; leave memory/temperature null and explain why. JS heap is not app footprint or Android PSS.
5. Discussion gates: median>=30FPS, p95<=50ms, input proxy<200ms, memory<500MB only under a defined comparable actual metric, no unrecovered normal lifecycle failure. 60FPS is an aspiration, not a shipping requirement. The illustrative workload does not establish final graphics quality or science performance.

## 01D.2 Home-screen PWA

After Safari results, open **PWA JS** or `/pwa/?mode=js`. Use Safari Share / Add to Home Screen and keep Open as Web App enabled if shown. Confirm the exported standalone flag after launching the new icon; a normal Safari tab is a different host. Select/test both modes inside this host.

Wait for **PWA cache ready**, then reset. Run the same interaction, export and sustained protocol. Separately perform ten cycles per supported device/mode: background/return, rotate portrait/landscape, lock/unlock and resume; note failures/recovery and actual number completed. Do not infer Safari lifecycle results.

After a successful online load/cache installation, disconnect the device from Wi-Fi/mobile data temporarily and reload: test cached JS and WASM visual scenes, then reconnect and reload. No science should advance offline. Mark offline results NOT RUN if unsupported or cache failed. To test an update, prepare/restart a new build on the same approved origin, reopen online, select **Apply available update**, reload and verify the new build ID/cache. A changed port/origin is not an update test. **Unregister / clear PWA cache** removes only this probe's registrations/cache; close all probe windows, reopen online and verify installation again. This does not remove device CA trust.

## 01D.3 Expo Go WKWebView

Use the approved visible Metro terminal/QR on port8081 and Expo Go SDK58. The CLI and Go may need the same existing account; user performs login without sending credentials. From `prototypes/rendering/expo`, `npx --no-install expo login` is a user-run existing-account step, not account creation or paid membership. No tunnel.

Open the project via the terminal QR or supported Expo Go URL workflow. Enter the trusted renderer origin only, `https://<PC-LAN-IP>:8443`, into the native app and select **Load approved origin**. Then test native JS/WASM mode buttons, mesh presets, Reset, Get diagnostics, Reload and Share result. Native controls use a bounded versioned bridge; animation stays inside WebView. Actual secure-context/GPU/adapter/scene/submissions must be observed again inside WKWebView.

Repeat functional, ten-cycle and sustained protocols independently. Test WebView process-termination recovery only if practical; otherwise NOT RUN. Record both Go client/SDK and user-agent/OS; Expo Go success does not prove independent signing, release performance, native Rust Metal or App Store acceptance. Close Metro with Ctrl+C in its visible terminal when done. If login, SDK or membership blocks this path, stop and record it; no purchase/build job is authorized.

## Results table: complete per run

| Device/model/OS | Host/mode | Build/run ID | Actual resolution/preset/scale | Functional/10cycles | Repeat/median/p95/drops | Early/late/input proxy | Memory/source/thermal context | JSON/screenshot/failure |
|---|---|---|---|---|---|---|---|---|
| iPhone14Pro / reported27.1.1 | pending | pending | pending | NOT RUN | NOT RUN | null | null / unavailable | pending |
| iPad9 / reported26.6 | pending | pending | pending | NOT RUN | NOT RUN | null | null / unavailable | pending |

Use [the matrix](01D_Test_Matrix.md) to keep all12 device/host/mode rows independent. Do not copy one host's PASS into another row.
