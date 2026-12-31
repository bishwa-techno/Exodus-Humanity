# Stellar Evolution and Irradiation Service
**Domain:** D03 | **Version:** 0.3 | **Date:** 31 December 2026 | **Status:** proposed, not implemented or approved solver

Shared contracts, evidence, runtime and deployment conventions: [Domain catalogue](../05_Genesis_Scientific_Domain_Service_Architectures_v0.3.md), [Umbrella](../01_Genesis_Umbrella_Scientific_Service_Architecture_v0.3.md), [Calculation Service](../03_Genesis_Scientific_Calculation_Service_Architecture_v0.3.md), [Simulation Service](../04_Genesis_Scientific_Simulation_Service_Architecture_v0.3.md), [Stage plan](../06_Genesis_Science_Stagewise_Development_Plan_v0.2.md).

**Mission.** Predict stellar properties and radiative forcing over age, within a defined stellar class/model. Start from formed star; separate star formation D04. Provide thermal bolometric and, when model supported, high-energy XUV histories. No full stellar structure solver at runtime.

**Components.** Stellar identity and composition adapter; evolutionary track catalog/provenance; bounded interpolation; luminosity/flux evaluator; stellar life-stage/validity event; activity/XUV model (conditional later). Distinct bolometric and XUV forcing, stellar wind separate. Flux model covers geometry and other stars if supported.

**State and dependencies.** Stellar initial mass/composition/age, applicable track and parameter range, radius, effective temperature, luminosity, activity/rotation parameters when available. D01 supplies orbital separation or averaged insolation; D06/D07 consume radiation and escape forcing, D09 consumes wind inputs. Do not treat mass-luminosity relation or stellar output as valid for all stages.

**Candidate mathematics.** L=4πR²σT_eff⁴ for effective temperature/stellar surface; isotropic unattenuated flux F=L/(4πr²). Evolving stellar properties via scientifically sourced tracks indexed by initial parameters and age; interpolate only inside validated grid, do not extrapolate endpoints. MESA is an established 1D stellar evolution code ([documentation](https://docs.mesastar.org/en/latest/index.html)); assess reference tracks, licenses and coverage. VPLanet has stellar forcing/evolution modules for comparison ([paper](https://arxiv.org/abs/1905.06367)).

**Direct vs simulation.** Direct: flux or track property at requested age and distance. Simulation: age progression, track transitions, time-dependent forcing, event/invalidity at model boundary. Slow track lookup can be cached by versioned parameters/time coverage.

**Stages and proof.** R0 descriptor and SI quantity provisions. R6 limited supported track set and independent table knots/midpoint/flux inverse-square tests; no extrapolation, phase transitions beyond range explicit. R7 richer spectral/activity/XUV forcing only independently validated. Do not claim flare prediction or arbitrary stellar evolution/explosion.
