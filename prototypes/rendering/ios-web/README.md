# 01D Safari/PWA probe

Current source is packaged by `scripts/feasibility/ios_web.py`. It reuses the real JS and Rust/WASM renderer, not a new scene. Preparation uses existing cached web/WASM tools and does not start a listener:

```powershell
cd D:\Exodus\Exodus-Humanity
.\scripts\feasibility\ios-web.bat --prepare
```

Generated immutable site/artifact identity: `.local/ios-visual/builds/<build-id>/`. PWA scope is `/pwa/`; ordinary Safari `/poc/` remains unregistered. PWA cache names include build ID, generated WASM/JS filenames remain paired, and update activation is explicit. Icons are simple repository-generated PNGs, not external assets. Offline support is cached visual shell/scene only. No scientific simulation is added.

After specific certificate/LAN approval (granted for this experiment), use the actual PC private IPv4, never the phone address:

```powershell
$pcLanIp = Read-Host 'PC private Wi-Fi IPv4'
# Dry-run; --create generates only approved three-day local files if needed.
python scripts/feasibility/ios_certificates.py --ip $pcLanIp
# Only if no current valid certificate exists and creation is authorized:
# python scripts/feasibility/ios_certificates.py --ip $pcLanIp --create
.\scripts\feasibility\ios-web.bat --serve --bind $pcLanIp --port 8443 --allow-lan --cert .local/ios-certificates/server.pem --key .local/ios-certificates/server.key --ca .local/ios-certificates/ca.pem --minutes 60
```

The actual private URL is printed locally. Copy it to Safari on each trusted device. The launcher permits only built files and expires within60 minutes; no firewall, Windows trust or antivirus changes. No root keys/certificates are served. Root/CA creation uses existing Git OpenSSL, no new download. Transfer only the public `Genesis-01D-Temporary-CA.cer` to devices and remove its profile afterward. Certificate generation refuses to overwrite an existing folder. Keep all keys local and ignored; after stopping the experiment/removing device trust, delete only the dedicated `.local/ios-certificates` folder using your normal file manager if no longer needed.

Stop the recorded experiment from another terminal:

```powershell
.\scripts\feasibility\ios-web-stop.bat
```

This uses a local token-file request, not TLS or PID termination, so Norton's local TLS interception cannot prevent graceful stop. Ctrl+C also uses bounded polling. It does not stop other browser/Metro processes. Do not manually remove session metadata while a server is still live.

Windows TLS inspection currently presents a Norton untrusted replacement rather than our leaf; local verification failed with TLS checks intact. Profiles are user-reported installed, but full SSL trust was OFF and is being enabled after Not Secure on both devices. Trusted Safari reopening/rendering remains pending. Do not bypass warnings or change protection. If reachability is blocked, obtain a separate bounded firewall/network decision; none has been applied.

See [device test sheet](../../../docs/genesis/technical-research/01D_Device_Test_Checklist.md), [report](../../../docs/genesis/technical-research/01D_iOS_Feasibility_Report.md) and [handoff](../../../docs/genesis/development-plan/handoffs/01D_Codex_Handoff.md).
