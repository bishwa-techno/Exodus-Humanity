# Geochemistry and Scientific Thermodynamics Service
**Domain:** D10 | **Version:** 0.3 | **Date:** 31 December 2026 | **Status:** proposed, not implemented or approved solver

Shared contracts, evidence, runtime and deployment conventions: [Domain catalogue](../05_Genesis_Scientific_Domain_Service_Architectures_v0.3.md), [Umbrella](../01_Genesis_Umbrella_Scientific_Service_Architecture_v0.3.md), [Calculation Service](../03_Genesis_Scientific_Calculation_Service_Architecture_v0.3.md), [Simulation Service](../04_Genesis_Scientific_Simulation_Service_Architecture_v0.3.md), [Stage plan](../06_Genesis_Science_Stagewise_Development_Plan_v0.2.md).

**Mission.** Model selected equilibrium and kinetic reactions, phase/species inventories and accessible reaction energy. Provide chemical state and evidence-qualified opportunities to D11. Not a universal chemistry engine or molecular simulation.

**Components.** Species/element catalog and stoichiometry; thermodynamic datasets/version/units; equilibrium/speciation solver for approved subset; kinetics/rate models; gas-water/mineral exchange; elemental/charge balance; reaction energy and flux descriptors; diagnostics.

**State and dependencies.** Species IDs, elemental totals and charge, activities or appropriate concentration/standard state, phase/solvent, T/P, material inventories and boundaries. D05 supplies minerals/outgassing; D06/D08 fluids/gas; D07 climate. Outputs: species/phase changes, mineral precipitation/dissolution, gas exchanges, reaction energy/availability and provenance. Never apply aqueous equilibrium constants uncritically in liquid hydrocarbon/ammonia. Chemistry data availability bounds what can be modeled.

**Candidate mathematics.** For reaction Σν_i species_i=0, mass action K=Π a_i^ν_i; reaction quotient Q uses activities. ΔG=ΔG°+RT ln Q, standard state consistent; negative ΔG indicates thermodynamic favorability, not kinetic feasibility or biological viability. Example first-order decay dc/dt=−kc, c=c₀e^(−kt) for supported constant k regime. Reaction ledger must preserve elements/charge; energy and flux coupled when supported. [USGS PHREEQC](https://data.usgs.gov/modelcatalog/model/bfe7c962-f093-4130-b6bc-93f398cda76c) is a reference candidate for aqueous chemistry, not approved exotic solvent engine.

**Direct vs simulation.** Direct: bounded reaction energy, transfer/phase or small equilibrium calculation. Simulation: evolve selected reaction network with timescale, limits, sources/sinks and coupling; use stability/convergence and conservative nonnegative inventories. Detailed thermochemical investigations can be jobs rather than direct.

**Stages and proof.** R0 generic species/material/phase descriptors and evidence classes. R7 selected supported equilibrium/kinetic reactions, simple analytic kinetics/element balance and independent tool reference, valid range/unknown dataset refusal. R8 candidate metabolic energy/chemistry analysis. Larger networks and hypothetical solvents need separate dataset/model review.
