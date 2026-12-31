# R0-R working decisions R0R-DEC01 to R0R-DEC04

31 December 2026. Authorized bounded hardening defaults; subject to Ari/user review. R1/R2 and production promotion are not authorized.

## R0R-DEC01 — structural decoding versus scientific authority

The generated, versioned structural JSON Schema is the common wire authority. Independent dependency-free interpreters in Rust, Python and .NET implement only its documented local subset; unsupported schema features fail closed. No external schema fetch, package installation or second scientific engine. Supplemental rules cover strict UTF-8/Unicode, duplicate JSON keys, finite f64 numbers, lexical JSON integers, exact canonical i64 strings, 1 MiB bytes, depth 64 and bounded collections. Python/.NET may materialize a bounded JSON tree before schema collection checks; this is not a streaming allocation guarantee.

Standalone decoding reports STRUCTURALLY_VALID / REJECTED_STRUCTURE and scientific NOT_EVALUATED. Full validated transport data, not only summaries, is compared. Rust alone reports SCIENTIFICALLY_VALID or REJECTED_SEMANTICS for accepted scientific payloads. A mixed negative fixture is a harness, not a scientifically accepted snapshot. The legacy Rust validate status alias remains only for the existing harness; explicit structural/scientific/harness statuses govern new consumers. No state publication API exists.

V1 fixes enforce the already intended structural types and explicit nullable fields. Unsupported epoch/scale tags remain structurally typed strings and are rejected by scientific validation; intentional negative trials are not made structurally undecodable. Document these schema bug fixes. Preserve the original S01–S08 bytes and historical reports. New effect-accounting data uses an explicit v2 extension, not a silent reinterpretation of v1 fields.

## R0R-DEC02 — verified mathematical types and precision

Separate deserializable time DTOs from privately stored verified time. Positions/displacements require verified time, valid local frame identifiers and fallible constructors; registry membership remains a registry responsibility. Dimensions validate operands and results within ±16; serde cannot construct invalid domain values. Derived values remain finite and dimensional semantics stay protected at compile time.

IEEE f64 rounding/cancellation and gradual underflow to representable zero are allowed unless a domain constraint requires a nonzero positive result. Overflow/nonfinite results reject. No arbitrary-precision physical accuracy is implied. Proposed transfers must be nonnegative, on hand, directionally observable, exactly representable debits/credits under the bounded R0 policy and match their declared after-state. Resolution-limited transfers return E_PRECISION, not conservation success through tolerance.

## R0R-DEC03 — versioned effect accounting, not a force resolver

V1 context remains an explicitly labeled historical fixture policy with unspecified acceleration effect; it is never silently called gravity. V2 separates contribution ID, physical entity, representation/model version, effect, role, units, accounting coverage, validity and operation/world/timeline/revision. It selects descriptor participation only and never sums different effects or executes physics.

V1 source IDs now reject collisions with any world entity, including subject and null-mass entities, and duplicate required/excluded entries reject. Its original unknown subject-field metadata remains unknown for compatibility; a known subject-generated acceleration without an explicit effect/role is unsupported and rejected. V2 is required for permitted typed subject-generated effects. Original canonical fixture bytes and expected outcomes are preserved.

Same-effect equivalent physical contribution/coverage cannot be counted twice; distinct effects are not automatically duplicates. Containment implies overlap only for declared subtree accounting of the same effect/inventory coverage. Unknown or ambiguous coverage fails conservatively. Source IDs cannot collide with any entity, including massless entities or the subject. External gravity excludes self contribution. Other self-generated descriptors require an explicit supported subject-input role/policy. Explicit/automatic/hybrid selection stays deterministic and immutable; missing required data is unknown, never zero.

Manual V01–V07 remains NOT RUN until real user evidence; automated screenshots do not close that gate. Promotion is a separate reviewed plan, not a move into production paths during R0-R.

## R0R-DEC04 — supplied-reference membership before selection

The final-correction prompt authorizes the narrow working default: every supplied contribution must identify an entity in the selected immutable snapshot, even if excluded or not selected. Validate ID/membership before coverage comparisons or preparation of sorting keys. Other model/effect/unit/role/frame/validity evaluation retains the existing selected-source policy; this does not turn an excluded descriptor into a calculated result or a second semantic authority. World/snapshot scope validation still precedes contributor preparation.

Checked lookups return E_MISSING with source/entity context, never a default ancestry or caught panic. Fallible sort-key preparation retains the prior aggregate/ancestry/resolved-entity/stable-ID order. Original S01–S08, all41 S09 cases and the original80 corpus inputs/expectations remain immutable; the separate S10 extension and distinguishable corpus additions provide direct and CLI layer regressions. See [final correction handoff](../development-plan/handoffs/R0_R_Final_Correction_and_Verification_2026-12-31.md). The supplied-reference policy is explicit for Ari/user review; no physics, force sum, promotion or new stage is approved.

These identifiers are scoped to R0-R; stage-plan DEC-06 through DEC-11 remain reserved for later solver/state/model/deployment decisions.
