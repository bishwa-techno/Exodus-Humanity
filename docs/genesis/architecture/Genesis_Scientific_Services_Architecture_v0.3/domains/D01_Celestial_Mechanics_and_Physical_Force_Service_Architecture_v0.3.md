# Celestial Mechanics and Physical Force Service
**Domain:** D01 | **Version:** 0.3 | **Date:** 31 December 2026 | **Status:** proposed, not implemented or approved solver

Shared contracts, evidence, runtime and deployment conventions: [Domain catalogue](../05_Genesis_Scientific_Domain_Service_Architectures_v0.3.md), [Umbrella](../01_Genesis_Umbrella_Scientific_Service_Architecture_v0.3.md), [Calculation Service](../03_Genesis_Scientific_Calculation_Service_Architecture_v0.3.md), [Simulation Service](../04_Genesis_Scientific_Simulation_Service_Architecture_v0.3.md), [Stage plan](../06_Genesis_Science_Stagewise_Development_Plan_v0.2.md).

**Mission.** Provide scientifically bounded gravitational acceleration, state propagation, encounter candidates and orbital evolution. Treat position/velocity/time/frames explicitly; external forces depend on regime. Initial Newtonian nonrelativistic approximation, vacuum where approved.

**Components**
- Body/context adapter: identified mass, geometry, position, velocity, reference time/frame; active sources vs prescribed background/aggregate; source coverage.
- Force model selector: gravity initially; later fluid drag/buoyancy or other terms only with validated environment and regime.
- Propagator: analytical two-body paths where supported; bounded numerical integration and adaptive/event-aware controls.
- Event candidate detector: continuous/swept encounter tests and localization; impact outcome delegated D02.
- Diagnostics: local/global error where supported, validity, applicable conservation (energy, linear/angular momentum), compute counts.

**Scientific state and inputs.** Body IDs, masses, geometric sizes, inertial states, model/version, horizon, explicit/auto/hybrid environment, field/source provenance. Derived orbital elements or acceleration are model outputs, not conflicting editable state. Outputs include ordered trajectory segment, updated state proposal, valid-until and event candidate. Future prescribed ephemerides must state valid interval/error. Planet aggregate mass cannot coexist with the same component masses in a force sum.

**Candidate mathematics.** Newtonian point mass acceleration aᵢ = G Σⱼ≠ᵢ mⱼ (rⱼ−rᵢ)/||rⱼ−rᵢ||³. Integrated dr/dt=v, dv/dt=a. Two-body analytic/Kepler reference; compare symplectic or adaptive methods as justified. Direct all-pairs O(n²) per force evaluation; candidate test particles, active subsets and hierarchical approximations only within bounded omission error and encounter risk. Avoid singularity shortcuts/force softening unless explicitly approved, and unsupported relativistic/extended-body regimes must be labelled.

**Direct vs simulation.** Direct: immediate acceleration/short trajectory, no commits. Simulation: propagate active and prescribed background models over accepted windows, stop at event, update context as needed. Never treat all object regions as gravitating bodies; no network or LLM per substep.

**Stages and proof.** R0 typed body/trajectory/field and independent analytic fixtures. R1 recorded playback. R2 circular/elliptical cases, analytic checks, convergence, units/frame/finite and latency. R3 small mutual N-body, perturbations, frame/translation tests, independent numerical reference, valid horizon and cumulative omitted effect. R4 crossing, near miss, grazing, high-speed event localization and intervention accounting. R5 scenario continuity. Long chaotic trajectories cannot be promised. Reference candidates: existing 01B Rust orbit fixture (legacy, not sole oracle), analytical two-body equations, independently vetted Python numerical reference and VPLanet where compatible ([paper](https://arxiv.org/abs/1905.06367)).
