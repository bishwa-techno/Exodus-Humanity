# R0 working decisions — 31 December 2026

Status: working defaults authorized by the current R0 execution prompt, subject to review. Architecture v0.3 and stage plan v0.2 govern; the newer R0 prompt supersedes the old execution prompt. Genesis is distinct from Exodus.

R0-R hardening supplement: [scoped R0R-DEC01–03](R0_R_Hardening_Decisions.md) separates structural decoding from Rust scientific authority, verified mathematical objects from wire DTOs, and v2 per-effect contribution accounting from the historical v1 selector. The historical choices below remain context; they do not claim comprehensive boundary agreement or universal cross-domain overlap semantics. Promotion remains a separately reviewed plan.

## DEC-01 — finite quantities

Use finite f64, SI dimensions ordered length, mass, time, temperature, current, amount, luminous intensity. Exponents are bounded to ±16. Quantity semantics remain distinct even for equal dimensions (energy/torque, angle/ratio, absolute/delta temperature). Only explicit supported conversions are accepted. Positive physical mass; negative coordinates allowed; absolute kelvin nonnegative. Checked arithmetic rejects overflow, division by zero and zero normalization. Point-plus-point has no API. Comparator thresholds are fixture-specific, not R2 accuracy promises.

Evaluate serde/serde_json (MIT/Apache-2.0), already cached and pinned, for codecs. Reuse them without new downloads. glam/nalgebra/unit frameworks could help later but add dependencies and do not themselves enforce our frame/time/point semantics. A small checked primitive library is the bounded R0 choice; no general symbolic algebra or solver.

## DEC-02 — frames

Right-handed static inertial Cartesian frames in meters. Support translation only; reject rotation/dynamic frames. Subtract origin in f64 before optional f32 display conversion. A 0.25 m offset near 10^12 m is representable here; arbitrary precision is not promised. Projection does not mutate scientific state.

## DEC-03 — chronology

Epoch `genesis-epoch`, scale `coordinate`: mathematical simulation coordinate time, not UTC or relativity. Signed i64 whole seconds as canonical decimal strings plus u32 normalized nanos [0,999999999]. Pre-epoch times use floor normalization, e.g. -1 second + 999999999 ns = -1 ns. Use checked i128 nanoseconds for durations; local f64 duration conversion restricted to ±2^20 seconds. Julian year = 365.25 × 86400 seconds by convention. Wall/playback clocks are separate.

## DEC-04 — contracts

Version 1 strict unknown-field rejection, bounded payloads/collections/identifiers, stable IDs and immutable snapshots. Entity components have typed storage, not arbitrary solver dictionaries. Registry/context resolution is a deterministic fixture selector, not a gravity model. Explicit sources override automatic selection only with an explicit hybrid policy. Unknown is represented explicitly. Reject parent/child aggregate and duplicate field/entity source accounting. Requests and proposed transfers cannot commit revisions. Models are metadata; science remains unavailable.

Rust is canonical for mathematics/validation; independent Python and .NET boundary codecs derive exact time and structural semantics from the same files. Browser BigInt preserves exact time and performs display projection only. Semantic equality, not JSON key order/byte identity, defines codec agreement; source/catalog hashes separately establish byte identity.

Implementation detail established by R0 tests: containment source overlap is transitive. Explicit hybrid sources take precedence; automatic candidates sort aggregate first, entity before equivalent field, then stable ID. Each entity/state owns its typed representation descriptor at schema v1; separate persisted representation records are not introduced. Nullable required fields must be present explicitly. World definition and immutable snapshot views are separate typed registry projections. Declared-entry mass sums are codec diagnostics, not physical aggregation, and overflow rejects.

## DEC-05 — evidence and viewer

Generate reference fixtures using independent Python standard-library arithmetic and analytical equations; never import the Rust implementation to generate expected values. Elliptic samples parameterized by eccentric anomaly are analytical reference, not an integration solver. Synthetic solar/composite/context/material data are labeled as such; ecology is a hypothetical descriptor only. No external scientific data downloads.

R0 now includes a loopback, read-only HTML/Canvas fixture inspector using the existing browser and Node installation, with no new frontend framework/GPU requirement. Recorded Rust validation/comparison reports accompany the canonical catalog. R1 live graphics and R2 gravity remain unavailable. Manual visual acceptance must remain NOT RUN until actually inspected; headless adapter tests do not replace it. Docker must execute canonical binaries/codecs directly for any container parity claim. Kubernetes remains blocked/deferred.

Reference generation across Windows/Linux uses explicit f64 tolerances (absolute 1e-12 plus relative 1e-12); integer time and IDs remain exact, and stored canonical file bytes remain identical across execution profiles. This accounts for libm rounding and does not change the legacy scientific reference criteria. The final review handoff records exact commands, source/artifacts and the separate pending manual gates.
