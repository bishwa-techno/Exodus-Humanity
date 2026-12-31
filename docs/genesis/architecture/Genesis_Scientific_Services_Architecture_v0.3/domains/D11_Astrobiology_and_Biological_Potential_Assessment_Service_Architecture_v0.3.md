# Astrobiology and Biological Potential Assessment Service
**Domain:** D11 | **Version:** 0.3 | **Date:** 31 December 2026 | **Status:** proposed, not implemented or approved solver

Shared contracts, evidence, runtime and deployment conventions: [Domain catalogue](../05_Genesis_Scientific_Domain_Service_Architectures_v0.3.md), [Umbrella](../01_Genesis_Umbrella_Scientific_Service_Architecture_v0.3.md), [Calculation Service](../03_Genesis_Scientific_Calculation_Service_Architecture_v0.3.md), [Simulation Service](../04_Genesis_Scientific_Simulation_Service_Architecture_v0.3.md), [Stage plan](../06_Genesis_Science_Stagewise_Development_Plan_v0.2.md).

**Mission.** Assess not only Earth-like habitability but the potential suitability of environments for specified biochemical systems, including known anaerobic biology and carefully labelled hypothetical alternative solvents/chemistries. Distinguish environmental suitability, prebiotic/abiogenesis hypotheses, and evolutionary opportunity. Do not infer actual extraterrestrial life or a validated probability of emergence. Low invocation frequency permits higher bounded detail, not unlimited compute. Full organism/genetic/ecosystem evolution remains outside Mode A.

**Components**
- Biochemical profile catalog: solvent/medium phase, solvation and chemical functionality, candidate structural molecules, building materials, metabolic pathways (electron donor/acceptor, photochemistry or other energy), compartments/information replication requirements, environmental constraints and evidence classification.
- Chemical compatibility assessor: use available species, phase, solubility/kinetic/thermodynamic data and chemical accessibility; no assumed Earth-specific oxygen/water requirement for hypothetical profiles.
- Energy opportunity evaluator: reaction free energy, kinetics/flux and sustainable material supply; not all exergonic reactions imply metabolism. Energy gradients must persist and be usable.
- Environmental persistence evaluator: historical compatible interval, radiation/exposures, stability and disruptive/replenishing events; stable does not mean total equilibrium.
- Prebiotic hypothesis assessment: potential chemical/organizational mechanisms, catalytic interfaces, phase cycles, energy and material delivery; proposed triggers are not proven life-creation events.
- Outcome/evidence composer: per-profile criterion statuses, required constraints, unknowns, assumptions, model support, numerical vs scientific uncertainty. Non-compensatory necessary conditions; separate game score/index.

**State and dependencies.** D03 radiation and history, D05 geothermal/mineral context, D06 atmosphere, D07 climate, D08 liquid/phase/material inventories, D09 conditional exposure and D10 thermodynamics/kinetics. Access immutable historical intervals or declare unavailable history, do not infer hypothetical chemistry history. Inputs specify biochemical profile and scientific evidence level; known Earth biology may inform analogues, extrapolation and speculative models separately versioned. Outputs: suitability observations, plausible available pathways, incompatible/unknown missing elements, persistent conditions, limitations and exploratory hypothesis—not a spawned organism or guaranteed probability.

**Mathematical approach.** Thermodynamic reaction free energy and kinetics supplied by D10; evaluate candidate pathway energy flux from reaction rate × usable energy under assumptions, with inventory and replenishment constraints. E.g. acetylene + 3 hydrogen → 2 methane (C₂H₂+3H₂→2CH₄) discussed as theoretical Titan energy opportunity ([NASA research summary](https://astrobiology.nasa.gov/nai/annual-reports/2011/jpl-titan/task-352-energetics-of-titan-life/)); this is not verified life. Titan has liquid methane/ethane ([NASA Titan facts](https://science.nasa.gov/saturn/moons/titan/facts/)); methane's solvent limitations and low-temperature rates are major uncertainties ([alternative solvents review](https://pubmed.ncbi.nlm.nih.gov/39623882/)). Anaerobic respiration is observed ([OpenStax](https://openstax.org/books/biology-2e/pages/7-5-metabolism-without-oxygen)). Solvent availability alone is not biochemical compatibility; replication/compartment mechanisms may be unknown. Do not turn lack of evidence into probability zero or high-confidence success.

**Fidelity / trigger policy.**
| Level | Candidate analysis | Stage |
|---|---|---|
| F0 | Basic environmental and composition screening | R8 |
| F1 | Multiple biochemical compatibility profiles, evidence/unknowns | R8 |
| F2 | Supported candidate metabolic thermodynamics and resource supply | R8 conditional, D10 evidence |
| F3 | Selected reaction kinetics/networks and historical persistence, bounded deeper investigation | R8 incremental or later approved slice |
| F4 | Exploratory prebiotic/abiogenesis models | Later, explicitly hypothetical |
| F5 | Population, adaptation, ecology | D12 later |

Use event-driven or on-demand investigation: formation of compatible liquid reservoir, chemistry change, stellar/climate disruption, relevant history window or player request. Agent may propose a bounded investigation later, not fabricate reaction pathways or state. No invocation at orbital substeps. Richer analysis generally goes to Simulation Service; fast direct screening only if bounded supported capability. Cache results by profile/version, environmental dependencies and evaluated history coverage; invalidate on material changes.

**Stages and proof.** R0 generic chemistry/phase/history/evidence provisions, no biochemistry engine. R8 known organism profile and contrasting oxygen-free profile; hypothetical hydrocarbon profile with unknown replication/kinetics explicit; tests for necessary condition failure/unknown not masked, data unavailable, no false assertion of origin, independent chemical/energy checks. Deep F3 only when reference data and budget support it; approved hypothetical gameplay outcome separately labelled. No universal habitability score or abiogenesis probability. Product scoring remains multidimensional and distinguish human compatibility from broader potential.
