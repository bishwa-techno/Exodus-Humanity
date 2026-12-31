# Genesis — Scientific Domain Service Architectures
**Version:** 0.3 | **Date:** 31 December 2026 | **Status:** proposed model catalogue, not scientific implementation approval  
**Scope:** domain services serve both fast calculation and scenario simulation. Each domain is a logical module; deployment separately is optional and requires demonstrated need. Definitions below describe candidate capabilities, not implemented features.

## Shared domain service contract

All modules use [the foundation](02_Genesis_Scientific_Data_and_Mathematical_Foundation_v0.3.md), [calculation path](03_Genesis_Scientific_Calculation_Service_Architecture_v0.3.md) and [simulation path](04_Genesis_Scientific_Simulation_Service_Architecture_v0.3.md). A domain owns scientific rules, typed state/component schemas, model ranges and proposed updates; the Simulation Service owns authoritative acceptance and the canonical clock. Domain models publish discoverable capability descriptors (operation/model/version, schemas, dependencies, coverage/time/frame/units, validity, accuracy/uncertainty and work bounds, source and evidence). Reuse shared fields/quantities and typed scientific context; no LLM inference inside numerical solvers, no per-step network calls. Direct operations accept immutable context/exchange data, return values/proposals/validity, never commit. Scenario operations return proposed state changes, transfers, event candidates and diagnostics at accepted boundaries. Missing inputs or model regime must be explicit.

All equations below are illustrative established relationships or **identified proposed simplifications**, not approved solver formulas. Before each implementation: review equations and source edition, assumptions, ranges, parameter datasets, units, algorithm, error/work budgets, fidelity and independent tests. The reference tools are candidates for evaluation, not adopted dependencies; verify license/version/model applicability, source data and independent validation before use. Distinguish literature evidence from locally demonstrated results. Test limiting cases, invariants where applicable, negative and unsupported cases, numerical convergence and representative work. Do not alter thresholds to hide failures. R0 has no domain science algorithm; model descriptors/fixtures are marked synthetic or unimplemented. Later stages advertise only truly available capabilities.

## Domain dependency overview

| ID | Domain | First scientific implementation | Scope |
|---|---|---|---|
| D01 | Celestial mechanics / physical forces | R2–R4 | Core |
| D02 | Collision and impact science | R4 | Core |
| D03 | Stellar evolution and irradiation | R6 | Core |
| D04 | Stellar cloud and planetary formation | Later | Exploratory / optional |
| D05 | Geophysics and geology | R6 basic gravity/interior inputs; R7 thermal/outgassing | Core aggregate |
| D06 | Atmospheric science | R6; R7 escape/outgassing coupling | Core |
| D07 | Climate | R6; R7 coupling | Core aggregate / regional |
| D08 | Hydrology / fluid and volatile material cycles | R6; R7 richer | Core water first; generalized contracts |
| D09 | Magnetosphere and stellar wind | R7 | Conditional |
| D10 | Geochemistry / thermodynamics | R7 | Selected reactions |
| D11 | Astrobiology / biological potential | R8 (earlier schemas) | Core assessment, including speculative pathways explicitly labelled |
| D12 | Ecology and biological evolution | Later / future Exodus | Deferred full population/genetics/ecosystem simulation |

## D01 — Celestial Mechanics and Physical Force Service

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

## D02 — Collision, Impact and Fragmentation Service

**Mission.** Resolve significant physical encounters and return bounded, parameterized outcomes. Separate *detecting the contact* (D01) from resolving material/physical consequences. Not a research-grade shock or SPH simulation.

**Components.** Encounter-state validator; regime classifier; energy/momentum/material budget; candidate scaling-law outcome model; remnant/debris representation builder; transfer/event proposal output; diagnostics. The model must distinguish hit-and-run, partial accretion, disruption, merger, crater or unsupported encounter. No universal rule that any intersecting path destroys a body.

**State and dependencies.** Contact time and relative state, mass/radius/geometry, impact angle, spin/material and applicable model assumptions from D01/D05. Outputs: remnant states, explicit fragments and aggregate debris, species/material inventories, deposited heat, ejecta and energy/momentum ledger; event/validity and uncertainty. D01 must recalculate affected trajectory; D05–D10 consume accepted deposition, outgassing/material exchanges.

**Candidate mathematics.** Reduced mass μ=m₁m₂/(m₁+m₂); relative kinetic energy Q_E=½ μ v_rel²; specific impact energy Q_R=Q_E/(m₁+m₂). Regime selection requires mass ratio, impact geometry, material/strength/gravity regime, not Q_R alone. Leinhardt–Stewart scaling laws for gravity-dominated bodies are a candidate ([paper](https://doi.org/10.1088/0004-637X/745/1/79)). Material fragmentation and small strength-dominated objects need other models. Conservation checks must include escaped material, external impulses, thermal/dissipated terms and declared numerical error.

**Direct vs simulation.** Direct: return contact candidate or supported collision outcome proposal for supplied encounter; no state write. Simulation: validate and accept event, replace/remove/add entities only with mass ledger and lineage, invalidate affected models, replan. Promotion/demotion of fragments tracks relevant mass, momentum, angular momentum and distribution, explicitly loses microscale detail.

**Stages and proof.** R0 event and transfer descriptors. R4 supported one detailed encounter, contact/no-contact, grazing, between-samples crossing, outcome calculation with reference cases before expanded regimes, bounded fragments and rejection of invalid/unsupported material. Implement agreed interventions through common validated event mechanism (deflection, trajectory alteration, removal, comet creation). R5 accepted state publication/replay, R6/R7 environmental consequences. No prescribed fragment count without model/budget; 50-fragment example is illustrative.

## D03 — Stellar Evolution and Irradiation Service

**Mission.** Predict stellar properties and radiative forcing over age, within a defined stellar class/model. Start from formed star; separate star formation D04. Provide thermal bolometric and, when model supported, high-energy XUV histories. No full stellar structure solver at runtime.

**Components.** Stellar identity and composition adapter; evolutionary track catalog/provenance; bounded interpolation; luminosity/flux evaluator; stellar life-stage/validity event; activity/XUV model (conditional later). Distinct bolometric and XUV forcing, stellar wind separate. Flux model covers geometry and other stars if supported.

**State and dependencies.** Stellar initial mass/composition/age, applicable track and parameter range, radius, effective temperature, luminosity, activity/rotation parameters when available. D01 supplies orbital separation or averaged insolation; D06/D07 consume radiation and escape forcing, D09 consumes wind inputs. Do not treat mass-luminosity relation or stellar output as valid for all stages.

**Candidate mathematics.** L=4πR²σT_eff⁴ for effective temperature/stellar surface; isotropic unattenuated flux F=L/(4πr²). Evolving stellar properties via scientifically sourced tracks indexed by initial parameters and age; interpolate only inside validated grid, do not extrapolate endpoints. MESA is an established 1D stellar evolution code ([documentation](https://docs.mesastar.org/en/latest/index.html)); assess reference tracks, licenses and coverage. VPLanet has stellar forcing/evolution modules for comparison ([paper](https://arxiv.org/abs/1905.06367)).

**Direct vs simulation.** Direct: flux or track property at requested age and distance. Simulation: age progression, track transitions, time-dependent forcing, event/invalidity at model boundary. Slow track lookup can be cached by versioned parameters/time coverage.

**Stages and proof.** R0 descriptor and SI quantity provisions. R6 limited supported track set and independent table knots/midpoint/flux inverse-square tests; no extrapolation, phase transitions beyond range explicit. R7 richer spectral/activity/XUV forcing only independently validated. Do not claim flare prediction or arbitrary stellar evolution/explosion.

## D04 — Stellar Cloud and Planetary Formation Service

**Mission.** Optional later exploratory generation/evolution of a molecular cloud/protoplanetary disk, not required prior to formed-system Genesis. Model mass/material distribution and angular momentum under explicit approximations. Exact formation history, planet count and future orbits are not known from bulk nebular inputs alone.

**Components.** Cloud/system representation; gravitational instability/collapse estimate; disk radial-zone reservoir; accretion/fragmentation and migration parameterization; seeded stochastic sampling; event-based handoff to D01–D03; inventory validation. Distinguish generator sampling from scientific prediction.

**State and dependencies.** Cloud density/temperature/composition, pressure/support, rotation/magnetic/turbulent assumptions; disk gas/solid inventory, radial zones, age, angular momentum; emerging clump/planet parameters. D02 collision models may be used only within their own validity. D03 stellar track begins after supported formation boundary; D01 receives initial state. Output seed, assumptions, formation estimates and plausible candidate systems, not guaranteed worlds.

**Candidate mathematics.** Ideal Jeans length λ_J=c_s√(π/(Gρ)); uniform pressureless free-fall time t_ff=√(3π/(32Gρ)). These do not account for real turbulence, magnetism, pressure gradients or rotation. Disk accretion, radial transport and statistical fragmentation require model-specific rate laws and evidence; do not simulate every dust particle. NASA describes dust growth and accretion pathways, with alternative disk instability concepts ([formation overview](https://science.nasa.gov/exoplanets/how-do-planets-form/)); [Jeans instability lecture](https://physics.drexel.edu/~steve/Courses/Physics-431/jeans_instability.pdf) provides theoretical context.

**Direct vs simulation.** Candidate direct instability/time estimate; simulation reservoir/formation model with event and seeded histories. Entire formation high-fidelity fluid/MHD is deferred. Keep output uncertainty and material conservation; no prediction of exact star/planet count from a few cloud variables.

**Stages and proof.** R0 composite system/field descriptors only if required by fixture; not an R0 solver. Later approved separate feasibility: uniform limiting cases, parameter provenance, mass/angular-momentum budgets with external sinks, seed replay and plausible ranges against independent data; no promotion to core R6 without review. Initial Genesis uses formed system.

## D05 — Geophysics and Geology Service

**Mission.** Model planetary bulk and layered structure, internal heat, radiogenic decay, cooling, selected outgassing and material changes. Surface/geological regions are coarse scientific partitions; full plate tectonics, realistic continents and detailed mantle fluid simulation deferred.

**Components.** Bulk physical/inventory adapter; core/mantle/crust layered model; thermal reservoir balances; radiogenic/tidal heating and parameterized heat loss; material phase/fraction and outgassing models; region/event proposals; boundary exchange ledger.

**State and dependencies.** Bulk mass/radius/geometry, elemental/species inventory with non-overlapping layer volumes, heat capacity/density and initial temperatures, radioactive abundances, spin/orbit/tidal forcing, surface thermal boundary. Inputs from D01/D02/D03/D07. Outputs: layer temperatures, heat flux, outgassing/material transfer, candidate surface conditions and core dynamo-relevant quantities to D06/D08/D09/D10. No independent duplicate of planet mass.

**Candidate mathematics.** Spherical exterior surface gravity g=GM/R² in supported regime. Layer reservoir effective energy C_m dT_m/dt=H_radio+H_core+H_tide−Q_out, with heat capacity J/K and powers W. H_radio(t)=Σᵢ Hᵢ₀ exp(−λᵢt). Parameterized convection/phase transitions need model coefficients, conservation and valid rock/composition ranges. Research uses parameterized mantle/core heat balances as a cheaper alternative to resolved convection ([thermal evolution study](https://doi.org/10.1029/2005JE002429)). No claim this simplified balance alone predicts plate tectonics or magnetic field.

**Direct vs simulation.** Direct: supported g, bulk density or simple thermal/phase quantity. Simulation: advance layered model with time-dependent heat sources/boundaries; report heat and material flux, outgassing. Couple at event boundaries following impact or geology. Use energy accounting and robust bounds.

**Stages and proof.** R6 bulk geometry/gravity/interior input metadata; R7 limited layered heat evolution, radiogenic exponential benchmark, no-source cooling/energy balance, model validity and parameter sensitivity; selected outgassing linked to atmosphere only after validated coefficients. R8 long-term assessment. Detailed tectonics/geological morphology later.

## D06 — Atmospheric Science Service

**Mission.** Evolve gas inventory, pressure, composition, thermal state and selected loss/gain pathways; climate and chemistry coupled through typed exchanges. Initial thin/hydrostatic or bounded aggregate model; no full weather prediction, fluid dynamics or universal escape law.

**Components.** Gas species/phase inventory adapter; hydrostatic and equation-of-state models; pressure/profile evaluator; source/sink ledger; escape model selector; outgassing, precipitation/chemistry exchange proposals; regime/validity checks.

**State and dependencies.** Species masses or mole amounts, mixture basis, temperature, altitude/geometry, planetary gravity and mass, atmospheric reservoirs, incoming radiation (bolometric and XUV), stellar forcing, volcanic sources and surface exchanges. D03/D05/D07/D08/D09/D10 provide input. Output partial pressure/composition, atmospheric mass/thermal state and transfer/loss budgets. Missing composition/temperature ≠ zero.

**Candidate mathematics.** PV=nRT for ideal-gas regime; dP/dz=−ρg hydrostatic; p_surface≈M_atm g/(4πR²) for thin spherical atmosphere, roughly constant g. Species mass change = inflows−outflows+net reaction terms; do not count species conversion as external mass loss. Escape model depends on thermal/photoevaporation, diffusion or other regimes; energy-limited approximation requires XUV flux, mass/radius, efficiency, applicability and gravitational binding correction ([escape literature](https://doi.org/10.3847/1538-4357/ac4f45)). Do not infer universal magnetic protection or use Earth atmospheric constants for unknown mixtures.

**Direct vs simulation.** Direct: bounded pressure/density/partial-pressure calculations when input complete and regime supported. Simulation: inventory evolution, selected outgassing/escape and climate/chemical exchanges, event thresholds and validity. Use shape/geometry appropriate to model; preserve closed elemental balances.

**Stages and proof.** R0 general gas/species/phase units descriptors. R6 simple pressure/inventory and reference limiting cases, no negative mass, valid thin/ideal range. R7 selected escape, chemistry/outgassing and conservation with explicit external sinks; convergence/coupling, uncertainty. R8 atmospheric persistence score input only.

## D07 — Climate Science Service

**Mission.** Evaluate energy balance and coarse climate zones over time, coupled to irradiation, atmosphere, surface and volatile reservoirs. Prefer 0D then optional zonal/region reduced order. No weather/GCM-level guarantee or global uniform Earth-like climate assumption.

**Components.** Insolation estimator, albedo/radiative balance, parameterized outgoing radiation, regional heat reservoirs/transport, surface/ice feedback, climate boundary/validity and exchange proposals. Climate model must distinguish equilibrium radiative temperature from actual surface temperature.

**State and dependencies.** D01/D03 orbital forcing and stellar spectrum/flux; D06 composition/pressure; D08 water/ice/surface inventory, heat capacity/albedo; D05 internal flux; geometry/tilt/rotation when model supported. Temperature regions and thermal capacity, energy transport and forcing history. Outputs: surface temperature/energy flux, phase/environment context and climate trajectory. D08/D10/D11 consume results; feedback routes back through accepted coupling plan.

**Candidate mathematics.** Isotropic F=L/(4πr²); for ideal planet with globally uniform redistribution, unit effective thermal emissivity, no greenhouse and negligible internal heat, T_eq=[L(1−A)/(16πσr²)]^(1/4). Reduced energy balance per region C dT/dt = absorbed−outgoing+net heat convergence (C J m⁻² K⁻¹, flux W m⁻²). Use approved albedo/OLR function rather than arbitrary fixed greenhouse bonus. For six zones, transport exchanges cancel in total area-weighted budget where applicable. [Climlab EBM documentation](https://climlab.readthedocs.io/en/stable/api/climlab.model.ebm.html) provides a reference class, not runtime adoption. Thresholds/phase feedback must be tested, not extrapolated to arbitrary non-Earth atmospheres.

**Direct vs simulation.** Direct: idealized flux/equilibrium estimate or single-region balance when supported. Simulation: thermal time evolution, regional transport and coupled albedo/phase/atmospheric feedback, adaptive aggregate intervals with event boundaries. Explicit unsupported high-resolution extreme climate.

**Stages and proof.** R6 0D energy balance, analytic equilibrium and approach, zero/changed forcing, limits/coupled inventory. Optional coarse latitude zones (six is candidate, not final; distinguish geographic regions from latitudinal zones), R7 richer feedback and convergence, validated reference. R8 climate stability/resilience metrics.

## D08 — Hydrology, Fluid and Volatile Material Cycles Service

**Mission.** Represent liquid/ice/vapor or other compatible material inventories, transport and phase exchanges through systems. Water first; generic species/phase contracts must allow methane/ethane/ammonia or other substances if data and models support them. No generic claim all solvents undergo Earth water-cycle behavior. Full ocean/atmospheric CFD deferred.

**Components.** Material inventory/phase schema; compartment network (atmosphere, ocean, land/surface, ice/ground); phase/equilibrium and latent-heat model selector; parameterized evaporation/precipitation/runoff/transport; water/volatile transfer ledger; regional extension. Fluid-specific forces/fields may feed D01 later under approved models.

**State and dependencies.** Reservoir identity, species, mass/amount, phase, spatial bounds/coarse region, pressure, temperature, available energy, material properties and valid datasets; climate D07, atmosphere D06, gravity/geology D05, chemistry D10. Outputs: phase inventories, fluxes between reservoirs, heat exchange, regional availability and fluid context for D11. Distinct inventory/phase state vs derived concentration. Conservation applies to all linked reservoirs; external escape/deposition recorded.

**Candidate mathematics.** dM/dt=Σ inflows−Σ outflows+declared sources−sinks. Transfers debit/credit one linked proposal; heat/latent energy consistent when model includes them. Models for saturation vapor pressure/phase boundaries, runoff and Darcy flow later with appropriate substance properties. [USGS hydrologic water budgets](https://www.usgs.gov/publications/hydrological-cycle-and-water-budgets) underlie compartment approach for water, not a universal hydrocarbon model.

**Direct vs simulation.** Direct: simple inventory/volume/phase compatibility under supported property data. Simulation: mass/energy exchanges and regional phase/flow evolution; iterative climate-atmosphere feedback if required. No CFD meshes in R0/R6.

**Stages and proof.** R0 synthetic ocean/atmosphere and paired transfer; descriptor only. R6 closed water-budget and phase limiting tests (no negative inventory; no duplicate mass), simple reservoirs. R7 validated richer exchange, regional conservation, selected other volatiles only with thermophysical data and review; R8 availability/persistence metrics. Later field transport/CFD if justified.

## D09 — Magnetosphere and Stellar-Wind Service

**Mission.** Estimate magnetic field properties and stellar-wind interaction in defined regimes. Magnetic field effects on atmospheric loss and radiation environment are model-dependent, not a universal protective score. Avoid full magnetohydrodynamic simulation in initial scope.

**Components.** Planet internal dynamo regime selector; candidate scaling law adapter; magnetic field representation (e.g. dipole only when valid); stellar wind/external forcing; conditional magnetopause/shielding/escape coupling; validity/uncertainty descriptors.

**State and dependencies.** Core composition/conductivity/convective heat flux and geometry from D05, rotation from D01, stellar wind/activity/XUV from D03, atmospheric context D06. Output field magnitude/orientation/coverage, candidate interaction regime, assumptions and uncertainty; D06/D11 consume justified exposure estimates only. No infer field from mass/rotation alone.

**Candidate mathematics.** Dipolar field outside source falls as r⁻³ for idealized dipole; pressure-balance estimates compare magnetic pressure B²/(2μ₀) with external plasma/wind pressures in supported regimes. Scaling laws for convective dynamos depend on heat flux, core structure and regime; see [terrestrial exoplanet dynamo study](https://doi.org/10.1029/2020JE006739). No universal relation between a magnetic field and retention of atmosphere.

**Direct vs simulation.** Direct: field magnitude or idealized interaction quantity for supplied model. Simulation: track changes in interior/wind/rotation, selectively couple to supported escape/radiation model. Do not claim detailed plasma trajectories.

**Stages and proof.** R0 field metadata; R7 conditional model/parameter selection, dipole distance limiting case, pressure dimension/positive range and unsupported regime tests; independent reference/scaling comparison. R8 evidence-qualified assessment input. Defer if no credible model/parameter evidence.

## D10 — Geochemistry and Scientific Thermodynamics Service

**Mission.** Model selected equilibrium and kinetic reactions, phase/species inventories and accessible reaction energy. Provide chemical state and evidence-qualified opportunities to D11. Not a universal chemistry engine or molecular simulation.

**Components.** Species/element catalog and stoichiometry; thermodynamic datasets/version/units; equilibrium/speciation solver for approved subset; kinetics/rate models; gas-water/mineral exchange; elemental/charge balance; reaction energy and flux descriptors; diagnostics.

**State and dependencies.** Species IDs, elemental totals and charge, activities or appropriate concentration/standard state, phase/solvent, T/P, material inventories and boundaries. D05 supplies minerals/outgassing; D06/D08 fluids/gas; D07 climate. Outputs: species/phase changes, mineral precipitation/dissolution, gas exchanges, reaction energy/availability and provenance. Never apply aqueous equilibrium constants uncritically in liquid hydrocarbon/ammonia. Chemistry data availability bounds what can be modeled.

**Candidate mathematics.** For reaction Σν_i species_i=0, mass action K=Π a_i^ν_i; reaction quotient Q uses activities. ΔG=ΔG°+RT ln Q, standard state consistent; negative ΔG indicates thermodynamic favorability, not kinetic feasibility or biological viability. Example first-order decay dc/dt=−kc, c=c₀e^(−kt) for supported constant k regime. Reaction ledger must preserve elements/charge; energy and flux coupled when supported. [USGS PHREEQC](https://data.usgs.gov/modelcatalog/model/bfe7c962-f093-4130-b6bc-93f398cda76c) is a reference candidate for aqueous chemistry, not approved exotic solvent engine.

**Direct vs simulation.** Direct: bounded reaction energy, transfer/phase or small equilibrium calculation. Simulation: evolve selected reaction network with timescale, limits, sources/sinks and coupling; use stability/convergence and conservative nonnegative inventories. Detailed thermochemical investigations can be jobs rather than direct.

**Stages and proof.** R0 generic species/material/phase descriptors and evidence classes. R7 selected supported equilibrium/kinetic reactions, simple analytic kinetics/element balance and independent tool reference, valid range/unknown dataset refusal. R8 candidate metabolic energy/chemistry analysis. Larger networks and hypothetical solvents need separate dataset/model review.

## D11 — Astrobiology and Biological Potential Assessment Service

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

## D12 — Ecology and Biological Evolution Service (Deferred / Future Exodus)

**Mission.** Evolve *specified existing or explicitly hypothetical introduced* populations and ecosystems under defined environmental conditions. Not infer abiogenesis or automatically populate a planet because it scores well. Current Mode A baseline excludes population/ecosystem and organism genetics simulation; R8 assessment of niches/adaptation opportunities only. Later build if product scope explicitly approved.

**Components.** Population/trait distribution and habitat adapter; resource and carrying capacity model; demographic/interaction models; trait/genetic selection, mutation, migration/drift (conditional); material/energy/resource exchange; extinction/thresholds; seeded stochastic and uncertainty handling. Represent functional groups or populations rather than individual organisms unless an independent bounded study warrants it.

**State and dependencies.** Population density/biomass, traits/genetic or demographic distribution where model valid, resource use, tolerance and habitat connectivity; D07/D08/D10 environment/energy and D11 accepted compatibility profile. Output population trajectories, material/gas/energy flux, extinction/adaptation uncertainty, feedback to D06/D07/D10 only within supported model. Reproduction assumptions and rates need evidence; no fictional mutation prediction presented as fact.

**Candidate mathematics.** Logistic growth dN/dt=rN(1−N/K) for idealized resource-limited population; Lotka–Volterra dx/dt=αx−βxy, dy/dt=δxy−γy as stylized predator-prey model, not full ecology. Population genetic selection/mutation/drift/migration use model-specific deterministic or stochastic processes. [OpenStax population growth](https://openstax.org/books/biology/pages/45-3-environmental-limits-to-population-growth) and [evolution mechanisms](https://openstax.org/books/concepts-biology/pages/11-2-mechanisms-of-evolution) provide educational basis. Environmental carrying capacity must be validated; no universal r/K or genotype.

**Direct vs simulation.** Direct: only simple approved density/resource or rate estimates. Simulation: time evolution, interaction feedback, stochastic ensembles/uncertainty, event/seed reproducibility and bounded work. A scientifically unconstrained hypothetical profile is not an established biological system.

**Stages and proof.** R0 population descriptor/relationship fixture may be included as synthetic representation, not living population solver. R8 only profile suitability/opportunity assessment. Later independently approved stage: analytic logistic benchmark, zero/extinction/bounds, coupled resource conservation, seed/ensemble verification, uncertainty and representative resource budgets. Complex ecology, genetics, civilization/human adaptation remain future Exodus or separate product decisions.
