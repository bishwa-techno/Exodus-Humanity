# Climate Science Service
**Domain:** D07 | **Version:** 0.3 | **Date:** 31 December 2026 | **Status:** proposed, not implemented or approved solver

Shared contracts, evidence, runtime and deployment conventions: [Domain catalogue](../05_Genesis_Scientific_Domain_Service_Architectures_v0.3.md), [Umbrella](../01_Genesis_Umbrella_Scientific_Service_Architecture_v0.3.md), [Calculation Service](../03_Genesis_Scientific_Calculation_Service_Architecture_v0.3.md), [Simulation Service](../04_Genesis_Scientific_Simulation_Service_Architecture_v0.3.md), [Stage plan](../06_Genesis_Science_Stagewise_Development_Plan_v0.2.md).

**Mission.** Evaluate energy balance and coarse climate zones over time, coupled to irradiation, atmosphere, surface and volatile reservoirs. Prefer 0D then optional zonal/region reduced order. No weather/GCM-level guarantee or global uniform Earth-like climate assumption.

**Components.** Insolation estimator, albedo/radiative balance, parameterized outgoing radiation, regional heat reservoirs/transport, surface/ice feedback, climate boundary/validity and exchange proposals. Climate model must distinguish equilibrium radiative temperature from actual surface temperature.

**State and dependencies.** D01/D03 orbital forcing and stellar spectrum/flux; D06 composition/pressure; D08 water/ice/surface inventory, heat capacity/albedo; D05 internal flux; geometry/tilt/rotation when model supported. Temperature regions and thermal capacity, energy transport and forcing history. Outputs: surface temperature/energy flux, phase/environment context and climate trajectory. D08/D10/D11 consume results; feedback routes back through accepted coupling plan.

**Candidate mathematics.** Isotropic F=L/(4πr²); for ideal planet with globally uniform redistribution, unit effective thermal emissivity, no greenhouse and negligible internal heat, T_eq=[L(1−A)/(16πσr²)]^(1/4). Reduced energy balance per region C dT/dt = absorbed−outgoing+net heat convergence (C J m⁻² K⁻¹, flux W m⁻²). Use approved albedo/OLR function rather than arbitrary fixed greenhouse bonus. For six zones, transport exchanges cancel in total area-weighted budget where applicable. [Climlab EBM documentation](https://climlab.readthedocs.io/en/stable/api/climlab.model.ebm.html) provides a reference class, not runtime adoption. Thresholds/phase feedback must be tested, not extrapolated to arbitrary non-Earth atmospheres.

**Direct vs simulation.** Direct: idealized flux/equilibrium estimate or single-region balance when supported. Simulation: thermal time evolution, regional transport and coupled albedo/phase/atmospheric feedback, adaptive aggregate intervals with event boundaries. Explicit unsupported high-resolution extreme climate.

**Stages and proof.** R6 0D energy balance, analytic equilibrium and approach, zero/changed forcing, limits/coupled inventory. Optional coarse latitude zones (six is candidate, not final; distinguish geographic regions from latitudinal zones), R7 richer feedback and convergence, validated reference. R8 climate stability/resilience metrics.
