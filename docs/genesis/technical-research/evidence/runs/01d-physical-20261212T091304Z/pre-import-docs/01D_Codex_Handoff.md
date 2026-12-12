# Prompt 01D engineering handoff

12 December 2026. **WORK IN PROGRESS, not accepted.** Start with [today's full checkpoint](01D_Session_Checkpoint_2026-12-12.md), [report](../../technical-research/01D_iOS_Feasibility_Report.md), [matrix](../../technical-research/01D_Test_Matrix.md) and [manual sheet](../../technical-research/01D_Device_Test_Checklist.md).

Branch `feasibility/01d-ios`, HEAD `c4c94dc` at start. Uncommitted work includes revised prompt/index, web diagnostics/bridge/style and build identity, scoped PWA, asset-only HTTPS and certificate helpers, Expo source/locks and visual launcher, independent desktop harness, evidence and docs. No production/Rust-science/Android/AWS changes, commit or push.

Tools/builds, JS unit checks, asset/security checks, pinned Expo installation/iOS JS export and Metro readiness are usable bounded evidence. Windows TLS sees Norton untrusted replacement; desktop Chrome regression is not qualified. Both devices load the entry page but reported Not Secure; user found full trust OFF and is enabling it. Wait for trusted reopening and actual device JSON/scene results. Do not mark Safari/PWA/Expo passed, infer iOS memory/temperature, change protection/trust/firewall, or proceed to native/paid jobs automatically.

Approved network services: built-assets HTTPS8443 (current run30-minute bound), visible Metro LAN8081. HTTPS local stop is `scripts/feasibility/ios-web-stop.bat`; Metro Ctrl+C in its own terminal. User's device trust/Expo account actions remain user-controlled. Keep private IPs/tokens/keys/account details out of Git. See checkpoint for exact commands, profile removal and all blockers.

Source evidence run `01d-20261212T082539Z`; immutable final prepared build `6108ac43cffcc0bc87b9`. Prior attempts and old01A evidence preserved. Next stages remain independently accepted or explicitly deferred only after actual physical evidence review.
