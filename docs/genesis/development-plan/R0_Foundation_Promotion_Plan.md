# Genesis foundation promotion plan — R0-R review proposal

31 December 2026. **Proposed; no migration or production implementation authorized.** Approval requires the R0-R technical gates, actual manual V01–V07 evidence, and Ari/user acceptance. This plan does not call the prototype production ready.

## Actual starting inventory

The repository currently has only placeholder README files in root `src/` and `tests/`. There is no root Rust production workspace. The experimental Rust package is the standalone `genesis-foundation` crate in `prototypes/science-platform/foundation/`, with its own pinned Cargo.lock; the older `genesis-science-smoke` and .NET host remain distinct legacy feasibility projects. The lifecycle/suite registry lives under `scripts/feasibility/science/` and the stage manifest under `prototypes/science-platform/manifest.json`.

| Component today | Disposition | Proposed destination after separate approval |
|---|---|---|
| Verified finite quantities, dimensions, vectors, positions and scientific time | Promote/refine after API review | `src/foundation/math/`, package `genesis-science-math` |
| Wire DTOs, immutable IDs/snapshot references, structural schema and Rust semantic validation | Promote/refine; separate wire from verified types | `src/foundation/contracts/`, package `genesis-science-contracts` |
| Fixture registry and v2 effect/coverage accounting | Refine into caller-supplied immutable context preparation; retain fixture limits only in tests | `src/foundation/context/`, package `genesis-science-context` |
| Python/.NET independent structural readers and strict-schema generation | Engineering boundary/verification tools; not competing scientific validators | `tools/science-test-bench/codecs/` and schema tooling |
| Independent analytical reference generator, negative corpus and synthetic data | Retain as versioned engineering oracles | `tests/reference/`, `tests/contracts/`, `tests/fixtures/` |
| Read-only Canvas inspector and recorded-report adapter | Retain/evolve under separately approved R1 | `tools/science-test-bench/viewer/` |
| Lifecycle, manifests, source/artifact receipts, exports and recovery tests | Retain as engineering harness; migrate registrations deliberately | Existing scripts first; later reviewed tooling configuration |
| Legacy orbit worker/.NET smoke host/platform proofs | Historical prototypes with regression references | Keep original `prototypes/platform-feasibility/` paths |
| Calculation/Simulation/Umbrella services and scientific domains | Deferred; no empty service scaffolding now | Future logical `src/services/` boundaries only after prompts |

The suggested paths are a proposal, not files created by R0-R. Do not copy legacy physics into a production-intended service or move the entire repository.

## Dependency and ownership boundaries

```mermaid
flowchart TD
    M[Scientific math and verified time] --> C[Wire contracts and canonical validation]
    M --> X[Immutable context and per-effect accounting]
    C --> X
    C --> A[Recorded fixture/report adapter]
    X --> A
    A --> V[Engineering viewer / future R1 bench]
    C --> T[Independent Python/.NET boundary tests]
    M --> K[Future approved domain kernels]
    X --> K
    K --> F[Future Calculation lane]
    K --> S[Future Simulation lane]
```

Math owns invariants and verified-domain construction, with no renderer, JSON-schema interpreter, world registry, network or game policy dependency. Contracts own untrusted DTOs and explicit fallible conversion/validation; context depends on those contracts and math. The viewer consumes versioned validated/recorded data and performs display projection/playback only. Python/.NET transport readers report scientific NOT_EVALUATED; Rust alone determines scientific data admissibility. Model validation remains separate from contract validity.

The future Calculation lane remains bounded/read-only and LLM independent. The future Simulation lane owns scenario clocks, accepted revisions, event ordering and publication. Shared kernels are local library calls; logical boundaries do not mandate network deployments or one service per domain. No RPC/MCP per numerical step. Game timeline caps and persistent Exodus behavior do not belong in generic math/context primitives.

## Proposed migration order and gates

Final-correction prerequisite: [R0-R final correction and verification](handoffs/R0_R_Final_Correction_and_Verification_2026-12-31.md) records the missing-contributor panic regression, total supplied-reference membership policy, checked lookup audit, exact corrected-source qualification and separate manual/Ari acceptance. Those gates must close before any promotion prompt. Historical visual viewing is not blanket manual sign-off, and recorded graphics do not validate a live integrator. The same handoff proposes R1–R4 graphical/quantitative requirements for review; it authorizes no migration or later-stage implementation.

1. **Close R0-R acceptance.** Review findings, before/after corpus, private/verified type APIs, precision policy and v2 compatibility. Obtain actual manual evidence and Ari/user approval. Capture the current dirty source; after an authorized commit, rerun doctor/sync and complete WSL/Docker suites on that exact HEAD.
2. **Introduce a small root Cargo workspace in a dedicated promotion prompt.** Reserve only the approved foundation packages; do not create twelve service projects. Choose package names/API ownership and license policy explicitly. Preserve pinned dependencies and reproducible offline builds.
3. **Promote math/time first.** Keep known error vocabulary and semantic compile-fail tests. Convert old public-field call sites to fallible constructors/accessors; retain DTO-to-domain rejection tests. Prove exact time endpoints, frame boundaries, dimensional bounds and supported precision ranges unchanged.
4. **Promote contracts/validation and context next.** Specify the production-intended envelope separately from fixture harness metadata (`expected_error` must not become a production request capability). Preserve v1 fixture history; support v2 effect-accounting descriptors explicitly. Define immutable scoped references and publication ownership; do not introduce a state store or science executor here.
5. **Move engineering fixtures/tools with forwarding compatibility.** Preserve originals or immutable versioned copies, hashes and derivations. Update import/build/CLI registrations atomically, keep documented compatibility commands during transition, and prove old/new adapters against the same corpus. Do not duplicate independent scientific truth in several languages.
6. **Qualify the moved layout.** Update declared managed roots/extensions, source-policy safety guards, build inputs/outputs, container staging, schema paths, tool invocations, export quotas and test identities. Source transport currently permits only approved scripts/prototype roots; expanding it to `src/`, `tools/`, `tests/` is an explicit reviewed safety change. Use a fresh identified checkout, preserve native edits, and never reset/clean to force sync.
7. **Deprecate wrappers only after demonstrated parity and review.** Keep historical evidence tied to its original source/commit. Package/API migrations and wire migrations have separate version records; do not relabel pre-commit or pre-migration evidence as new qualification.

## Actual dependency inventory and decisions

| Dependency/tool | Current role | Promotion decision |
|---|---|---|
| Rust 1.91.1 | Canonical library/CLI and tests | Reuse pin until separately reviewed upgrade |
| serde 1.0.228, serde_json 1.0.145 | Existing MIT/Apache-2.0 codec dependencies | Keep lockfile; cached `float_roundtrip` feature adds no dependencies and protects f64 decoding |
| Rust/Python/.NET local schema interpreters | Restricted generated-schema subset | Retain only if full corpus/regeneration continues to match; unknown features fail closed; evaluate future generator maintenance separately |
| Python 3.12 WSL / existing Windows Python | Independent references and orchestration | Stdlib for new wire/corpus work; existing scientific venv remains legacy/reference tooling |
| .NET SDK 10.0.401 / net10 runtime | Independent transport reader; existing legacy host | No new NuGet dependency; SDK is build-only, not required in runtime image |
| Existing Windows Node and Chrome | Adapter tests and real headless UI smoke | Engineering tools, not production client/runtime commitment |
| Existing Docker runtime image and WSL | Local qualification | Preserve limits, non-root/read-only/loopback/ownership; no cloud/scaling claim |

Do not assign a repository-wide license by implication; review licensing before publishing promoted packages. The current schema generator parses controlled Rust declarations and explicit enum shapes; broader type-language support must be tested or replaced under review, not silently accepted by interpreters. Full transport equality is distinct from scientific tolerances: strings/integers/null exact, f64 transport policy documented separately. Diagnostic declared-entry sums are not physical aggregates.

## Compatibility, risks and deferred decisions

- **Wire v1:** preserve S01–S08 and old evidence. Structural type/required/null/finite/ID enforcement is a documented bug fix; negative semantic trial data remains structurally decodable. Unsupported epochs can decode as DTOs but cannot become verified mathematical time.
- **Wire v2:** separate effect-accounting fixture extension. Explicit contribution/entity/representation/model/effect/coverage/role keys; no implicit gravity mapping of historical fields. The uniform region policy and fixture registry are deliberately limited, not a global field discovery engine.
- **Rust API:** private verified types and read-only accessors intentionally replace public mutable mathematical state. No stable production ABI is promised by the unpublished prototype. Downstream changes require compile-time and behavioral evidence.
- **Precision:** f64 representation is not scientific accuracy. Extremely small/large or resolution-limited transfers may be rejected E_PRECISION; no tolerance can authorize overdraft or invisible conservation loss. R2 must approve model-specific error/work budgets.
- **Status/authority:** harness PASS, structural validity and canonical scientific admissibility remain separate. Only future approved publication logic can accept a state revision; no codec/fixture report commits state.
- **Evidence:** preserve source bytes, exact commit, input/report/schema/artifact hashes and direct/delegated scope. Commit/line-ending changes require explicit requalification, not hash normalization.
- **Manual/UI:** headless screenshots do not prove target-user interaction, resize or console acceptance. R0-R remains conditional until those results arrive.

R1 may evolve the approved engineering adapter/viewer into the Rust/WebGPU-ready graphics/animation bench after its prompt. R2 may implement the first production-intended calculation slice only after model/accuracy/work criteria approval. Actual Calculation/Simulation Services, domain solvers, persistent state, agent/MCP, Kubernetes scale, cloud deployment and the game client remain deferred.
