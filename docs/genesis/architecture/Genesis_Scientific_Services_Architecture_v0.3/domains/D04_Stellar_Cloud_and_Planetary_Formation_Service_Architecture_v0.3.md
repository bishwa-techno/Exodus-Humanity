# Stellar Cloud and Planetary Formation Service
**Domain:** D04 | **Version:** 0.3 | **Date:** 31 December 2026 | **Status:** proposed, not implemented or approved solver

Shared contracts, evidence, runtime and deployment conventions: [Domain catalogue](../05_Genesis_Scientific_Domain_Service_Architectures_v0.3.md), [Umbrella](../01_Genesis_Umbrella_Scientific_Service_Architecture_v0.3.md), [Calculation Service](../03_Genesis_Scientific_Calculation_Service_Architecture_v0.3.md), [Simulation Service](../04_Genesis_Scientific_Simulation_Service_Architecture_v0.3.md), [Stage plan](../06_Genesis_Science_Stagewise_Development_Plan_v0.2.md).

**Mission.** Optional later exploratory generation/evolution of a molecular cloud/protoplanetary disk, not required prior to formed-system Genesis. Model mass/material distribution and angular momentum under explicit approximations. Exact formation history, planet count and future orbits are not known from bulk nebular inputs alone.

**Components.** Cloud/system representation; gravitational instability/collapse estimate; disk radial-zone reservoir; accretion/fragmentation and migration parameterization; seeded stochastic sampling; event-based handoff to D01–D03; inventory validation. Distinguish generator sampling from scientific prediction.

**State and dependencies.** Cloud density/temperature/composition, pressure/support, rotation/magnetic/turbulent assumptions; disk gas/solid inventory, radial zones, age, angular momentum; emerging clump/planet parameters. D02 collision models may be used only within their own validity. D03 stellar track begins after supported formation boundary; D01 receives initial state. Output seed, assumptions, formation estimates and plausible candidate systems, not guaranteed worlds.

**Candidate mathematics.** Ideal Jeans length λ_J=c_s√(π/(Gρ)); uniform pressureless free-fall time t_ff=√(3π/(32Gρ)). These do not account for real turbulence, magnetism, pressure gradients or rotation. Disk accretion, radial transport and statistical fragmentation require model-specific rate laws and evidence; do not simulate every dust particle. NASA describes dust growth and accretion pathways, with alternative disk instability concepts ([formation overview](https://science.nasa.gov/exoplanets/how-do-planets-form/)); [Jeans instability lecture](https://physics.drexel.edu/~steve/Courses/Physics-431/jeans_instability.pdf) provides theoretical context.

**Direct vs simulation.** Candidate direct instability/time estimate; simulation reservoir/formation model with event and seeded histories. Entire formation high-fidelity fluid/MHD is deferred. Keep output uncertainty and material conservation; no prediction of exact star/planet count from a few cloud variables.

**Stages and proof.** R0 composite system/field descriptors only if required by fixture; not an R0 solver. Later approved separate feasibility: uniform limiting cases, parameter provenance, mass/angular-momentum budgets with external sinks, seed replay and plausible ranges against independent data; no promotion to core R6 without review. Initial Genesis uses formed system.
