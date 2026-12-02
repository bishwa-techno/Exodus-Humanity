# Exoplanet: Genesis — Mode A product baseline
Version 1.0 | 1 December 2026 | Concept discovery complete enough for feasibility work

## Product identity
Interactive scientific sandbox for mobile/tablet, aimed at a potentially niche science-minded audience. Create a stellar system, select a planet, observe formation and long-term evolution, intervene through god-mode powers, anticipate consequences, discover and compare outcomes. No conventional victory condition required. Scientific causality and visually meaningful graphics are central. Mode B (environmental, biological and civilization intervention) and Mode C (short challenges) are separate concepts, not bundled modes.

## Player powers
User-defined core powers: deflect an asteroid; alter a planet or satellite trajectory toward a possible encounter; remove a celestial object; create a comet with position/distance and velocity parameters. Outcomes are calculated, not guaranteed. Proposed additions: change axial tilt or rotation, introduce volatile-rich material, trigger flares or volcanism, alter internal heat. Direct atmospheric edits and stellar mass changes are optional/deferred. Reuse underlying models instead of building a simulator per power. No artificial mana/cooldowns proposed; physical parameter and compute limits necessary.

## Scientific scope
One stellar system and one detailed target planet per timeline as working boundary. Other bodies have simplified properties and orbital effects. Model stellar evolution, orbital interactions, planet mass/radius/gravity/rotation, internal heat, geology/outgassing, atmosphere/escape, climate, water/ice, magnetic effects and selected geochemistry. Prefer analytical equations, empirical relationships, coupled aggregate models and selective coarse spatial models. No research-grade fluid dynamics, plate tectonics, organism genetics, population/ecosystem or civilization simulation in Mode A.

Astrobiology assesses potential niches, solvents, elements, redox energy, metabolic pathways, adaptation archetypes and evolutionary opportunities. Distinguish known biology, extrapolation and hypothetical biochemistry. CO2 is not a fuel by itself; reduced reactants and sustained energy gradients matter. No reliable scientific probability of abiogenesis is implied. Magnetic fields and giant planets have context-dependent effects, not universal protective bonuses. Hypothetical life visuals must be labeled.

## Time and events
Provisional default long-term step 100,000 years; adaptive range proposed 1,000–10 million years for normal evolution, shorter event recovery as needed. Separate orbital and visual clocks. Natural, player-induced and emergent events use common handlers. Schedule events in physical time, interrupt steps at event boundaries, aggregate minor impacts and resolve significant encounters. Hybrid analytical/secular propagation and bounded numerical encounter integration are candidates; arbitrary chaotic billion-year trajectories cannot be guaranteed. Validate timestep convergence and event sampling independence from timestep.

## Assessment
Multidimensional scorecard, not Earth-likeness or a single universal winner. Physical/orbital stability, atmospheric persistence, geology, water, climate, biochemical and ecological potential, evolutionary opportunity, resilience, human compatibility, rarity and discoveries. Scores are game-model indices, not validated probabilities. Rarity relative to modeled reference population. Proposed discovery atlas and history/visual comparisons.

## Agreed timeline rules
Maximum six timelines per experiment including original; one active simulation at a time; inactive timelines do not evolve. Branch from checkpoints, share pre-branch history, allow nested branches within cap and deletion; no merging. Compare saved states at comparable ages. Controlled experiments preserve applicable random streams without forcing identical outcomes; alternative history can use a new stream. Six evolved futures still cost six sets of calculations, even if peak processing is bounded.

## Latest technical direction
Server-authoritative scientific simulation; local application focuses on rendering, animation, interaction and lightweight previews. User prefers Rust/WebGPU and has prior Python/Ursina and React/WebGPU POCs. Godot excluded by user preference; Unity possible for future PC/Xbox/PlayStation. React Native remains mobile UI candidate; browser React and Rust/wgpu/WASM candidates. Server-side Rust, Python scientific reference tooling, API/worker/database architecture and on-demand execution are proposals. No server-rendered video required. Offline viewing cached data possible; authoritative evolution would need connectivity under this architecture.

## Provisional limits and targets (not validated)
One star, up to eight major planets, 16 explicit satellites, 32 minor objects, roughly 64 bodies total, one detailed encounter at a time; up to 10 Gyr subject to stellar lifetime; 50–150 evolving global variables, up to ~1,000 regional cells, 8–12 gas species, 10–20 pathways/archetypes, 500–1,000 checkpoints per timeline. Sustained 30 FPS midrange mobile, up to 60 FPS high-end; local response <200 ms; full aggregate 5 Gyr evolution ideally <10 seconds excluding detailed encounters; memory target <500 MB client. These are hypotheses for benchmarking, not requirements or demonstrated performance.

## Status
Concept direction agreed; exact model equations, scoring weights, platform integration, costs, supported devices, numerical caps and production architecture remain open. No production implementation or benchmark has been performed in this discussion. Next: 03_Genesis_Architecture_Kickoff.md.
