# Codex execution prompt — R0-R: Scientific Foundation Hardening and Acceptance

**Project:** Exodus: Humanity / Exoplanet: Genesis — Mode A  
**Date:** 31 December 2026 | **Revision:** 1.0  
**Predecessor:** R0 Scientific Foundation and Visual Verification  
**Suggested branch:** `feasibility/science-r0-r`  
**Suggested repository location:** `docs/genesis/development-plan/prompts/GenesisScienceSimulatorPrompts/science/01A_R0_R_Scientific_Foundation_Hardening_and_Acceptance.md`

## 1. Objective and execution boundary

You are Codex working in the existing Exodus-Humanity repository. Execute the narrow R0-R remediation and acceptance stage. The first R0 implementation has been reviewed and conditionally accepted as a prototype; it is not yet approved as the definitive scientific foundation. Resolve three review findings, strengthen regression evidence, complete or explicitly hand off manual visual verification, and prepare a concrete plan to promote reusable components into production-intended development.

Implement the fixes and tests rather than returning only a proposal. Use the engineering defaults below unless a material incompatibility requires review. Work incrementally and record evidence after each package. Do not start R1 or R2, add real gravitational/other scientific solvers, move the entire repository into a new structure, create production services, introduce an LLM, persistence, cloud, Kubernetes cluster or game functionality. No Godot. Unity remains deferred. Preserve the original Exodus vision and Genesis Mode A scope. No commit, push or merge without explicit user authorization; do not reset/clean the user's checkout.

### Required references

Read current AGENTS.md, repository instructions, existing common execution contract and:
- Original product baseline and architecture kickoff.
- Architecture package v0.3 (including R0 implementation addendum), stage-wise plan v0.2 and R0 execution addendum.
- `docs/genesis/decisions/R0_Working_Decisions_DEC01-05.md`.
- `01_R0_Scientific_Foundation_and_Visual_Verification.md` (newer execution prompt; superseded historical R0 prompt remains history).
- `docs/genesis/development-plan/handoffs/R0_Progress_and_Review_2026-12-31.md`, `R0_Next_Session_Resume_2026-12-31.md`, and `R0_Preflight_Docker_Remediation_2026-12-31.md`.
- `prototypes/science-platform/foundation/README.md`, manifest, foundation/visual code and existing tests.

Use the exact current repository paths; do not invent missing documents. If later approved decisions exist, reconcile them.

## 2. Preflight and baseline

Ari independently reviewed branch `feasibility/science-r0`, commit `74254de6794b9065f1083c4d0cd2044a49431437`. It is the intended baseline, not permission to reset the tree. Check actual Git HEAD, remote ancestry, dirty files, branch and current versions. Create/use the suggested isolated branch if authorized and safe; preserve user modifications.

Recorded final R0 gate `r0-final-20261231T140959Z`, pre-commit managed source fingerprint `d86da097b55b2057bdc2033880d4caf922be63346984f7363e630d9586ae186b`:
- WSL `prep-20261231T141002Z-694fbb`: 224 PASS.
- Docker `prep-r-container-20261231T141106Z-e758b5`: 244 PASS (162 direct, 82 explicitly delegated).
- Six Chrome headless panel smokes `r0-browser-20261231T141328Z`: PASS; manual visual acceptance NOT RUN.
- Ari retrieved all 97 managed source files at the pushed commit: 52 exact byte matches and 45 line-ending-equivalent to the pre-commit evidence; no unexplained difference. Independently: 70 of 82 Python infrastructure cases passed, 12 could not execute due to unavailable pinned Rust in Ari's review environment; 8 evidence tests, 9 Node adapter cases, eight fixture regeneration checks and schema regeneration passed. These do not substitute for the target Windows/WSL/Docker qualification.
- PREP-R Docker evidence correction is accepted in scope: preserve its exclusive temporary files, bounded atomic replacement retries, failure diagnostics and historical failure evidence. Do not change the shared lifecycle writer or security settings as part of R0-R.

From Windows repo root, with the existing Docker Desktop engine running, run the actual supported commands before editing:
```powershell
.\scripts\feasibility\science\science-doctor.bat --sync
.\scripts\feasibility\science\science-wsl.bat test --suite all
.\scripts\feasibility\science\science-docker.bat test --suite all
```
Check current source/config identity, pinned Rust 1.91.1, .NET SDK 10.0.401, Python and existing Node/browser versions against manifest, current receipts, evidence export and isolation. Account for changed commit and line endings; do not weaken source-byte identity to normalize away real modifications. Preserve the historical stale user instance at 5091 and unrelated containers. Use isolated instances. If mandatory preflight fails, stop and provide precise blocker evidence; do not repeatedly rerun until success. Kubernetes remains blocked by the known Windows TLS issue and is not a gate. No new installations/upgrades or AV/ACL/trust/firewall changes.

## 3. Work package R0-R.1 — Structural contract parity (finding R0-F01, High)

### Confirmed issue and architecture decision

The canonical Rust library performs semantic validation. Independent Python and .NET boundary readers exist, but the parity harness compares selected summaries and selected negative cases, not comprehensive wire-schema agreement. Ari reproduced Python acceptance of four invalid inputs by mutating S01:
1. Fixture `provenance` changed to integer 123.
2. Entity `provenance` changed to integer 123.
3. Representation `{"type":"layered","layer_ids":["missing"]}` referencing a nonexistent entity.
4. Added material inventory of 1e100 kg to an entity with smaller authoritative mass.

The first two violate structural typing. The latter two are scientific/relationship semantic errors that canonical Rust rejects. Determine actual .NET and Rust outcomes, do not assume all readers fail in the same way. Preserve regression proof of the original behavior; use temporary mutation copies, not edited canonical positive fixtures.

Adopt explicit layers:
- **Wire/structural validity:** same supported shapes, types, required fields, enum/discriminator, bounds, exact integer strings, known schema version, duplicate-key policy, finite values and explicit null semantics. All accepting standalone boundary readers must enforce the common wire contract.
- **Authoritative scientific validity:** Rust alone decides physical/relationship/context admissibility; Python/.NET may use their independent readers for transport and diagnostic comparison, not independently decide that unvalidated data constitutes a valid scientific world. Do not build three competing scientific validation engines. The bridge/host must preserve authority, error codes and no mutation; no new production network API.
- A structurally valid but semantically invalid document may be decoded, but must not be exposed as a scientifically accepted snapshot/request/result. Distinguish STRUCTURALLY_VALID / REJECTED_STRUCTURE from SCIENTIFICALLY_VALID / REJECTED_SEMANTICS / NOT_EVALUATED (or consistently documented equivalents). A fixture harness PASS means expectations met, not that every negative trial is valid.

Review `foundation/src/contracts.rs`, `src/main.rs`, `codec.py`, `dotnet/Program.cs`, `schema_generate.py`, generated JSON schema, and `scripts/feasibility/science/r0.py`, `r0_docker.py`. Define a single versioned structural contract source, preferably retain existing Rust-generated JSON Schema with explicit supplemental rules for constraints JSON Schema cannot express (e.g. duplicate JSON keys, finite parsing, bounded bytes). Choose a small maintainable strategy for structural checking in Python/.NET with existing dependencies and pinned toolchain. Do not introduce a paid service, new package ecosystem or mandatory online dependency. Schema version remains v1 only for backward-compatible bug fixes; if context revisions below change the wire contract, use explicit new version or a documented bounded compatibility adapter with tests. Never silently change old schema meaning.

### Required implementation and verification

- Validate all required and optional field types recursively, including provenance, IDs, arrays, fixed vector/transfer lengths, nullable values, uint ranges, bool vs int, discriminators and nested trial/request shapes. Prevent coercion, unknown/missing fields, duplicates, excessive payloads/collections, NaN/Inf and malformed numeric strings. Apply bounds before large allocations where supported; document limitations. Preserve intentional semantic-negative trial data in harness envelopes: wrong scientific values are not necessarily structurally malformed.
- Ensure serialization/decoding retains the scientific values needed across language boundaries: exact seconds/nanos and identifiers, vectors/units/frame and representation fields, immutable refs, null/unknown, not just counts/sums. Full semantic transport projection or normalized typed round-trip is acceptable; f64 comparison uses a documented transport/numeric policy, integers/strings exact. Keep physical aggregate mass distinct from sum of declared entries.
- Add shared positive/negative corpus with explicit expected structural and canonical semantic outcome and provenance. Reproduce the four reported inputs before/after. Include structural variants for wrong scalar types, nested missing/unknown fields, duplicate keys/IDs, malformed timestamp, transfer length, invalid array and bounds, wrong union tag, numeric NaN/Inf/overflow, null where not allowed, valid null where allowed, Unicode/invalid ID/encoding as relevant. Some errors (duplicate entity IDs, material balance, unknown layer ref) are semantic; agree classification in tests rather than requiring identical implementations to reject at the decode layer.
- Prove that structurally valid cases with missing layer refs and overfull material ledger cannot reach a canonical SCIENTIFICALLY_VALID result or publication; if an independent reader emits a transport summary, label it explicitly nonauthoritative. Compare structural status across Rust/Python/.NET using actual subprocess invocation of each, not a fake parser or the Rust output echoed by the other readers. Use a common corpus for portable structural negatives. Verify expected semantic diagnostics from Rust. Preserve legacy fixtures and test expectations.
- Add direct Docker tests for the same portable structural corpus in Rust and .NET, including reported structural negatives and valid cases; canonical semantic-negative tests execute Rust inside the container. Python/Node delegation must stay labeled and not counted as direct Docker coverage. Do not require production runtime to contain .NET SDK or Python if not already present.

**Exit:** all structural cross-language mismatch cases closed, scientific authority explicit, negative tests cannot claim scientific acceptance, generated schema matches authority and compatibility is documented.

## 4. Work package R0-R.2 — Mathematical invariant hardening (finding R0-F02, Medium)

Review `foundation/src/math.rs`, `src/time.rs`, `contracts.rs` and all callers. R0 uses finite f64 SI, typed quantity semantics, static right-handed inertial frames and exact signed i64 seconds + normalized nanos; preserve these decisions. No generic symbolic algebra, dynamic rotation, relativity or numerical integrator.

Confirmed gap: `Position::displaced()` compares frame and time equality but unlike `Position::difference()` does not independently validate both timestamps. Two equally malformed timestamps can therefore satisfy equality. Add a regression reproducing this through public construction then fix. Review every public mathematical constructor/method for bypasses; in particular public fields on ScientificTime, Position/Displacement, Dimension and derived primitives, direct serde deserialization of invalid values, frame identifier semantics and validation at arithmetic boundary.

- Prefer validated constructors/private internal state plus read-only accessors for domain types. Where public DTOs must remain deserializable, separate them from verified mathematical domain types and require explicit fallible conversion. Minimize API churn; no unneeded wrappers or generic inheritance. Preserve semantic compile-time protection (energy vs torque, positions vs displacement, quantity dimensions, absolute/delta temperature). Validate time and frame compatibility consistently for point/displacement operations and at any public boundary. If a frame needs a registry for existence, do not pretend a local mathematical type validates registry membership.
- Dimension exponents: enforce ±16 on operands and results; reject invalid constructed inputs even if arithmetic would cancel them into allowed range. Validate finite numeric operations (including intermediate overflow, f64-to-f32 overflow, division by zero, zero norm). Define supported magnitude/range and explicit underflow/cancellation policy; use robust calculations where small and justified. Do not arbitrarily clamp scientific values or claim all underflows are errors when zero/rounding is valid. Do not change scientific acceptance thresholds to make tests pass.
- Add direct regression/property tests for invalid-but-equal time, epoch/time/frame mismatches, pre-epoch/integer endpoints, normalized fractions, timestamp overflow, finite extreme scalar/vector cases, invalid dimensional exponents, nonnegative absolute temperature, allowed negative coordinates, very small/large representable values and camera-relative precision. Keep one billion years + 1 ns exact. Tests explicitly distinguish representation limits from physical accuracy.
- Review transfer semantic validation for explicit nonnegative/on-hand amount constraints and safe balance comparison, including large/resolution-limited inventories; do not implement hydrology. If arithmetic can numerically round away an impossible transfer, reject or return bounded unsupported/indeterminate under documented precision policy. Do not present a tolerance as permission to violate conservation.
- Include at least one intentional failure/mutation showing the strengthened validation actually detects the previous bug. Use deterministic property seeds, record ranges, expected/observed results. Rust fmt/clippy/tests/doc compile-fail remain required. Cross-language transport tests reflect any revised domain-to-wire mapping.

**Exit:** valid mathematical objects cannot bypass invariants via supported public APIs; explicit errors and test coverage for confirmed gap and relevant extremes; supported precision limits recorded.

## 5. Work package R0-R.3 — Environmental source identity and effect semantics (finding R0-F03, Medium)

Current R0 context code resolves explicit, automatic and hybrid fixture candidate lists. It correctly rejects certain transitive parent/child aggregate overlaps, but it treats an entity and fields generated by that entity as overlapping without enough information about what physical effect is represented. Do not mistake fixture source selection for an actual force resolver.

Define a small, extensible source-accounting contract that separates:
- Stable physical entity ID (the originating object/system).
- Effect/quantity category (e.g. gravitational acceleration, electromagnetic field, thermal irradiation; no scientific implementation).
- Representation/source contribution ID, model/version and coverage/validity differentiators as necessary.
- Scientific role/aggregation descriptor: resolved entity, prescribed/aggregated field or excluded; subject and contributor roles distinct. Explain identity scope within world/timeline, frame/time and operation context.

**Rule:** two representations of the same physical contribution for the same effect and validity must not be counted twice. Distinct compatible effects from the same physical entity are not inherently duplicates. A parent aggregate and child constituents overlap for a conserved inventory/effect only when declared accounting coverage overlaps; containment is not universal evidence of physical equivalence across domains. Keep R0 scoped to a conservative documented fixture policy; do not design a full field engine, catalogue of forces, physics or complex coverage solver.

- Audit `resolve()` in `foundation/src/contracts.rs`: candidate IDs colliding with entity IDs (including massless entities and subject), field-to-physical source refs, explicit vs implicit selection, duplicate exclusions/required IDs, override precedence, unknown data, transitive overlap, frame/time/validity, and typed result. Prevent ambiguous identity collisions even if an entity isn't a current candidate. Prefer typed/namespaced source keys or strict globally unambiguous IDs within the declared context. For external gravity exclude self contribution; for other effects define permitted subject-generated inputs explicitly or reject unsupported role. No universal claim that every self-generated field is invalid.
- Add minimum typed representation category/effect/role info and deterministic overlap policy. For existing fixtures preserve physical-source semantics via an explicit compatible mapping (unknown effect is not silently gravity). Distinguish representation identity from effect/source identity; never add raw vectors of differing units just because the source entity matches. Unknown field remains unknown; not zero. Missing required source/coverage or ambiguous conflict returns typed error, not false PASS. Keep deterministic ordering, included/excluded reasons, budget bounds, immutability and no authoritative state update.
- Add synthetic descriptor fixtures/testing cases for: same physical body + two gravitational representations (duplicate); same body + declared gravity and electromagnetic effects (distinct, descriptor-only); entity/field ID collision (including subject/massless entity); two different bodies/effects; transitive parent/child overlap within one effect; same parent/child with unrelated effect (not automatically duplicate); known and unknown required field; explicit/auto/hybrid competing inputs; invalid frame/time, unavailable effect, ambiguous or duplicate inclusion/exclusions; required source budget; standalone explicit context limitations. R0 registry is fixture-backed, not a universal world registry. Do not add a discovery algorithm, global per-slice calculation, new domain or autonomous simulation.
- If schema evolution is required, preserve original S01–S08 and reports in history, provide separate v2 or explicit versioned fixture extension with documented compatibility/rejection and update schema/readers, reference generation, adapter/report and manifest together. No stale report under new source identity. Do not break old tests merely by changing their expected semantics. Add new evidence that tests both same-effect exclusion and distinct-effect inclusion.

**Exit:** ambiguity and incorrect cross-effect overlap resolved in contracts, fixture tests show deterministic per-effect participation and error handling, no real multi-force engine is implemented.

## 6. Work package R0-R.4 — Visual acceptance and UI verification

Reuse R0 Scientific Foundation Inspector; no WebGPU migration or full animation bench. Preserve recorded vs actual reference vs synthetic labels, read-only operation and loopback-only managed lifecycle. If source/effect metadata is revised, reflect it in environment panel (entity ID, effect, representation ID, actual inclusion/exclusion reason, units, unknown status). Do not display hypothetical electromagnetic quantities as an actual force result. Update comparator if necessary so structural acceptance, authoritative semantic result and expected negative test PASS are unambiguous. Small label overlap fixes (moon/planet) or selectable close view are optional, not new graphics work.

Required manual checklist on target hardware/browser:
| ID | Test | Expected observation |
|---|---|---|
| V01 | Select all celestial objects individually | Correct raw IDs, positions, units, velocity/mass, frame/time; true distance vs marker size stated |
| V02 | Switch root and camera-relative frames, inspect exact time | Supported relative precision and exact 1 ns/1 ms difference; underlying physical data unchanged |
| V03 | Switch circle/ellipse; play, pause, step, scrub to end | Recorded data only, correct selected timestamp, stops without extrapolation, no false LIVE label |
| V04 | Exercise explicit/automatic/hybrid cases and new accounting fixture | Correct participation and reason, same-effect duplicate vs distinct-effect descriptors; unknown and invalid visible |
| V05 | Inspect composite systems | Planet/atmosphere/ocean/zone/land relationships and material inventory; no climate/biology claim |
| V06 | Inspect deliberate comparator mismatch and structural/semantic rejection | Numerical mismatch visibly fails even when negative harness passes; actual validator diagnostics, authoritative status distinct from decoded |
| V07 | Resize browser; console/network review; start/status/repeat/stop | Responsive readable UI, no unexpected errors/network dependencies, source/catalog hash shown; safe ownership and clean stop |

Run existing headless tests and six real browser panel smoke captures (if installed browser available); add tests for new context/diagnostic mapping and status. Verify current viewer's actual contract reports, not a disconnected hard-coded display. Record UI screenshot/observations for interactive operations, browser version, viewport and exact source identity. If Codex cannot conduct real manual interaction, leave it NOT RUN with exact user instructions and checklist; do not represent headless screenshots as manual acceptance. Request the user to perform the checks. R0-R closure stays conditional until actual manual evidence is received.

Use verified existing commands:
```powershell
.\scripts\feasibility\science\science-visual.bat --source fixture --instance r0r-visual
.\scripts\feasibility\science\science-status.bat --instance r0r-visual
.\scripts\feasibility\science\science-stop.bat --instance r0r-visual
```
Open printed current loopback URL in browser; stop only the matching instance when finished. If a user review instance is intentionally left running, disclose its identity, the stop command, and do not claim all instances stopped.

## 7. Work package R0-R.5 — Final regression and qualification

- Keep original PREP/legacy regression and reference suite unchanged, retained evidence writer recovery tests, real source/artifact identity, current-run exports, isolated ownership, explicit unavailable status and suite dispatch. Add new cases to existing contract/foundation-reference/visual-fixture/unit suites or named registered required hardening suite, included in `all` for applicable profiles. Never count an empty suite or a delegated test as direct runtime parity.
- Update managed source roots/extensions/build inputs, lockfiles, manifest, container stage definitions and adapter as needed. All new schema/fixtures/test/validator and UI files must fingerprint; validate a mutation invalidates old qualification. No unapproved tool upgrades, network dependency, remote Docker context or trust changes.
- Run focused suites as implementation progresses; execute all final commands on the same identified source. Record exact exit codes and actual assertion counts (not fixed historical totals). Include direct and delegated scopes, expected vs actual and unresolved issue. All mandatory suites must be successful.
```powershell
.\scripts\feasibility\science\science-doctor.bat --sync
.\scripts\feasibility\science\science-test.bat --suite contract
.\scripts\feasibility\science\science-test.bat --suite foundation-reference
.\scripts\feasibility\science\science-test.bat --suite visual-fixture
.\scripts\feasibility\science\science-docker.bat test --suite contract
.\scripts\feasibility\science\science-wsl.bat test --suite all
.\scripts\feasibility\science\science-docker.bat test --suite all
```
Confirm actual CLI support for names and profiles. If new suite registered, provide its exact command. Test evidence must show the reported bugs before correction and new regressions passing, rather than merely asserting closure. Preserve original failed run files and artifacts from previous stages and all new failures. Inspect final resource cleanup and prove no unrelated instance disturbed. Log bounded timing/payload observations as experimental, not production performance targets.
- Preflight on pushed R0 commit and final qualification on actual R0-R working source are distinct. If actual user authorization permits committing R0-R, perform a fresh doctor/sync + full WSL/Docker test after commit against that exact commit identity; if authorization absent, report tested dirty source, and make post-commit qualification an explicit pending gate for user/Codex. Never mislabel pre-commit evidence as post-commit evidence. Do not fabricate production readiness.

## 8. Work package R0-R.6 — Promotion plan and architectural readiness

We are moving from feasibility to production-intended engineering, not releasing a production platform. Keep code in its current tested location for R0-R except narrow internal cleanup needed to close findings. Prepare a promotion and dependency inventory, not a wholesale repository reorganization. Distinguish:
- **Promote/refine:** canonical Rust mathematical primitives, exact scientific time, contract schema/validation core, context accounting, reusable immutable references and fixture/report adapters.
- **Retain as engineering tools:** scientific reference generator, benchmark fixtures, negative corpus, launcher/test harness and read-only inspector (later R1 evolves into reusable test bench).
- **Retain as historical prototypes:** legacy feasibility orbit host and experimental platform proofs, with regression references; don't copy implementation blindly into production-intended service.
- **Still deferred:** actual scientific Calculation and Simulation Services, domain solvers, persistent state, agent/MCP, production deployment, Kubernetes scale, cloud, client game.

Review actual existing root `src/`, `tests/`, project manifests and naming conventions. Propose destination paths and phased migration order with a dependency graph, ownership/API/schema policy, stable crate/package boundaries, test/build/manifest changes, risks, and deprecation/compatibility strategy. Suggested logical structure: `src/foundation/` for reusable math/contracts/state, `src/services/` for future calculation/simulation/umbrella and scientific domains, `tools/science-test-bench/` and `tests/` for reference/visual/integration fixtures. Adapt to real repo and Rust workspace conventions; no need to create twelve empty services. Logical service boundaries do not dictate network deployment. Recommend R1 tooling and R2 production-intended calculation slice separately. No bulk migration now; promotion will be a separately reviewed implementation decision.

Update DEC-01–05 with hardening decisions (retain historical decisions and explicit versioning; add DEC identifiers if appropriate), architecture and stage plan addendum with R0-R gate and transition intention. Preserve original Exodus flagship and existing Genesis Baseline. Do not declare R0-R 'production ready'.

## 9. Acceptance matrix and handoff

| Gate | Acceptance evidence |
|---|---|
| H01 | Four reported invalid inputs reproduced; structural mistakes rejected consistently; canonical semantic mistakes rejected and never scientifically accepted |
| H02 | Structural corpus across actual Rust/Python/.NET, exact/typed transport parity, distinct authority status, generated schema/compatibility check; direct Rust/.NET Docker negative checks |
| H03 | Invalid-but-equal time regression; validated domain invariants and coordinate/quantity semantics, finite/precision boundary tests, point/energy compile-fail tests |
| H04 | Source/representation/effect separation; same-effect double-counting blocked, distinct effects represented without false calculation; collision, overlap, unknown and precedence tests |
| H05 | All prior F01–F12 foundation and PREP regressions remain successful; additional hardening checks are nonempty and required |
| H06 | V01–V07 actual manual checklist and headless automated verification, source-bound evidence; manual not silently inferred |
| H07 | Final WSL/Docker suites current identity, scope/direct/delegation counts, current-run exports, safe lifecycle, historic failures preserved; post-commit identity verified or explicitly pending |
| H08 | Explicit architecture decision/compatibility documentation and reviewed-ready promotion plan; no premature production code or R1/R2 development |

Create a dated handoff `docs/genesis/development-plan/handoffs/R0_R_Progress_and_Acceptance_YYYY-MM-DD.md` and a separate promotion plan (suggest `docs/genesis/development-plan/R0_Foundation_Promotion_Plan.md`). Include:
- Review finding → actual root cause → changed code/tests → before/after evidence → residual risk.
- Working decisions, exact changed paths, API/schema compatibility consequences, rationale for choices and deferred work.
- Current branch/commit/dirty source fingerprint, environment/tool versions, runtime/image/artifact receipts and exact commands, exits, counts and evidence locations.
- Acceptance matrix with PASS/FAIL/BLOCKED/NOT RUN (NOT APPLICABLE only with reason), manual results or pending user checklist, post-commit verification state and cleanup.
- Clear recommendation: **accepted as reusable foundation** only after mandatory technical and manual gates are closed and Ari/user approve; otherwise **conditional / blocked** with precise outstanding work. No claim of production-readiness.

Finish with a concise user-facing implementation summary and stop for Ari/user review. Do not begin R1/R2, move libraries, or publish/merge changes without applicable authorization. Subsequent R1/R2 prompts will establish actual graphics and physics development.
