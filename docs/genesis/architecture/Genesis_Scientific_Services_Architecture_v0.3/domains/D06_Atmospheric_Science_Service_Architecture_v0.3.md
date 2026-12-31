# Atmospheric Science Service
**Domain:** D06 | **Version:** 0.3 | **Date:** 31 December 2026 | **Status:** proposed, not implemented or approved solver

Shared contracts, evidence, runtime and deployment conventions: [Domain catalogue](../05_Genesis_Scientific_Domain_Service_Architectures_v0.3.md), [Umbrella](../01_Genesis_Umbrella_Scientific_Service_Architecture_v0.3.md), [Calculation Service](../03_Genesis_Scientific_Calculation_Service_Architecture_v0.3.md), [Simulation Service](../04_Genesis_Scientific_Simulation_Service_Architecture_v0.3.md), [Stage plan](../06_Genesis_Science_Stagewise_Development_Plan_v0.2.md).

**Mission.** Evolve gas inventory, pressure, composition, thermal state and selected loss/gain pathways; climate and chemistry coupled through typed exchanges. Initial thin/hydrostatic or bounded aggregate model; no full weather prediction, fluid dynamics or universal escape law.

**Components.** Gas species/phase inventory adapter; hydrostatic and equation-of-state models; pressure/profile evaluator; source/sink ledger; escape model selector; outgassing, precipitation/chemistry exchange proposals; regime/validity checks.

**State and dependencies.** Species masses or mole amounts, mixture basis, temperature, altitude/geometry, planetary gravity and mass, atmospheric reservoirs, incoming radiation (bolometric and XUV), stellar forcing, volcanic sources and surface exchanges. D03/D05/D07/D08/D09/D10 provide input. Output partial pressure/composition, atmospheric mass/thermal state and transfer/loss budgets. Missing composition/temperature ≠ zero.

**Candidate mathematics.** PV=nRT for ideal-gas regime; dP/dz=−ρg hydrostatic; p_surface≈M_atm g/(4πR²) for thin spherical atmosphere, roughly constant g. Species mass change = inflows−outflows+net reaction terms; do not count species conversion as external mass loss. Escape model depends on thermal/photoevaporation, diffusion or other regimes; energy-limited approximation requires XUV flux, mass/radius, efficiency, applicability and gravitational binding correction ([escape literature](https://doi.org/10.3847/1538-4357/ac4f45)). Do not infer universal magnetic protection or use Earth atmospheric constants for unknown mixtures.

**Direct vs simulation.** Direct: bounded pressure/density/partial-pressure calculations when input complete and regime supported. Simulation: inventory evolution, selected outgassing/escape and climate/chemical exchanges, event thresholds and validity. Use shape/geometry appropriate to model; preserve closed elemental balances.

**Stages and proof.** R0 general gas/species/phase units descriptors. R6 simple pressure/inventory and reference limiting cases, no negative mass, valid thin/ideal range. R7 selected escape, chemistry/outgassing and conservation with explicit external sinks; convergence/coupling, uncertainty. R8 atmospheric persistence score input only.
