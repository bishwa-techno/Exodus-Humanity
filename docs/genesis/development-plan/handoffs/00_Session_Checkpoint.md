# Session checkpoint — resume after Prompt 00

Superseded as a current-state snapshot on 5 December 2026 by [01A_Codex_Handoff.md](01A_Codex_Handoff.md). Keep this document as the historical Prompt 00 checkpoint. Android builds and emulator tests have since proceeded with explicit approval; physical-device and full browser gates remain open. Read the new handoff first.

Saved 2 December 2026 (Asia/Calcutta). Repository: `D:\Exodus\Exodus-Humanity`.

## Start here next session

Read root `AGENTS.md`, this checkpoint, [Prompt 00 handoff](00_Codex_Handoff.md), [feasibility report](../../technical-research/00_Platform_Feasibility_Report.md), [test matrix](../../technical-research/00_Test_Matrix.md), [recommendations](../../decisions/00_Technology_Recommendations.md), and the unchanged architecture baseline in `docs/genesis/architecture/Genesis_Architecture_Baseline.md`.

Ready-to-paste continuation text: [Next_Session_Resume.md](../prompts/Next_Session_Resume.md). That prompt resumes review and planning; it does not approve a new implementation phase or a final stack.

## State at session end

- Branch: `feasibility/00-platform`.
- HEAD: `e2b7b4a6b0ec109f5bf3d594a5dc68c4237a5ac4`.
- Feasibility work and documentation are saved locally, uncommitted and unpushed. Preserve both tracked edits and untracked files; do not reset/clean the tree.
- Tracked edits from Prompt 00: `.gitignore`, root `README.md`, `prototypes/rendering/README.md`. New documentation, evidence, scripts and isolated probes remain untracked, alongside initially untracked user inputs. Inspect current Git status rather than assuming every untracked file was created by the agent.
- All 20 final automated command checks passed in the completed session. Evidence records individual suites; `--suite all` was supplied as a convenience command, not claimed as an additionally executed run.
- Verified: JS WebGPU, actual Rust/WASM wgpu rendering, standalone Windows Vulkan rendering, seeded Rust/SciPy one-orbit validation, and loopback ASP.NET/Rust process rejection/timeout/disconnect cleanup.
- Original Exodus/Genesis references were preserved. No production code, final stack, cloud setup, Android project or mobile surface adapter was introduced.
- CLI viewing instructions were supplied to the user. No subsequent user-run measurements, device results or stack approval were reported; do not infer them from the user's acknowledgement.

The experimental host is Windows 11 x64 with an RTX 3050 laptop GPU. Existing Rust 1.91.1, Node 24.11.1, Python 3.11.9 and .NET SDK 10.0.401 were reused; rustfmt/clippy were added with user approval. Tool/dependency pins, TLS trust configuration, installation/rollback notes and platform gaps are in [environment setup](../../technical-research/00_Environment_Setup.md). Generated binaries, WASM bindings, node_modules and venv are ignored local files: a fresh checkout needs the documented setup.

## View the existing POCs

PowerShell, browser scene:

```powershell
cd D:\Exodus\Exodus-Humanity\prototypes\rendering\web
$env:NODE_OPTIONS = '--use-system-ca'
npm.cmd run dev
```

Open `http://localhost:5173/?mode=js` or `http://localhost:5173/?mode=wasm`. Drag to rotate, scroll to zoom; presets, JSON export and loss simulation are available. Keep the terminal running; Ctrl+C stops it. These commands assume the completed session's dependencies and generated WASM are still present. If not, follow the setup/handoff instead of installing tools implicitly.

PowerShell, interactive native window:

```powershell
cd D:\Exodus\Exodus-Humanity\prototypes\rendering\core
$env:CARGO_TARGET_DIR = 'D:\Exodus\Exodus-Humanity\.local\target-rendering'
cargo +stable run --release --locked --bin desktop
```

Close the window to stop. Append `-- --smoke` for the bounded 60-frame check.

PowerShell, scientific CLI fixture:

```powershell
cd D:\Exodus\Exodus-Humanity\prototypes\platform-feasibility\science
$env:CARGO_TARGET_DIR = 'D:\Exodus\Exodus-Humanity\.local\target-science'
'{"steps":4096,"seed":42}' | cargo +stable run --release --locked
```

When verification is warranted after changes:

```powershell
cd D:\Exodus\Exodus-Humanity
python scripts/feasibility/run.py --suite all
python scripts/feasibility/review.py
```

`all` runs science, native/WASM, web, then host. Individual suites can be selected to avoid repeating unrelated checks. Evidence lives under `docs/genesis/technical-research/evidence/`. Do not regenerate dated results merely to overwrite them; retain relevant failure/history evidence and record environment changes.

## Next work and prerequisites

1. Review any user observations from viewing the POCs. Confirm whether the next bounded workstream should prioritize Android/native mobile feasibility or Linux scientific/host reproducibility for the future server. Both remain proposals.
2. Android: SDK/NDK/platform tools and an accessible debugging device are missing. Approve the specific download/license/install scope before setup; then prove a standalone ARM64 Vulkan surface with touch, rotation and pause/resume before attempting RN integration. Existing approval was for the experimental Rust components and bounded local feasibility work, not Android SDK license acceptance.
3. Linux/cloud: the user intends future server work, but no provider, account, server, budget or deployment was selected. Existing WSL has Python but lacks Rust/.NET. Use a supplied authorized environment or obtain the required install/access authorization; add a portable cancellation cleanup assertion and gather new platform evidence. Do not provision cloud infrastructure on the strength of this note.
4. iOS: requires an authorized Mac/Xcode environment, a real shell, signing/device access and lifecycle validation. No local build/run path exists yet.
5. Physical performance: no sustained 5-minute/three-repeat device run, memory profile, thermal trend or true input-latency measurement exists. Use the manual checklist and blank `device-runs.csv`; leave unmeasured values blank/null.
6. Distribution/production: review runtime patch levels and selected transitive/bundled-library notices before deployment or distribution. Headless smoke success is not a mobile performance or scientific-model approval.

The user/architecture thread must approve the next scoped development prompt and technology decisions. No commit, push, merge, SDK license acceptance, paid service or deployment has been newly requested. This session ends with documentation saved; no next-phase implementation starts now.
