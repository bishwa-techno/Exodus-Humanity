# R0-R scientific foundation hardening and acceptance

31 December 2026, Asia/Calcutta. **Conditional; manual acceptance and Ari/user review pending.** This document covers the user-authorized R0-R prompt, not R1/R2 or production implementation. Genesis Mode A remains distinct from Exodus.

## Repository and qualification identity

Branch `feasibility/science-r0-r`; base HEAD `74254de6794b9065f1083c4d0cd2044a49431437`. Changes remain uncommitted. No commit, merge, push, reset or clean was performed. A tested dirty source is not post-commit qualification. Preserve all current files and historical evidence.

Current environment pointer: `.local/science/bridge.json`. Native checkout `/home/genesis/projects/Exodus-Humanity-science-74254de6794b`, workspace `exodus-644fdcdfbdf1`. Use the pointer rather than an older handoff's native checkout.

Tested dirty source: `65b0f922a97fce70f95d7264ecf59cd6cf1beeda60111fb2f731275a8a997ba3`, 189 managed files. All final commands and browser proof identify that same source. Documentation is outside the managed executable-source whitelist. Future commit/line-ending/source changes require fresh qualification, not hash normalization.

## Findings, causes and corrections

| Finding | Actual cause / before evidence | Implemented correction and residual limit |
|---|---|---|
| R0-F01 structural parity / authority | Independent Python/.NET readers checked selected summaries, accepting integer fixture/entity provenance, missing layer references and overfull material inventory. Rust rejected all four. `r0r-before-20261231T151633Z/reader-findings.json` preserves full inputs and three actual subprocess results. | Common generated local structural schema with independent strict interpreters, complete projections and separate authority statuses. Provenance type errors reject structurally everywhere; missing references/inventory imbalance remain Rust scientific rejection, while transport readers correctly report NOT_EVALUATED. No second scientific validator or state publication. |
| R0-F02 mathematical bypass | Equal invalid timestamps bypassed displacement validation; public mathematical fields allowed invalid dimensions to cancel; a tiny transfer from zero could pass a conservation tolerance. `math-findings.json`, `math-before.log` and `math-reproducer.rs` in the same evidence directory reproduce all three. | Private verified time/dimension/position/displacement/derived state, fallible DTO conversion, validated operands/results and sealed semantic types. Transfers must be on hand and exactly observable on both sides or reject. Deterministic boundary/property and existing compile-fail tests retained. f64 representation limits remain explicit. |
| R0-F03 effect/source accounting | Historical selector equated physical origin/containment without effect/coverage metadata; subject/null-mass IDs were absent from its candidate-ID collision check and duplicate required/excluded lists silently collapsed. | V2 extension separates entity, contribution, representation/model, effect, coverage/role and immutable scope. Same-effect duplicates and declared subtree overlap are rejected/excluded; different effects can coexist as descriptors. V1 collision/list guards also tightened without editing original S01–S08 expectations. Unknown subject metadata is preserved; known undeclared self acceleration rejects. No actual force calculation or universal coverage inference. |

Additional legacy before-fix evidence: `r0r-before-20261231T151633Z/legacy-selector-findings.json`. Subject ID collision, null-mass entity collision and duplicate excluded/required lists each returned exit 0 / harness PASS before correction. The self-field mutation already failed its expected-source comparison; it is not counted as a previously accepted case. New direct Rust tests verify the explicit typed guard.

## Changed implementation and compatibility

- `prototypes/science-platform/foundation/src/{wire,time,math,contracts,effects,main,lib}.rs`: strict wire parsing, verified math, Rust authority/report statuses and descriptor accounting. Domain time is `ScientificTime`; deserializable `TimeWire` requires `.verified()`. Positions/displacements use fallible constructors and read-only accessors. The unpublished prototype API intentionally changes; no production ABI is promised.
- `schema_generate.py`, `schemas/foundation-v{1,2}.schema.json`, `wire.py`, `codec.py`, `dotnet/{Program.cs,FoundationCodec.csproj}`: three independently executed readers of the same versioned structural contract. V1 fixes enforce intended type/null/required/ID/numeric rules; unsupported clock tags can decode as DTOs but Rust rejects them scientifically. Strict UTF-8/Unicode, duplicate keys, finite f64, lexical JSON integers, canonical signed-i64 strings, 1 MiB/depth64/array256/world64 limits. Python/.NET materialize a bounded tree; this is not a streaming allocation guarantee.
- `effects_generate.py`, `fixtures/extensions/s09-effect-context-v2.json`: 41 synthetic descriptor cases, explicitly versioned v2. Original eight v1 files/catalog and legacy science/reference criteria remain unchanged. V1 is an unspecified acceleration fixture policy, not silently gravity. V2 external gravity excludes self; other subject-generated effects require explicit supported role/policy. Unknown values never become zero.
- `corpus_generate.py`, `corpus/`: 80 generated valid/invalid transport and semantic inputs, including the four review findings, full integer/Unicode/null/numeric/size/depth/union boundaries and v1/v2 accounting mutations. Some files intentionally contain invalid JSON or invalid UTF-8. `tests/hardening_{math,wire,context}.rs` adds direct regressions; original tests remain.
- `Cargo.toml`: enables cached `serde_json` 1.0.145 `float_roundtrip`, which has no additional dependencies. Existing serde 1.0.228 and lockfile preserved; no tool/package upgrade. Complete transport comparison uses exact integers/strings/null/field presence and finite f64 within four ULP. This is a serialization policy, not a scientific tolerance change.
- `scripts/feasibility/science/{hardening,r0,r0_docker,r0_server,suites,docker_tests,stage_container_context,test_r0_snapshot}.py`, stage manifest and Dockerfile: required nonempty hardening suite in both `all` profiles; source/artifact/fixture/schema/corpus hashing; immutable recorded report and corpus diagnostics; direct Rust/.NET Docker execution. Windows Docker subprocess output explicitly uses UTF-8. Existing lifecycle writer and scoped evidence publisher remain unchanged.
- `visual-foundation/{adapter,app,test-adapter}.mjs`: actual recorded v2 resolutions and reader diagnostics, separate wire/science/harness status, effect/units/role/representation/source IDs and reasons. Gravity-only fixture vectors are displayed in m/s2; magnetic/irradiance rows remain descriptors. No addition of incompatible vectors. Fourteen adapter assertions consume the current canonical Rust report.

IEEE gradual underflow/rounding/cancellation is allowed when domain positivity does not prohibit the result; nonfinite arithmetic rejects. ±16 dimensional operands/results, nonnegative absolute kelvin, negative coordinates and exact one-billion-Julian-years plus 1 ns remain covered. Property seed `0x524f525f54494d45`, 512 time samples with seconds/nanos bounded to about ±10^9 seconds and normalized nanos, five reversible increments per sample; signed-i64 endpoints reject overflow. These tests establish representation behavior, not model accuracy.

## Environment and loading commands

Reuse the approved dedicated Ubuntu 24.04 WSL2 distro `ExodusFeasibility` and existing Docker Desktop local `desktop-linux` context. Rust 1.91.1, .NET SDK 10.0.401, WSL Python 3.12.3, Windows Python 3.11.9, Windows Node 24.11.1 and installed Chrome 159.0.8154.113. WSL exposes six logical CPUs and about 5.79 GiB RAM at this checkpoint; these are local observations, not server sizing. Restricted application containers remain non-root/read-only, two CPUs/512 MiB, no host mounts/socket, dropped capabilities and loopback publication.

From `D:\Exodus\Exodus-Humanity`:

```powershell
git status --short --branch
git rev-parse HEAD
.\scripts\feasibility\science\science-doctor.bat --sync
.\scripts\feasibility\science\science-test.bat --suite contract
.\scripts\feasibility\science\science-test.bat --suite foundation-reference
.\scripts\feasibility\science\science-test.bat --suite visual-fixture
.\scripts\feasibility\science\science-test.bat --suite hardening
.\scripts\feasibility\science\science-docker.bat test --suite contract
.\scripts\feasibility\science\science-docker.bat test --suite hardening
.\scripts\feasibility\science\science-wsl.bat test --suite all
.\scripts\feasibility\science\science-docker.bat test --suite all
```

No new SDK/download/security/trust/firewall/Windows-feature/global WSL/cloud/Kubernetes change was made. Existing blocked Kubernetes TLS and later-stage live science/graphics capabilities remain explicitly unavailable, not counted as successful tests.

## Evidence and final regression

Mandatory preflight on pushed R0 HEAD passed before implementation: `evidence/runs/r0r-preflight-20261231T150914Z/commands.json`, doctor exit0 (6.735s), WSL all exit0 (88.562s), Docker all exit0 (139.813s). This is baseline evidence, not R0-R qualification.

Implementation failures are preserved, including `prep-20261231T154816Z-270f53`, `155322Z-3bbe73`, `155417Z-3b798c`, `155719Z-03d221`, native-only failed `prep-20261231T160136Z-05e6ee`, and source-change-blocked `prep-20261231T160854Z-4c7c7a`. A Python 3.12 built-in sum versus the original left fold caused a one-ULP diagnostic mismatch; explicit left-fold accumulation restores parity. A local `copy` name shadowed the imported module and was corrected. A nested variant ID schema omission was caught by the corpus and corrected recursively.

`r0r-final-20261231T161129Z` stopped at failed direct Docker hardening: valid Unicode hit the Windows default output decoder. Corrected UTF-8 capture is verified by the rerun. `r0r-final-20261231T161553Z` stopped when an overly broad legacy self-field guard also rejected the original unknown descriptor; that guard was narrowed, without changing canonical fixtures or expected errors. These failed/source-blocked runs never qualify the final source. Missing exported suite evidence remains failure; original native logs are retained.

Final automated qualification **PASS**, recorded in `docs/genesis/technical-research/evidence/runs/r0r-final-20261231T161710Z/`. `commands.json` records exact launcher arrays, exits and elapsed seconds; `summary.json` binds the common dirty source. `qualification-receipt.json` preserves all 189 managed file hashes, runtime image/base and artifact hashes, and direct/delegated counts. Current-run native exports include `export.json` with source/input/original/sanitized hashes. No prior successful export was substituted.

| Final command (arguments shown above) | Exit | Runner checks / evidence run | Seconds |
|---|---|---|---|
| doctor --sync | 0 | actual environment/source validation | 4.141 |
| native contract | 0 | 33 PASS; `prep-20261231T161717Z-566638` | 37.562 |
| native foundation-reference | 0 | 128 PASS; `prep-20261231T161755Z-521464` | 4.860 |
| native visual-fixture | 0 | 25 PASS; `prep-20261231T161800Z-0625e0` | 6.531 |
| native hardening | 0 | 377 PASS; `prep-20261231T161807Z-8e98ee` | 15.859 |
| Docker contract | 0 | 32 direct PASS; `prep-r-container-20261231T161820Z-7a39a9` | 22.031 |
| Docker hardening | 0 | 284 direct PASS; `prep-r-container-20261231T161842Z-5845b3` | 62.766 |
| WSL all | 0 | 654 PASS; `prep-20261231T161947Z-ad40b2` | 73.890 |
| Docker all | 0 | 588 PASS: 497 direct / 91 delegated; `prep-r-container-20261231T162100Z-701ea9` | 200.859 |

These are actual runner checks, including command/qualification wrappers, not a count of unique scientific assertions across repeated commands. WSL all: unit63, legacy reference3, integration23, legacy regression2, contract33, foundation-reference128, visual-fixture25, hardening377. The foundation Cargo log independently records **31 passing test/doc-test cases** (10 library, 8 original contract, 3 context hardening, 6 math hardening, 2 wire hardening, 2 semantic compile-fail; binary target has zero tests). Fmt and clippy passed. The 512-sample time property performs five reversible increments per sample; it is not inflated into 2,560 additional reported test cases.

Native hardening is 376 corpus checks plus one successful command wrapper: 80 inputs, 320 actual reader/authority subprocesses and 56 full-projection comparisons. Docker hardening is 268 corpus checks (240 actual Rust/.NET subprocesses and 28 full projections) plus 16 source/artifact/byte/lifecycle checks. Its full all profile directly executes legacy reference22, integration21, Docker recovery8, contract32, foundation-reference130 and hardening284; the explicit delegates are WSL unit64, WSL legacy regression2 and WSL/Windows Node visual25. No Python, Node, UI or GPU execution inside Docker is claimed. Separate canonical science/reference/negative fixture checks remain in their existing suites; counts are not deduplicated between focused and all runs.

Corpus payload total 2,357,762 bytes; largest input 1,048,577 bytes intentionally exceeds the 1 MiB limit. In WSL all, the 80-input corpus took about 11.010 seconds including subprocess overhead. Docker hardening took about 59.531 seconds in its final all run. These are bounded local experimental observations, not production throughput/latency targets.

Runtime image `sha256:876f4afdbbae5f466329d47551ac21774b00b036e681bd93076a2945e0b4feed`, cached base `mcr.microsoft.com/dotnet/aspnet:10.0.12-noble@sha256:0fa044f682cb7d93a5a90401a00c626c66f7b00b86922be9441f869eae039f80`. Foundation binary SHA256 `1a78ec7d4fabc32bd87cf69e21a1fff23cba1d65a6e84785531767a0be1ea712`; .NET codec `0e2e1e5b6f9cf31e635fe88d1feda8c33920ac15205471a6fbe4725f04c62cfd`. Catalog `52cac818ab502373e1764ba51c41e6779a9509b071c2099a7945667c5f9791a7`; both schemas and all corpus/extension bytes were checked directly inside containers. The complete receipt is the authority for remaining artifact hashes.

Six real installed-Chrome headless panel captures **PASS**: `r0r-browser-20261231T162506Z`, Chrome159.0.8154.113, viewport1280×1000, exit0 per panel. Images/DOM and identity receipt are preserved. Report SHA256 `b0a4ae7e8841c305b95ecd5a2d7bce90ccef286504614718755e6723e6f76b88`; corpus diagnostics `88e8e0d5dcc352c6dec079b396371dda6da8e4803f1f8f4e009aa950e0364897`. Static screenshot inspection confirms the selected panels render, per-effect vector labeling and red comparison/rejection statuses are visible. Existing close moon/planet labels overlap and long validation status tokens wrap; assess readability during manual review. This is not interaction, responsive-resize, console/network or manual acceptance evidence.

Final read-only resource check at 16:26:31 UTC: zero workspace-owned Docker containers remain; unrelated `arcadedb-sandbox` remains exited. The original user viewer on41299 still responds under historical source `d86da097...`; port5091 remains nonresponding with its stale metadata preserved. **`r0r-visual` is intentionally running on http://127.0.0.1:45121/ for user review**, source `65b0f922...`. `visual-review.json` records successful start/status/browser commands and `resource-check.json` records ownership/cleanup observations. No claim that all WSL instances stopped. Stop only the review instance using the command below.

## Acceptance matrix

| Gate | Status | Evidence / remaining action |
|---|---|---|
| H01 reported invalid inputs | PASS | Before-fix actual reader reproduction; final shared corpus validates rejection/authority/no publication after fix. |
| H02 independent transport parity | PASS | 80 cases; actual native Rust/Python/.NET, direct Docker Rust/.NET, complete projections and raw byte parity. |
| H03 mathematical invariants | PASS | Direct Rust regressions/property/boundary tests plus original semantic compile-fail, fmt/clippy/tests. |
| H04 effect/context accounting | PASS | 41 v2 cases, v1 collision/list guards, actual report-backed adapter checks and preserved canonical fixtures. |
| H05 prior regressions | PASS | Full PREP/legacy/reference/evidence-recovery suites passed; no weakened scientific threshold. |
| H06 manual and automated visual | NOT RUN (manual); automated PASS | Fourteen current-report adapter assertions, managed HTTP/lifecycle tests and six real Chrome smokes pass. V01–V07 require real target-browser user observations; requested from user. |
| H07 final identity/exports | PASS (dirty-source scope) | All nine final commands and current-run exports pass on one source. Post-commit doctor/full WSL/Docker explicitly NOT RUN without commit authorization. |
| H08 decisions/promotion plan | PASS (prepared for review) | Scoped R0R-DEC01–03, architecture/stage addenda and separate dependency/migration proposal; user acceptance pending. |

## Manual V01–V07 review and lifecycle

```powershell
.\scripts\feasibility\science\science-visual.bat --source fixture --instance r0r-visual
.\scripts\feasibility\science\science-status.bat --instance r0r-visual
.\scripts\feasibility\science\science-stop.bat --instance r0r-visual
```

Current review URL is http://127.0.0.1:45121/; a future restart may choose a different port, so use its printed URL. Record browser version, viewport and source/report identity with observations for each item. User observations were requested; no response is assumed:

| ID | Action and acceptance observation | Actual result |
|---|---|---|
| V01 | Select every object; correct raw IDs/SI/frame/time/mass/velocity and marker-size versus true-distance legend. | NOT RUN |
| V02 | Switch root/camera-relative frames; inspect exact 1 ns/1 ms and raw data unchanged. | NOT RUN |
| V03 | Circle/ellipse play/pause/step/scrub to end; recorded labels, selected timestamp and no extrapolation. | NOT RUN |
| V04 | Legacy explicit/automatic/hybrid plus v2 same-effect duplicate, distinct effects, unknown/zero and invalid cases; actual metadata/reasons. | NOT RUN |
| V05 | Planet/atmosphere/ocean/zone/land/material hierarchy; no simulated climate/biology claim. | NOT RUN |
| V06 | Deliberate comparator mismatch red; integer provenance structural rejection versus missing layer/material scientific rejection; harness PASS never scientific acceptance. | NOT RUN |
| V07 | Resize, review console/network, start/status/repeat/stop only this instance; readable UI, no unexpected dependencies/errors and correct hashes. | NOT RUN |

An older user `r0-visual` instance on port41299/PID438 was present at R0-R start, correctly OUTDATED_SOURCE, and must be preserved. Historical `user` port5091 stale metadata is also preserved. Do not stop unrelated Windows/WSL/Docker processes. Exact final owned-resource status belongs with the final receipts above.

## Decisions and next gate

Read [scoped hardening decisions](../../decisions/R0_R_Hardening_Decisions.md), [architecture addendum](../../architecture/Genesis_Scientific_Services_Architecture_v0.3/07_R0_R_Hardening_and_Promotion_Addendum.md), [execution addendum](../R0_R_Execution_Addendum_2026-12-31.md) and [promotion plan](../R0_Foundation_Promotion_Plan.md). Existing stage-plan DEC-06–11 remain reserved; no conflicting new DEC numbering. Root `src/` and `tests/` retain placeholders; code stays under prototypes.

Recommendation remains **conditional / not yet accepted as a reusable foundation** until mandatory automated evidence, actual V01–V07 observations and Ari/user approval are complete. After any separately authorized commit, rerun doctor/sync and full WSL/Docker suites against that exact HEAD. Promotion and R1 tooling/R2 scientific calculation require separate approved prompts. No production-readiness claim.
