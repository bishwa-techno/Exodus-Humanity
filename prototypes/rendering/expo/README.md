# 01D.3 Expo Go WebView probe

Disposable native-controls/WebView experiment. It uses the existing trusted HTTPS JS/WASM scene. No native Rust module, standalone signed app, production UI or App Store evidence is implied.

User-reported Go client58.0.8 / SDK58 on both devices. Reviewed exact pins: Expo58.1.3, React19.3.0, RN0.88.2, react-native-webview14.0.1, safe-area-context5.11.1. Pins came from verified official Expo package metadata and SDK58 native-module table. The graph has no TypeScript. Existing Node24.11.1 meets declared package engines. Device-level compatibility still must pass; do not auto-upgrade runtime/OS or use Expo web as native iOS proof.

Reinstall only this locked reviewed project if necessary:

```powershell
cd D:\Exodus\Exodus-Humanity\prototypes\rendering\expo
$env:NODE_OPTIONS='--use-system-ca'
$env:npm_config_cache="$PWD\..\..\..\.local\npm-cache-expo"
npm ci --ignore-scripts --legacy-peer-deps --no-audit --no-fund
```

Scripts remain disabled; peer-resolution bypass does not prove runtime compatibility, which must be checked in Go. No global Expo/EAS SDK install. Measured module payload is about305MB, plus cache/Metro output. Actual network bytes were not measured. Direct licenses declare MIT; see lock/review inventory for transitive metadata. No distribution clearance.

Start the specifically approved LAN development server/QR from repository root:

```powershell
cd D:\Exodus\Exodus-Humanity
.\scripts\feasibility\expo-visual.bat
```

Port8081/LAN only. No tunnel/EAS/cloud job. Keep its visible terminal open and stop it using Ctrl+C there. If needed, the user signs the CLI and Go into the same existing account (`npx --no-install expo login` in this project). Do not send credentials or create/purchase accounts through the agent. Use the QR/URL reported by that terminal, not an Expo web build. If the advertised IP is wrong, stop Metro first, set `$env:REACT_NATIVE_PACKAGER_HOSTNAME` to the actual PC Wi-Fi IPv4 in the launching terminal and restart; do not expose a tunnel.

Enter the approved renderer HTTPS origin (no path/query/credentials), then Load approved origin. Navigation is restricted to that origin's `/poc/` path. Native controls send bounded schema-v1 mode/quality/reset/diagnostics commands, and the page returns bounded reports on explicit request. Frame/render/camera work stays in the web host; no per-frame bridge. Native Share exports the last returned JSON. Test both modes, touch/pinch, orientation/safe areas, background/resume, reload and process recovery where practical. See [physical checklist](../../../docs/genesis/technical-research/01D_Device_Test_Checklist.md).

Local syntax/bundle validation only (not execution):

```powershell
$env:EXPO_OFFLINE='1'
$env:EXPO_NO_TELEMETRY='1'
.\node_modules\.bin\expo.cmd export --platform ios --no-bytecode --max-workers 2 --output-dir ..\..\..\.local\01d-expo-export
Remove-Item Env:EXPO_OFFLINE -ErrorAction SilentlyContinue
```

For rollback: stop the dedicated Metro terminal; remove this probe from Expo Go history if desired; delete only this project's ignored node_modules/.expo and dedicated ignored Expo cache/export folders using normal file management after verifying paths. Preserve checked-in source/locks/evidence. No signing or system settings to undo. iPhone/iPad actual Go/WKWebView execution is still NOT RUN until observations arrive.


Capture freshness: switching mode/settings, navigation/reload or a WebView failure clears the previous result. Wait for the desired scene, tap Get diagnostics, then wait for **Fresh JS report captured** or **Fresh WASM report captured** before Share result. Replies must match the latest request ID/mode; Share stays disabled until a valid fresh capture. This prevents accidentally resending an old WASM report as JS. Reload the Expo project if the updated status/disabled button behavior is not visible.
