# Magnetosphere and Stellar-Wind Service
**Domain:** D09 | **Version:** 0.3 | **Date:** 31 December 2026 | **Status:** proposed, not implemented or approved solver

Shared contracts, evidence, runtime and deployment conventions: [Domain catalogue](../05_Genesis_Scientific_Domain_Service_Architectures_v0.3.md), [Umbrella](../01_Genesis_Umbrella_Scientific_Service_Architecture_v0.3.md), [Calculation Service](../03_Genesis_Scientific_Calculation_Service_Architecture_v0.3.md), [Simulation Service](../04_Genesis_Scientific_Simulation_Service_Architecture_v0.3.md), [Stage plan](../06_Genesis_Science_Stagewise_Development_Plan_v0.2.md).

**Mission.** Estimate magnetic field properties and stellar-wind interaction in defined regimes. Magnetic field effects on atmospheric loss and radiation environment are model-dependent, not a universal protective score. Avoid full magnetohydrodynamic simulation in initial scope.

**Components.** Planet internal dynamo regime selector; candidate scaling law adapter; magnetic field representation (e.g. dipole only when valid); stellar wind/external forcing; conditional magnetopause/shielding/escape coupling; validity/uncertainty descriptors.

**State and dependencies.** Core composition/conductivity/convective heat flux and geometry from D05, rotation from D01, stellar wind/activity/XUV from D03, atmospheric context D06. Output field magnitude/orientation/coverage, candidate interaction regime, assumptions and uncertainty; D06/D11 consume justified exposure estimates only. No infer field from mass/rotation alone.

**Candidate mathematics.** Dipolar field outside source falls as r⁻³ for idealized dipole; pressure-balance estimates compare magnetic pressure B²/(2μ₀) with external plasma/wind pressures in supported regimes. Scaling laws for convective dynamos depend on heat flux, core structure and regime; see [terrestrial exoplanet dynamo study](https://doi.org/10.1029/2020JE006739). No universal relation between a magnetic field and retention of atmosphere.

**Direct vs simulation.** Direct: field magnitude or idealized interaction quantity for supplied model. Simulation: track changes in interior/wind/rotation, selectively couple to supported escape/radiation model. Do not claim detailed plasma trajectories.

**Stages and proof.** R0 field metadata; R7 conditional model/parameter selection, dipole distance limiting case, pressure dimension/positive range and unsupported regime tests; independent reference/scaling comparison. R8 evidence-qualified assessment input. Defer if no credible model/parameter evidence.
