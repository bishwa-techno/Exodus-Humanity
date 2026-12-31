# Geophysics and Geology Service
**Domain:** D05 | **Version:** 0.3 | **Date:** 31 December 2026 | **Status:** proposed, not implemented or approved solver

Shared contracts, evidence, runtime and deployment conventions: [Domain catalogue](../05_Genesis_Scientific_Domain_Service_Architectures_v0.3.md), [Umbrella](../01_Genesis_Umbrella_Scientific_Service_Architecture_v0.3.md), [Calculation Service](../03_Genesis_Scientific_Calculation_Service_Architecture_v0.3.md), [Simulation Service](../04_Genesis_Scientific_Simulation_Service_Architecture_v0.3.md), [Stage plan](../06_Genesis_Science_Stagewise_Development_Plan_v0.2.md).

**Mission.** Model planetary bulk and layered structure, internal heat, radiogenic decay, cooling, selected outgassing and material changes. Surface/geological regions are coarse scientific partitions; full plate tectonics, realistic continents and detailed mantle fluid simulation deferred.

**Components.** Bulk physical/inventory adapter; core/mantle/crust layered model; thermal reservoir balances; radiogenic/tidal heating and parameterized heat loss; material phase/fraction and outgassing models; region/event proposals; boundary exchange ledger.

**State and dependencies.** Bulk mass/radius/geometry, elemental/species inventory with non-overlapping layer volumes, heat capacity/density and initial temperatures, radioactive abundances, spin/orbit/tidal forcing, surface thermal boundary. Inputs from D01/D02/D03/D07. Outputs: layer temperatures, heat flux, outgassing/material transfer, candidate surface conditions and core dynamo-relevant quantities to D06/D08/D09/D10. No independent duplicate of planet mass.

**Candidate mathematics.** Spherical exterior surface gravity g=GM/R² in supported regime. Layer reservoir effective energy C_m dT_m/dt=H_radio+H_core+H_tide−Q_out, with heat capacity J/K and powers W. H_radio(t)=Σᵢ Hᵢ₀ exp(−λᵢt). Parameterized convection/phase transitions need model coefficients, conservation and valid rock/composition ranges. Research uses parameterized mantle/core heat balances as a cheaper alternative to resolved convection ([thermal evolution study](https://doi.org/10.1029/2005JE002429)). No claim this simplified balance alone predicts plate tectonics or magnetic field.

**Direct vs simulation.** Direct: supported g, bulk density or simple thermal/phase quantity. Simulation: advance layered model with time-dependent heat sources/boundaries; report heat and material flux, outgassing. Couple at event boundaries following impact or geology. Use energy accounting and robust bounds.

**Stages and proof.** R6 bulk geometry/gravity/interior input metadata; R7 limited layered heat evolution, radiogenic exponential benchmark, no-source cooling/energy balance, model validity and parameter sensitivity; selected outgassing linked to atmosphere only after validated coefficients. R8 long-term assessment. Detailed tectonics/geological morphology later.
