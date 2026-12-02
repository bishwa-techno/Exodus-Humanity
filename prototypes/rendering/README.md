# Disposable rendering feasibility probes

Shared illustrative scene: eight bodies, seven 256-segment orbit lines, seed 42, directional light, procedural surface and rim shading. It has no scientific authority. Shared `scene.wgsl` is used unchanged by JS and Rust. Both generate the same latitude/longitude topology; f32 Rust vertices need not be bitwise equal to JS-generated f64-to-f32 vertices.

Medium preset: 128 × 128 × 2 = 32,768 indexed triangles per body (including pole degenerates), 262,144 submitted across eight instances; 16,641 vertices/body stored once. Low: 4,096/body; high: 49,152/body. No texture assets; a viewport-sized depth24plus attachment and presentation surface. DPR is capped at 2; export records backing dimensions and device DPR. Physical units are not display units.

From repository root use `python scripts/feasibility/run.py --suite native` then `--suite web`. A fresh approved tools setup may first need:

```powershell
cd prototypes/rendering/core
$env:RUSTUP_TOOLCHAIN='stable' # must be the checked 1.91.1 installation
$env:CARGO_TARGET_DIR="$PWD/../../../.local/target-wasm"
wasm-pack build --target web --release --no-opt --out-dir ../web/src/wasm -- --locked
```

That setup command may install matching wasm-bindgen 0.2.127 in wasm-pack's user cache; rerunnable check scripts use `--mode no-install`. No WASM optimizer download. Browser app: `cd prototypes/rendering/web; npm ci --ignore-scripts; npm run dev`; localhost `/` is JS WebGPU, `/?mode=wasm` uses Rust/wgpu to create the real canvas surface and submit rendering. Missing package/GPU/context is a visible failure, with no WebGL/CPU fallback.

Native smoke is `cargo +stable run --release --locked --bin desktop -- --smoke` from core, with `CARGO_TARGET_DIR` pointing to `.local/target-rendering`. It creates a surface and submits 60 frames, then exits. Without `--smoke`, drag and wheel control the camera. This is standalone native proof, not React Native integration. Automated browser tests exercise actual frame callbacks, pointer drag, resize, device-loss simulation and unsupported GPU handling. These are short headless functional tests, not mobile benchmarks. Loss recovery is explicit reload; automatic reconstruction is not implemented.

For physical runs: production build, 30 s warmup, 300 s measurement, three repetitions per mode/preset/device at identical backing resolution. Use JSON export after each run. The overlay exposes mode, quality and status; exported cadence is rAF timing, not GPU duration or touch-to-photon latency. Memory/power/thermal/device metadata must be measured separately and filled honestly; unset fields are null. Switching away interrupts benchmark validity. See the manual matrix in `docs/genesis/technical-research/00_Test_Matrix.md`.
