# R0-R final correction and verification

31 December 2026, Asia/Calcutta. Authorized by `01B_R0_R_Final_Correction_and_Verification.md`. Scope: prototype scientific foundation correction, qualification and acceptance documentation; no production migration, new solver or R1 implementation. Genesis remains separate from Exodus.

## Decision and repository identity

**TECHNICAL PASS. Manual acceptance: partially confirmed; remaining aspects MANUAL_PENDING. Ari/user final acceptance: pending.** All mandatory technical profiles and corrected-source browser checks passed. R0-R is not fully accepted until the required manual/approval gates are resolved; technical success does not authorize promotion or the next stage.

Branch `feasibility/science-r0-r`, HEAD/upstream `175a7920a107ed91c6130e881756869745365fc9` (`Visual verification`). The only initial untracked file was the user's final-correction prompt. Since reviewed commit `1523dd2...`, the intervening commit added visual documentation and a foundation README link; executable resolver code was unchanged. No reset, clean, commit, merge or push performed. Final correction remains a dirty working tree; it is not post-commit qualification.

Preflight source `eec0ce1fe93df7d04ad4867da4705d8a74e88b25278a1594f09944c14fbf08b2`, 189 managed files. Corrected qualification source `67380e36af2563f61c78e3366e55805ad05bf50c9132dcafe68b132edd7d1525`; 218 managed files, with complete final source/artifact receipts below. Source includes commit and raw content; no identity normalization or equivalence between historical sources was assumed.

Current pointer `.local/science/bridge.json` targets `/home/genesis/projects/Exodus-Humanity-science-175a7920a107` in existing Ubuntu 24.04 WSL 2 `ExodusFeasibility`, workspace `exodus-644fdcdfbdf1`. Rust 1.91.1, .NET SDK 10.0.401, Python 3.12.3; scientific venv/pins unchanged. Existing Windows Node 24.11.1 and Chrome 159.0.8154.113 supply adapter/browser checks. Linux doctor explicitly reports no local Node/Docker binaries; Windows Node delegation and the separate local Docker Desktop `desktop-linux` adapter are the actual execution paths. No toolchain/package/cloud/cluster/security changes or new dependencies were introduced.

## R0R-F01: observed before and corrected after

Preflight: `docs/genesis/technical-research/evidence/runs/r0r-final-preflight-20261231T174644Z/`. Doctor/sync and local Docker engine/context checks passed, with source/lock hashes, current pointer and initial named-instance states recorded. `user`, `r0-visual` and `r0r-visual` were ATTENTION because their sources were older; the new `r0r-final-visual` name was stopped. No user instance was rebuilt or terminated.

Before/after evidence: `docs/genesis/technical-research/evidence/runs/r0r-final-before-20261231T174826Z/`. Inputs are isolated mutations of existing cases, not edits to historical fixtures. The private offline probe calls the real public Rust resolver directly; the CLI runs actual strict decoding/validation. No catch_unwind, panic handler or fallback value was added.

| Mutation group | Observed before correction | Expected/observed corrected behavior |
|---|---|---|
| A: one explicit dangling entity | Already returned E_MISSING | E_MISSING retained |
| B: later-sorted same-effect explicit contribution | Direct resolver and both CLI forms panicked, exit101 | Typed E_MISSING before overlap |
| C: eligible automatic candidate with missing entity | Direct resolver and both CLI forms panicked, exit101 | Typed E_MISSING before sorting |
| D: invalid hybrid automatic candidate, not explicit or excluded | Direct resolver and both CLI forms panicked, exit101 | Typed E_MISSING before sorting |
| E: reverse input and change source-key ordering | Three variants panicked; the earlier-key explicit variant already returned E_MISSING | All four return E_MISSING independently of input/key order |
| F: four excluded/unselected variants | Direct resolver returned a resolution; absent reference was not validated | All four reject E_MISSING under the explicit supplied-reference membership policy |
| G: valid/unknown/cross-effect/overlap and adjacent legacy cases | Existing expectations preserved as baseline | Original 41 v2 results unchanged; original math/codec/legacy regressions retained |

There were18 observed panic terminations across six mutation variants and three entry paths; this is not an inferred code-review claim. `before-results.json` preserves inputs, hashes, outputs, exits and stderr. `after-results.json` and `after-verification.json` record all 12 cases × three operations, with zero panics. Nine new direct Rust test functions pass. These focused correction receipts precede the final history-path portability adjustment; complete final-source suites below establish final qualification.

Layers are explicit: direct resolver returns Err/E_MISSING (probe exit1); intentionally negative fixture returns harness PASS/CLI exit0, top-level science NOT_EVALUATED and per-case REJECTED_SEMANTICS/E_MISSING; an expected-success fixture with the same invalid reference returns CLI exit1/E_COMPARE with nested E_MISSING. Neither result publishes or accepts a scientific world. Python/.NET correctly decode the valid wire shape with scientific NOT_EVALUATED; they do not duplicate Rust semantics.

## Implementation, policy and lookup audit

- `foundation/src/effects.rs`: checked `entity_parents` and source lookup helpers; all supplied entity IDs are validated against the selected snapshot before overlap or sort-key preparation. Candidate keys are prepared fallibly, then sorted by the same aggregate/ancestry/resolved-entity/stable-ID priority. No unchecked map indexing remains in this resolver. Error path `contribution.entity_id` names the missing entity and contributing source in its context. No default ancestry, zero field or recovery from panic.
- **Smallest explicit policy decision:** every supplied descriptor must reference an entity in this immutable snapshot, including excluded and unselected descriptors. ID/membership checks are total; full model/effect/units/role/frame/validity evaluation keeps the prior selected-source semantics. Exclusion does not authorize dangling references, and this decision does not silently redesign selection. World/scope validation still occurs first. This working default is documented as scoped R0R-DEC04 for Ari/user review.
- Adjacent v1 selector audited: `World.validate` proves entity/relationship integrity and acyclicity; all fields resolve their physical source before candidate/ancestry indexing, and selection IDs are checked. A new direct dangling-v1-field regression verifies E_MISSING. No broad rewrite of that verified legacy path or physical thresholds.
- `missing_entity_generate.py` and separate `fixtures/extensions/s10-missing-entity-v2.json`:12 new v2 negative cases. `tests/final_missing_entity.rs`: direct A–G/order/exclusion/scope/immutability/legacy coverage.
- `corpus_generate.py`:25 distinguishable additions (combined S10 fixture,12 isolated expected-negative fixtures,12 expected-success mismatch fixtures). The original 80 entries/expectations and raw bytes remain intact. `history/r0r-before-final.json` binds original files/entries; the reference suite verifies those hashes and both schema generators. Original S01–S08/catalog and all 41 S09 cases are unchanged.
- CLI report, manifest/build inputs, read-only routes, Docker byte-parity and Node adapter now include S10. The viewer's Environment selector adds `v2 final correction` cases and displays actual typed E_MISSING diagnostics; validation also lists the actual report rows. The original selector values and drawing semantics remain compatible. Fifteen Node adapter assertions include mapping all 12 new rejections.
- The optional `/favicon.ico` now explicitly returns204 with no body. Unknown/required asset errors and traversal404 are unchanged and tested. This narrow presentation correction removes the historical optional-icon404 without masking other missing resources. Historical failed network evidence remains unchanged.
- Shared evidence writer, scoped publisher, tool pins/lockfiles, root production `src/` and `tests/`, independent reference formulas/tolerances, original mathematical APIs and domain semantics were preserved.

## Regression commands and receipts

From `D:\Exodus\Exodus-Humanity`, using existing approved tools:

```powershell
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

One failed correction run is preserved in `r0r-final-20261231T175533Z`: contract passed, reference failed because the new history receipt used Windows separators in Linux-relative paths (140 PASS/2 FAIL counting the command wrapper). Receipt paths were corrected to portable POSIX form. No old input/hash/tolerance or assertion was relaxed. The run stopped before remaining commands; they were not inferred passed.

Final qualification **PASS**, same dirty source for all nine commands: [commands and exits](../../technical-research/evidence/runs/r0r-final-20261231T175743Z/commands.json), [complete qualification receipt](../../technical-research/evidence/runs/r0r-final-20261231T175743Z/qualification-receipt.json). Current-run native exports include their actual command/suite/log files and original/sanitized hash receipts; no stale run was substituted.

| Command | Exit | Actual runner checks | Evidence run | Seconds |
|---|---:|---|---|---:|
| doctor | 0 | environment/source check | doctor.log | 4.547 |
| contract | 0 | 33 | prep-20261231T175751Z-220572 | 41.625 |
| foundation-reference | 0 | 142 | prep-20261231T175833Z-736b97 | 5.390 |
| visual-fixture | 0 | 28 | prep-20261231T175838Z-d93a2a | 7.297 |
| hardening | 0 | 527 | prep-20261231T175846Z-1d5c55 | 21.063 |
| docker-contract | 0 | 32 direct | prep-r-container-20261231T175905Z-a5788b | 33.578 |
| docker-hardening | 0 | 384 direct | prep-r-container-20261231T175938Z-aa58c3 | 79.313 |
| wsl-all | 0 | 821 | prep-20261231T180100Z-f6f481 | 81.937 |
| docker-all | 0 | 703 (609 direct / 94 delegated) | prep-r-container-20261231T180219Z-e543c0 | 226.735 |

**WSL all:**821 PASS,0 FAIL/ERROR/SKIP/BLOCKED/NOT RUN. Suite checks: unit 63, reference 3, integration 23, regression 2, contract 33, foundation-reference 142, visual-fixture28, hardening 527. Cargo independently reports40 passing test/doc-test cases (previous31 plus nine direct final-reference regressions), including both existing semantic compile-fail tests; fmt and clippy pass.

**Docker all:**703 PASS,0 failed/skipped/blocked required checks. Direct 609 = legacy reference 22 + integration 21 + recovery8 + contract 32 + foundation-reference 142 + hardening 384. Delegated 94 = WSL unit 64 + WSL legacy regression 2 + WSL/Windows Node visual28. No container Python/Node/UI/GPU claim. Counts are runner checks, including command wrappers, not unique scientific assertions across repeated focused/all commands.

**Baseline deltas:** WSL +167 = reference/preservation +14, visual +3, corpus +150. Docker +115 = direct reference +12, direct corpus +100, delegated visual +3. The105-input native corpus has526 raw checks plus its command wrapper; direct Docker has368 corpus checks plus 16 source/artifact/byte/cleanup checks. All 25 new corpus entries have valid shapes: six native checks or four direct container checks per entry. Original 80 entries/expectations and canonical historical bytes remain unchanged.

Image `sha256:60af63663cbbcc38b001159cfbcae59882fac245336c8d4ea1953d47d5c788ff`; digest-pinned base `mcr.microsoft.com/dotnet/aspnet:10.0.12-noble@sha256:0fa044f682cb7d93a5a90401a00c626c66f7b00b86922be9441f869eae039f80`. Foundation binary SHA256 `c37442bd3f5a6efd85f380cfee71bdc885c6ef07ad47bcc653397391a9c70951`. Full artifact, schema/fixture/corpus, lock and 218 managed-file hashes are in the qualification receipt. Build/runtime image is experimental, not production or scientific model qualification.

Original baseline comparison is historical:654 WSL checks,588 Docker checks (497 direct/91 delegated), under the earlier dirty source. Expected count changes come from added checks, not weaker assertions:12 new report rows plus two reference/preservation checks;25 added corpus inputs with full projection/authority checks; one Node mapping, one S10 identity mutation and one explicit optional-icon check. Nine new Cargo tests are nested in the existing command check, not counted again as nine launcher checks. Final actual counts and direct/delegated scope remain the authority.

## Visual evidence and original manual checklist

The historical atlas directory was preserved: `docs/genesis/technical-research/visual-reviews/R0_R_Visual_Review_2026-12-31/`. Its225 views,300 original screenshots,113 report rows,80 corpus inputs, four 17-frame GIFs and 22-page PDF describe committed source `fb0f142...` at `1523dd2...`, not this correction. Read-only hash/media/link inspection and browser opening are recorded separately in new corrected-source visual evidence. No historical screenshots, reports, ZIP or acceptance flags were overwritten.

**Actual user feedback, in substance:** visuals viewed manually; scientific correctness not inferable without more meaningful graphical context, such as moving/intercepting objects. This establishes that the inspector was viewed; it is neither a blanket V01–V07 sign-off nor a rejection of the mathematical calculations. No numerical accuracy is requested by eye.

### Subsequent user manual observations

The user replied to the final review question: “I do not see any console errors. The IDs are fairly readable (This is not the actual graphics we are going for so, I recon, that it will have some graphics text sizing issues). Play pause step controls are working. Root camera displays are understandable for the graphics style chosen.”

[Exact manual feedback record](../../technical-research/evidence/runs/r0r-final-manual-feedback-20261231T181708Z/feedback.json). Confirmed aspects: ID readability (with the prototype text-sizing caveat), understandable root/camera displays, working play/pause/step controls and no observed console errors. No blocking defect was reported for those aspects. This feedback does not identify browser/version/viewport or a displayed source hash; those remain unreported rather than inferred from the automated capture.

The original checklist rows below now distinguish these specific CONFIRMED_MANUALLY aspects from unconfirmed requirements. Numerical verification remains the existing automated evidence; no new numerical or overall stage-acceptance claim is inferred. More polished typography remains later visual-bench work, not a requested R0 code change.

Current-source visual evidence **PASS_AUTOMATED**: [focused visual report](../../technical-research/evidence/runs/r0r-final-visual-20261231T180629Z/Current_Visual_Verification.md), [40 browser checks /20 captures](../../technical-research/evidence/runs/r0r-final-visual-20261231T180629Z/browser/summary.json) and [owned lifecycle/teardown](../../technical-research/evidence/runs/r0r-final-visual-20261231T180629Z/summary.json). Six actual Chrome panels, real selection/frame/time/playback/unknown/mismatch checks, all 12 S10 typed rejections,1024/390 px layout and application network/console trace passed at source `67380e36af2563f61c78e3366e55805ad05bf50c9132dcafe68b132edd7d1525`. The corrected recorded report has125 canonical checks; the corpus has105 inputs. These are separate from historical113/80 counts.

All 333 historical package file hashes were verified read-only, with 225 historical views,300 original PNGs, four 17-frame GIFs and 22 PDF pages; atlas/overview opened in Chrome and overview images loaded. The original source/capture status remains historical. Current favicon requests returned204; no application4xx, external request, JavaScript exception or console error was captured. Explicit final viewer start/repeat/identity/expected-run stop succeeded; final status STOPPED and its port 53469 no longer responded. Existing user viewers37921/sourcefb0f142… and 41299/sourced86da097… remained responding; stale user5091 remained nonresponding. No user viewer was stopped, and no new review process is intentionally left running. Browser automation remains distinct from user manual confirmation.

| ID and original requirement | Current automated evidence | Actual user-observed evidence | Status / remaining action |
|---|---|---|---|
| V01 Select all celestial objects individually | PASS_AUTOMATED — Historical six-object screenshots; current selection/ID/unit/frame check and Objects panel; [capture](../../technical-research/evidence/runs/r0r-final-visual-20261231T180629Z/browser/selected-moon.png), test `object-selection-id-unit-frame` in linked browser summary | CONFIRMED_MANUALLY: IDs fairly readable; notes the prototype graphics text-sizing caveat | MANUAL_PENDING: all-object/SI/raw-value match not specifically reported |
| V02 Switch root and camera-relative frames, inspect exact time | PASS_AUTOMATED — Both frame views, f64-before-f32 offset, unchanged raw point and exact fine-time adapter/browser checks; [capture](../../technical-research/evidence/runs/r0r-final-visual-20261231T180629Z/browser/panel-frames.png), test `relative-frame-and-exact-time` in linked browser summary | CONFIRMED_MANUALLY: root/camera displays understandable for the chosen style | MANUAL_PENDING: exact fine-time labels and raw-coordinate invariance not specifically reported |
| V03 Switch circle/ellipse; play, pause, step, scrub to end | PASS_AUTOMATED — 34 historical recorded frames, four GIFs; current real play/pause/step/end interaction; [capture](../../technical-research/evidence/runs/r0r-final-visual-20261231T180629Z/browser/ellipse-end.png), test `step-one-sample / play-and-pause / end-no-extrapolation` in linked browser summary | CONFIRMED_MANUALLY: play, pause and step controls work | MANUAL_PENDING: switching, scrubbing and validity-end behavior not specifically reported |
| V04 Exercise explicit/automatic/hybrid cases and new accounting fixture | PASS_AUTOMATED — Original 41+new12 typed effect cases, Node mapping, actual missing-entity diagnostics and unknown/zero checks; [capture](../../technical-research/evidence/runs/r0r-final-visual-20261231T180629Z/browser/final-b-explicit-later-pair-table.png), test `all 12 final case IDs / distinct-effects-still-two / unknown-visible` in linked browser summary | No specific accounting observation | MANUAL_PENDING; confirm rejection reasons and distinct-effect/unknown labels are clear |
| V05 Inspect composite systems | PASS_AUTOMATED — Historical14 selections/inventory; current composite raw-network selection; [capture](../../technical-research/evidence/runs/r0r-final-visual-20261231T180629Z/browser/panel-systems.png), test `composite-network-raw-selection` in linked browser summary | No item-specific observation | MANUAL_PENDING; confirm hierarchy/inventory and descriptor-only labels readable |
| V06 Inspect deliberate comparator mismatch and structural/semantic rejection | PASS_AUTOMATED — Current red mismatch, separate harness/science, four reported reader findings and S10 E_MISSING; [capture](../../technical-research/evidence/runs/r0r-final-visual-20261231T180629Z/browser/authority-findings.png), test `mismatch-visible-separate-authority` in linked browser summary | General concern about inferring calculation correctness; no diagnostic-specific sign-off | MANUAL_PENDING; confirm error presentation, not numerical model validity |
| V07 Resize browser; console/network review; start/status/repeat/stop | PASS_AUTOMATED — Current1024/390 layout checks, actual trace, owned repeat/teardown and optional-icon204; [capture](../../technical-research/evidence/runs/r0r-final-visual-20261231T180629Z/browser/resize-390.png), test `resize-1024 / resize-390 / console-and-network; owned lifecycle summary` in linked browser summary | CONFIRMED_MANUALLY: no console errors observed | MANUAL_PENDING: resize/network and named lifecycle not specifically reported |

The existing policy is not waived. **Proposed clarification for Ari/user approval:** R0 human review concerns representation, labels, playback and diagnostic usability; calculated interception/physical-event behavior belongs to R1–R4 evidence below. Keep the original V IDs and require actual specific observations for manual confirmation. More graphical numerical context is a next-stage requirement, not a reason to invent a live R0 solver.

## Proposed R1–R4 graphical and quantitative verification

Planning addendum only, for Ari/user review. Matches the current v0.2 stage names: R1 visual bench/reference playback, R2 elementary orbit, R3 multi-body, R4 events and interventions. These requirements implement no future capability and select no final renderer, solver, timestep or universal tolerance.

**Common contract:** authoritative server result/state/event artifacts; renderer consumes them with explicitly labeled display-only interpolation, never scientific extrapolation. Overlay independent reference and actual paths at matching scientific timestamps. Show SI/frame IDs, scientific clock, physical radii separately from exaggerated markers, overview and encounter-local zoom, tracking, trails, play/pause/step/reset/time scale, raw samples and result provenance. Display unavailable results explicitly. Save machine-verifiable outputs, error metrics, tolerances, min separation and expected/actual event time/type alongside playback; rendering FPS and calculation latency are separate measurements. No LLM in the immediate calculation path.

### R1: reusable bench and prescribed reference motion

Two moving objects/relative motion before any live solver. Synthetic A starts `(-1000, y, 0) m`, `vA=(100,0,0) m/s`; B at origin, stationary unless stated; summed physical sphere radii 100 m. First contact differs from closest approach. Analytic separation is `sqrt((-1000 + vRelative*t)^2 + y^2)`.

| Prescribed reference | Analytic event oracle |
|---|---|
| Direct crossing y=0 | First contact9 s; centre alignment/closest approach10 s; minimum separation0 m |
| Near miss y=150 m | Closest approach10 s/150 m; no contact |
| Grazing y=100 m | Tangency/closest approach10 s/100 m |
| B moving at 20 m/s in +x | Relative speed80 m/s; first contact11.25 s; closest approach12.5 s |
| Samples only at 8 s and 12 s for direct crossing | Endpoints each200 m apart; contact9 s must be shown from the independent reference, not inferred absent from endpoints |

Show both paths, separation versus scientific time, distinct contact/closest markers, expected versus displayed samples, physical/display radii, provenance and event truth versus interpolation. Continued reference motion after contact is explicitly unconstrained prescribed motion, not collision response. Add recorded circle/ellipse and scope/frame transitions. R1 verifies loading/display/replay of independently defined values; it does not implement gravity or collision physics.

### R2: elementary calculated gravity and integration

After model approval, introduce actual server-calculated central/test-particle or coupled two-body results with explicit regime. Compare independent analytic circle/ellipse, radius/period, position/velocity residuals, applicable invariants and step refinement/convergence. Overlay expected/actual trajectories and quantitative pass/fail under separately approved tolerances/work/validity. Never relabel R0 saved points as calculated output. Fixed-central and coupled-body conservation claims differ.

### R3: environment and multiple contributors

Approved star/planet/moon/asteroid small-N configurations; per-source and net acceleration, active versus prescribed states, coverage/exclusions, explicit/automatic/hybrid contexts, frame transitions and duplicate avoidance. Independent small-N numerical reference, bounded convergence/invariant tests, omitted-effect/horizon/work budgets and latency separate from rendering. No general closed-form N-body claim. Future other-effect vectors remain dimensionally distinct.

### R4: encounters, events and interventions

Actual approved event localization reuses the R1 linear oracles and suitably independent gravitational encounters. Verify first contact, closest approach, hit/miss/grazing/high-speed between-sample crossings; event-time tolerance, physical radius/model/geometry, step refinement and no duplicate events. Distinguish direct candidate/proposal from R5 accepted state/event publication. Collision response, impact scaling, fragmentation and intervention transfer budgets require their own approved model scope; event detection alone does not prove them.

Later stellar/climate/geological/hydrology/astrobiology benchmarks need appropriate field maps, histories, budgets and uncertainty, not rigid-body analogies. Bench remains an engineering tool, not final game UI or a production/mobile stack decision.

## Remaining actions and safe demonstration

After automated teardown, user can start an isolated current-source review instance:

```powershell
.\scripts\feasibility\science\science-visual.bat --source fixture --instance r0r-final-visual
.\scripts\feasibility\science\science-status.bat --instance r0r-final-visual
.\scripts\feasibility\science\science-stop.bat --instance r0r-final-visual
```

Use the latest printed loopback URL and the same instance name. Review Environment → `v2 final correction / ... / final-b-explicit-later-pair` and the automatic/hybrid/excluded variants for E_MISSING. Unknown is not zero; a rejected context is not a zero force. Existing limits remain explicit: wide-scale moon/planet overlap, exaggerated markers, root off-scale placeholder, composite first 11 plot nodes and equal wall-clock cadence versus unequal ellipse scientific timestamp gaps.

Practical manual questions are limited to label/raw-data readability, frame/time clarity, recorded control behavior and understandable rejection/resize presentation. No request to establish mathematical accuracy by watching dots. Ari/user must resolve these observations and approve acceptance/policy before closing R0-R. After an authorized commit, rerun doctor/sync and complete WSL/Docker suites on that exact new HEAD. No library promotion, R1 work or production readiness follows automatically.
