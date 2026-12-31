//! Bounded version-one fixture contracts. Unknown fields reject; no state commits.
use crate::math::{compare, convert, finite, translate};
use crate::time::TimeWire as ScientificTime;
use crate::{error, require, Result};
use serde::de::{SeqAccess, Visitor};
use serde::{Deserialize, Deserializer, Serialize};
use std::{
    collections::{BTreeMap, BTreeSet},
    fmt,
};

#[derive(Debug, Clone, Serialize)]
#[serde(transparent)]
pub struct List<T>(pub Vec<T>);
impl<'de, T: Deserialize<'de>> Deserialize<'de> for List<T> {
    fn deserialize<D: Deserializer<'de>>(d: D) -> std::result::Result<Self, D::Error> {
        struct Bounded<T>(std::marker::PhantomData<T>);
        impl<'de, T: Deserialize<'de>> Visitor<'de> for Bounded<T> {
            type Value = List<T>;
            fn expecting(&self, f: &mut fmt::Formatter) -> fmt::Result {
                f.write_str("array with at most 256 items")
            }
            fn visit_seq<A: SeqAccess<'de>>(
                self,
                mut s: A,
            ) -> std::result::Result<Self::Value, A::Error> {
                if s.size_hint().is_some_and(|n| n > 256) {
                    return Err(serde::de::Error::custom("E_BUDGET: collection exceeds 256"));
                }
                let mut out = Vec::new();
                while let Some(v) = s.next_element()? {
                    if out.len() == 256 {
                        return Err(serde::de::Error::custom("E_BUDGET: collection exceeds 256"));
                    }
                    out.push(v);
                }
                Ok(List(out))
            }
        }
        d.deserialize_seq(Bounded(std::marker::PhantomData))
    }
}
macro_rules! contract {
    ($name:ident {$($field:ident:$ty:ty),*$(,)?}) => {
        #[derive(Debug,Clone,Serialize,Deserialize)] #[serde(deny_unknown_fields)]
        pub struct $name {$(#[serde(deserialize_with="required")] pub $field:$ty),*}
    };
}
// Nullable is explicit on the wire: missing nullable fields must not silently
// become None when the independently published strict schema requires them.
fn required<'de, T: Deserialize<'de>, D: Deserializer<'de>>(
    d: D,
) -> std::result::Result<T, D::Error> {
    T::deserialize(d)
}
contract!(WorldDefinition{universe_id:String,world_id:String,entity_ids:List<String>,model_ids:List<String>});
contract!(ScientificSnapshot{world_id:String,timeline_id:String,revision:String,time:ScientificTime,frame:String,state_refs:List<String>});
contract!(ScenarioRequest {
    scenario_id: String,
    base_revision: String,
    model_id: String,
    model_version: String,
    validity: Validity,
    budget: Budget,
    evidence: String
});
contract!(Catalog{schema_version:u32, catalog_id:String, files:List<String>});
contract!(Fixture {
    schema_version: u32,
    fixture_id: String,
    evidence: String,
    provenance: String,
    payload: Payload
});
#[derive(Debug, Clone, Serialize, Deserialize)]
#[serde(
    tag = "kind",
    content = "data",
    rename_all = "snake_case",
    deny_unknown_fields
)]
pub enum Payload {
    World(World),
    Frames(FrameFixture),
    Time(TimeFixture),
    Trajectory(Trajectories),
    Context(ContextFixture),
    Trials(Trials),
    Transfer(TransferFixture),
}
contract!(Frame {
    id: String,
    origin_m: [f64; 3],
    orientation: String,
    dynamic: bool
});
contract!(Validity {
    from: ScientificTime,
    until: ScientificTime
});
contract!(World{universe_id:String,world_id:String,timeline_id:String,revision:String,time:ScientificTime,frame:Frame,entities:List<Entity>,relationships:List<Relationship>,model:Model});
contract!(Entity{id:String,kind:String,state_id:String,mass_kg:Option<f64>,kinematics:Option<Kinematics>,geometry:Option<Geometry>,materials:List<Material>,representation:Representation,validity:Validity,provenance:String});
contract!(Kinematics {
    position_m: [f64; 3],
    velocity_m_s: [f64; 3],
    frame: String,
    time: ScientificTime
});
contract!(Geometry {
    shape: String,
    radius_m: f64
});
contract!(Material{species:String,mass_kg:Option<f64>,basis:String,phase:String,unknown_remainder:bool});
#[derive(Debug, Clone, Serialize, Deserialize)]
#[serde(tag = "type", rename_all = "snake_case", deny_unknown_fields)]
pub enum Representation {
    Lumped,
    Layered {
        layer_ids: List<String>,
    },
    SpatialField {
        unit: String,
        values: List<f64>,
        coverage: String,
    },
    Population {
        #[serde(deserialize_with = "required")]
        count: Option<u64>,
        hypothetical: bool,
    },
    Network {
        node_ids: List<String>,
    },
}
contract!(Relationship {
    from: String,
    to: String,
    relation: String
});
contract!(Model{id:String,version:String,assumptions:List<String>,regime:String,fidelity:String,units:String,frame:String,error_budget:f64,provenance:String,available:bool});
contract!(FrameFixture{frames:List<Frame>,point_m:[f64;3],from:String,to:String,expected_m:[f64;3],camera_m:[f64;3],expected_relative_m:[f64;3]});
contract!(TimeFixture{base:ScientificTime,plus_ns:ScientificTime,plus_ms:ScientificTime,expected_ns:String,expected_ms:String,invalid_seconds:List<String>});
contract!(Sample {
    time: ScientificTime,
    position_m: [f64; 3],
    velocity_m_s: [f64; 3]
});
contract!(Trajectory{id:String,frame:String,base_revision:String,validity:Validity,mu_m3_s2:f64,semi_major_m:f64,eccentricity:f64,samples:List<Sample>});
contract!(AccelerationReference {
    mass_kg: f64,
    distance_m: f64,
    g_m3_kg_s2: f64,
    expected_m_s2: f64,
    abs_tolerance: f64,
    rel_tolerance: f64
});
contract!(Trajectories{trajectories:List<Trajectory>,acceleration:AccelerationReference});
contract!(Field{id:String,source_id:String,acceleration_m_s2:Option<[f64;3]>,frame:String,validity:Validity,coverage:String});
contract!(ContextFixture{world:World,fields:List<Field>,cases:List<ContextCase>});
contract!(ContextCase{id:String,request:ContextRequest,expected_sources:List<String>,expected_error:Option<String>});
contract!(ContextRequest{subject:String,mode:ContextMode,explicit:List<String>,excluded:List<String>,override_policy:Option<String>,required:List<String>,time:ScientificTime,frame:String,budget:Budget});
#[derive(Debug, Clone, Serialize, Deserialize, PartialEq)]
#[serde(rename_all = "snake_case")]
pub enum ContextMode {
    Explicit,
    Automatic,
    Hybrid,
}
contract!(Budget {
    max_sources: u32,
    max_samples: u32,
    max_work: u32
});
contract!(CalculationRequest {
    request_id: String,
    base_revision: String,
    model_id: String,
    model_version: String,
    operation: String,
    context: ContextRequest
});
contract!(CalculationResult {
    request_id: String,
    base_revision: String,
    status: String,
    evidence: String,
    diagnostic: String
});
contract!(EventCandidate {
    id: String,
    base_revision: String,
    time: ScientificTime,
    kind: String,
    evidence: String
});
contract!(TransferFixture{base_revision:String,proposals:List<TransferProposal>});
contract!(TransferProposal{id:String,from:String,to:String,species:String,unit:String,before:[f64;2],after:[f64;2],amount:f64,expected_error:Option<String>});
contract!(Trials{cases:List<Trial>});
#[derive(Debug, Clone, Serialize, Deserialize)]
#[serde(tag = "type", rename_all = "snake_case", deny_unknown_fields)]
pub enum Trial {
    Quantity {
        id: String,
        value: f64,
        unit: String,
        semantic: String,
        #[serde(deserialize_with = "required")]
        expected_error: Option<String>,
    },
    Compare {
        id: String,
        actual: f64,
        reference: f64,
        unit: String,
        reference_unit: String,
        abs: f64,
        rel: f64,
        expected_match: bool,
        #[serde(deserialize_with = "required")]
        expected_error: Option<String>,
    },
    Timestamp {
        id: String,
        value: ScientificTime,
        #[serde(deserialize_with = "required")]
        expected_error: Option<String>,
    },
    Request {
        id: String,
        value: Box<CalculationRequest>,
        #[serde(deserialize_with = "required")]
        expected_error: Option<String>,
    },
}
#[derive(Debug, Clone, Serialize)]
pub struct Check {
    pub id: String,
    pub status: String,
    pub expected: String,
    pub observed: String,
    pub error: Option<crate::Error>,
    pub comparison_match: Option<bool>,
    pub resolved: Option<ResolvedContext>,
    pub effect_resolution: Option<crate::effects::Resolution>,
}
// Reports serialize errors; no deserialization of implementation diagnostics is required.

pub fn id(value: &str, path: &str) -> Result<()> {
    require(
        !value.is_empty()
            && value.len() <= 64
            && value
                .bytes()
                .all(|c| c.is_ascii_lowercase() || c.is_ascii_digit() || b"-_.".contains(&c)),
        "E_ID",
        path,
        "lowercase bounded stable identifier required",
    )
}
fn vector(v: [f64; 3]) -> Result<()> {
    for x in v {
        finite(x)?;
    }
    Ok(())
}
pub fn valid_at(v: &Validity, t: &ScientificTime) -> Result<()> {
    require(
        v.until.difference(&v.from)? >= 0,
        "E_TIME",
        "validity",
        "reversed interval",
    )?;
    require(
        t.difference(&v.from)? >= 0 && v.until.difference(t)? >= 0,
        "E_EXPIRED",
        "validity",
        "outside coherent interval",
    )
}
fn frame(f: &Frame) -> Result<()> {
    id(&f.id, "frame.id")?;
    vector(f.origin_m)?;
    require(
        f.orientation == "right-handed-inertial" && !f.dynamic,
        "E_FRAME",
        "frame",
        "only static inertial translations supported",
    )
}
fn budget(b: &Budget) -> Result<()> {
    require(
        (1..=64).contains(&b.max_sources)
            && (1..=256).contains(&b.max_samples)
            && (1..=100000).contains(&b.max_work),
        "E_BUDGET",
        "budget",
        "bounded positive work descriptors required",
    )
}
impl World {
    pub fn validate(&self) -> Result<()> {
        for x in [
            &self.universe_id,
            &self.world_id,
            &self.timeline_id,
            &self.revision,
        ] {
            id(x, "world.identity")?;
        }
        self.time.ticks()?;
        frame(&self.frame)?;
        require(
            !self.entities.0.is_empty() && self.entities.0.len() <= 64,
            "E_BUDGET",
            "entities",
            "1..64 entities required",
        )?;
        let mut ids = BTreeSet::new();
        let mut states = BTreeSet::new();
        for e in &self.entities.0 {
            id(&e.id, "entity.id")?;
            id(&e.kind, "entity.kind")?;
            id(&e.state_id, "state.id")?;
            require(
                ids.insert(e.id.clone()) && states.insert(e.state_id.clone()),
                "E_DUPLICATE",
                "entities",
                "duplicate entity or state ID",
            )?;
            valid_at(&e.validity, &self.time)?;
            if let Some(m) = e.mass_kg {
                convert(m, "kg", "mass")?;
            }
            if let Some(k) = &e.kinematics {
                vector(k.position_m)?;
                vector(k.velocity_m_s)?;
                require(
                    k.frame == self.frame.id,
                    "E_FRAME",
                    "kinematics.frame",
                    "unknown/mismatched frame",
                )?;
                require(
                    k.time == self.time,
                    "E_TIME",
                    "kinematics.time",
                    "incoherent snapshot time",
                )?;
            }
            if let Some(g) = &e.geometry {
                require(
                    g.shape == "sphere" && finite(g.radius_m)? > 0.,
                    "E_RANGE",
                    "geometry",
                    "only positive-radius sphere supported",
                )?;
            }
            let mut species = BTreeSet::new();
            let mut total = 0.;
            for m in &e.materials.0 {
                id(&m.species, "material.species")?;
                require(
                    species.insert(&m.species),
                    "E_DUPLICATE",
                    "materials",
                    "duplicate species authority",
                )?;
                require(
                    m.basis == "mass"
                        && ["solid", "liquid", "gas", "unknown"].contains(&m.phase.as_str()),
                    "E_UNIT",
                    "material",
                    "mass basis and known phase required",
                )?;
                if let Some(x) = m.mass_kg {
                    finite(x)?;
                    require(
                        x >= 0.,
                        "E_RANGE",
                        "material.mass",
                        "nonnegative inventory required",
                    )?;
                    total = finite(total + x)?;
                } else {
                    require(
                        m.unknown_remainder,
                        "E_MISSING",
                        "material.mass",
                        "unknown inventory must be explicit",
                    )?;
                }
            }
            if let Some(m) = e.mass_kg {
                require(
                    total <= m,
                    "E_BALANCE",
                    "materials",
                    "inventory exceeds authoritative mass",
                )?;
            }
            match &e.representation {
                Representation::SpatialField {
                    unit,
                    values,
                    coverage,
                } => {
                    require(
                        unit == "K" && !coverage.is_empty() && !values.0.is_empty(),
                        "E_UNIT",
                        "field",
                        "synthetic kelvin field with declared coverage required",
                    )?;
                    for x in &values.0 {
                        convert(*x, "K", "absolute_temperature")?;
                    }
                }
                Representation::Population { hypothetical, .. } => require(
                    *hypothetical,
                    "E_UNSUPPORTED",
                    "population",
                    "hypothetical descriptor only",
                )?,
                _ => {}
            }
        }
        let mut rels = BTreeSet::new();
        for r in &self.relationships.0 {
            require(
                ids.contains(&r.from) && ids.contains(&r.to),
                "E_MISSING",
                "relationships",
                "missing endpoint",
            )?;
            require(
                r.from != r.to
                    && ["component_of", "orbits", "depends_on"].contains(&r.relation.as_str()),
                "E_RELATION",
                "relationships",
                "unsupported or self relationship",
            )?;
            require(
                rels.insert((&r.from, &r.to, &r.relation)),
                "E_DUPLICATE",
                "relationships",
                "duplicate relationship",
            )?;
        }
        for e in &self.entities.0 {
            match &e.representation {
                Representation::Layered { layer_ids }
                | Representation::Network {
                    node_ids: layer_ids,
                } => {
                    for child in &layer_ids.0 {
                        require(
                            ids.contains(child),
                            "E_MISSING",
                            "representation",
                            "missing component",
                        )?;
                    }
                }
                _ => {}
            }
        }
        // Containment must be acyclic, even when its nodes carry no mass.
        for start in &ids {
            let mut seen = BTreeSet::new();
            let mut pending = vec![start.as_str()];
            while let Some(n) = pending.pop() {
                require(
                    seen.insert(n),
                    "E_RELATION",
                    "containment",
                    "cycle or multiple containment paths",
                )?;
                for r in &self.relationships.0 {
                    if r.relation == "component_of" && r.from == n {
                        pending.push(&r.to);
                    }
                }
            }
        }
        let m = &self.model;
        id(&m.id, "model.id")?;
        require(
            m.version == "1"
                && m.units == "SI"
                && m.frame == self.frame.id
                && !m.regime.is_empty()
                && !m.fidelity.is_empty()
                && !m.assumptions.0.is_empty()
                && !m.provenance.is_empty()
                && finite(m.error_budget)? >= 0.,
            "E_MODEL",
            "model",
            "version, regime, units, frame, assumptions and evidence required",
        )?;
        require(
            !m.available,
            "E_UNSUPPORTED",
            "model.available",
            "R0 describes models; no science solver available",
        )?;
        Ok(())
    }
}
/// Owns an immutable, validated snapshot. No mutable accessor or commit operation.
pub struct Registry {
    world: World,
}
impl Registry {
    pub fn definition(&self) -> WorldDefinition {
        WorldDefinition {
            universe_id: self.world.universe_id.clone(),
            world_id: self.world.world_id.clone(),
            entity_ids: List(self.world.entities.0.iter().map(|e| e.id.clone()).collect()),
            model_ids: List(vec![self.world.model.id.clone()]),
        }
    }
    pub fn snapshot(&self) -> ScientificSnapshot {
        ScientificSnapshot {
            world_id: self.world.world_id.clone(),
            timeline_id: self.world.timeline_id.clone(),
            revision: self.world.revision.clone(),
            time: self.world.time.clone(),
            frame: self.world.frame.id.clone(),
            state_refs: List(
                self.world
                    .entities
                    .0
                    .iter()
                    .map(|e| e.state_id.clone())
                    .collect(),
            ),
        }
    }
    pub fn new(world: World) -> Result<Self> {
        world.validate()?;
        Ok(Self { world })
    }
    pub fn world(&self) -> &World {
        &self.world
    }
    pub fn entity(&self, name: &str) -> Result<&Entity> {
        self.world
            .entities
            .0
            .iter()
            .find(|e| e.id == name)
            .ok_or_else(|| error("E_MISSING", "entity", "unknown entity"))
    }
}
#[derive(Debug, Clone, Serialize)]
pub struct ResolvedContext {
    pub sources: Vec<String>,
    pub excluded: BTreeMap<String, String>,
    pub unknown: Vec<String>,
}
pub fn resolve(world: &World, fields: &[Field], q: &ContextRequest) -> Result<ResolvedContext> {
    world.validate()?;
    budget(&q.budget)?;
    id(&q.subject, "context.subject")?;
    require(
        q.frame == world.frame.id,
        "E_FRAME",
        "context.frame",
        "frame mismatch",
    )?;
    require(
        q.time == world.time,
        "E_TIME",
        "context.time",
        "revision timestamp mismatch",
    )?;
    require(
        world.entities.0.iter().any(|e| e.id == q.subject),
        "E_MISSING",
        "subject",
        "subject not found",
    )?;
    let mut candidates = BTreeSet::new();
    let mut physical = BTreeMap::new();
    let mut unknown = Vec::new();
    for e in &world.entities.0 {
        if e.id != q.subject && e.mass_kg.is_some() {
            candidates.insert(e.id.clone());
            physical.insert(e.id.clone(), e.id.clone());
        }
    }
    for f in fields {
        id(&f.id, "field.id")?;
        require(
            !physical.contains_key(&f.id) && !world.entities.0.iter().any(|e| e.id == f.id),
            "E_ID_COLLISION",
            "fields",
            "source ID collides with an entity or another field",
        )?;
        require(
            world.entities.0.iter().any(|e| e.id == f.source_id),
            "E_MISSING",
            "field.source",
            "missing physical source",
        )?;
        require(
            f.source_id != q.subject || f.acceleration_m_s2.is_none(),
            "E_SELF_SOURCE",
            "field.source",
            "v1 permits only unknown subject metadata, not a known subject-generated acceleration; use explicit v2 accounting",
        )?;
        require(
            f.frame == q.frame,
            "E_FRAME",
            "field.frame",
            "frame mismatch",
        )?;
        valid_at(&f.validity, &q.time)?;
        require(
            !f.coverage.is_empty(),
            "E_MISSING",
            "field.coverage",
            "coverage required",
        )?;
        if let Some(v) = f.acceleration_m_s2 {
            vector(v)?;
        } else {
            unknown.push(f.id.clone());
        }
        candidates.insert(f.id.clone());
        physical.insert(f.id.clone(), f.source_id.clone());
    }
    let mut explicit = BTreeSet::new();
    for (name, values) in [("excluded", &q.excluded.0), ("required", &q.required.0)] {
        let mut unique = BTreeSet::new();
        for value in values {
            id(value, name)?;
            require(
                unique.insert(value),
                "E_DUPLICATE",
                name,
                "duplicate context entry",
            )?;
        }
    }
    for s in &q.explicit.0 {
        require(
            explicit.insert(s.clone()),
            "E_DUPLICATE",
            "context.explicit",
            "duplicate source",
        )?;
        require(
            candidates.contains(s),
            "E_MISSING",
            "context.source",
            "source unavailable",
        )?;
    }
    require(
        q.mode != ContextMode::Automatic || explicit.is_empty(),
        "E_CONTEXT",
        "context",
        "automatic request cannot contain overrides",
    )?;
    if q.mode == ContextMode::Hybrid {
        require(
            q.override_policy.as_deref() == Some("prefer_explicit"),
            "E_CONTEXT",
            "context.override_policy",
            "hybrid precedence must be explicit",
        )?;
    }
    let mut selected = if q.mode == ContextMode::Explicit {
        explicit.clone()
    } else {
        candidates.clone()
    };
    let mut excluded = BTreeMap::new();
    for s in &q.excluded.0 {
        require(
            candidates.contains(s),
            "E_MISSING",
            "context.excluded",
            "unknown exclusion",
        )?;
        require(
            !explicit.contains(s),
            "E_CONTEXT",
            "context.excluded",
            "ambiguous include/exclude",
        )?;
        selected.remove(s);
        excluded.insert(s.clone(), "explicit exclusion".into());
    }
    // Resolve overlap through the full bounded containment graph, not just
    // immediate parents. world.validate has already proved it acyclic.
    let mut ancestors: BTreeMap<String, BTreeSet<String>> = BTreeMap::new();
    for e in &world.entities.0 {
        let mut parents = BTreeSet::new();
        let mut pending = vec![e.id.clone()];
        while let Some(current) = pending.pop() {
            for r in &world.relationships.0 {
                if r.relation == "component_of" && r.from == current && parents.insert(r.to.clone())
                {
                    pending.push(r.to.clone());
                }
            }
        }
        ancestors.insert(e.id.clone(), parents);
    }
    let overlaps = |a: &String, b: &String| {
        let pa = &physical[a];
        let pb = &physical[b];
        pa == pb || ancestors[pa].contains(pb) || ancestors[pb].contains(pa)
    };
    for a in &explicit {
        for b in &explicit {
            if a < b {
                require(
                    !overlaps(a, b),
                    "E_DOUBLE_COUNT",
                    "context",
                    "explicit physical source/aggregate overlap",
                )?;
            }
        }
    }
    if q.mode != ContextMode::Explicit {
        selected = explicit.clone();
        let mut ordered: Vec<String> = candidates
            .iter()
            .filter(|s| !excluded.contains_key(*s) && !explicit.contains(*s))
            .cloned()
            .collect();
        // Aggregate first, then entity before equivalent field, then stable ID.
        // Explicit hybrid sources are seeded first and therefore take precedence.
        ordered.sort_by_key(|s| {
            (
                ancestors[&physical[s]].len(),
                usize::from(s != &physical[s]),
                s.clone(),
            )
        });
        for source in ordered {
            if let Some(other) = selected.iter().find(|other| overlaps(&source, other)) {
                excluded.insert(
                    source.clone(),
                    format!(
                        "physical source/aggregate overlap with {other}; deterministic precedence"
                    ),
                );
            } else {
                selected.insert(source);
            }
        }
    }
    for a in &selected {
        for b in &selected {
            if a < b {
                require(
                    !overlaps(a, b),
                    "E_DOUBLE_COUNT",
                    "context",
                    "resolved physical source/aggregate overlap",
                )?;
            }
        }
    }
    for s in &q.required.0 {
        require(
            selected.contains(s),
            "E_MISSING",
            "context.required",
            "required source excluded/missing",
        )?;
        require(
            !unknown.contains(s),
            "E_UNKNOWN",
            "context.required",
            "required field is unknown, not zero",
        )?;
    }
    require(
        selected.len() <= q.budget.max_sources as usize,
        "E_BUDGET",
        "context.sources",
        "source count exceeds budget",
    )?;
    for s in candidates {
        if !selected.contains(&s) {
            excluded
                .entry(s)
                .or_insert("not selected by explicit context".into());
        }
    }
    Ok(ResolvedContext {
        sources: selected.into_iter().collect(),
        excluded,
        unknown,
    })
}
pub fn request(q: &CalculationRequest) -> Result<CalculationResult> {
    id(&q.request_id, "request.id")?;
    id(&q.base_revision, "request.revision")?;
    budget(&q.context.budget)?;
    id(&q.context.subject, "request.subject")?;
    id(&q.context.frame, "request.frame")?;
    q.context.time.ticks()?;
    require(
        q.model_id == "fixture-model" && q.model_version == "1",
        "E_MODEL",
        "request.model",
        "unknown model/version",
    )?;
    require(
        q.operation == "describe",
        "E_UNSUPPORTED",
        "request.operation",
        "numerical operations unavailable in R0",
    )?;
    Ok(CalculationResult {
        request_id: q.request_id.clone(),
        base_revision: q.base_revision.clone(),
        status: "unavailable".into(),
        evidence: "contract-only".into(),
        diagnostic: "No scientific calculation or commit implemented".into(),
    })
}
pub fn scenario(q: &ScenarioRequest) -> Result<()> {
    id(&q.scenario_id, "scenario.id")?;
    id(&q.base_revision, "scenario.revision")?;
    budget(&q.budget)?;
    valid_at(&q.validity, &q.validity.from)?;
    require(
        q.model_id == "fixture-model" && q.model_version == "1",
        "E_MODEL",
        "scenario.model",
        "unknown model",
    )?;
    Err(error(
        "E_UNSUPPORTED",
        "scenario",
        "no scenario executor or commit in R0",
    ))
}
pub fn event(e: &EventCandidate) -> Result<()> {
    id(&e.id, "event.id")?;
    id(&e.base_revision, "event.revision")?;
    e.time.ticks()?;
    require(
        e.kind == "fixture-candidate" && e.evidence == "synthetic-fixture",
        "E_UNSUPPORTED",
        "event",
        "fixture candidate metadata only",
    )
}
pub fn transfer(t: &TransferProposal) -> Result<()> {
    id(&t.id, "transfer.id")?;
    id(&t.from, "transfer.from")?;
    id(&t.to, "transfer.to")?;
    id(&t.species, "transfer.species")?;
    require(
        t.from != t.to && t.unit == "kg",
        "E_UNIT",
        "transfer",
        "distinct endpoints and kg required",
    )?;
    for x in t.before.into_iter().chain(t.after).chain([t.amount]) {
        require(
            finite(x)? >= 0.,
            "E_RANGE",
            "transfer",
            "nonnegative inventory required",
        )?;
    }
    require(
        t.amount <= t.before[0],
        "E_BALANCE",
        "transfer.amount",
        "amount is not on hand; tolerance cannot authorize overdraft",
    )?;
    let debit = finite(t.before[0] - t.amount)?;
    let credit = finite(t.before[1] + t.amount)?;
    if t.amount > 0. {
        require(
            debit < t.before[0]
                && credit > t.before[1]
                && t.before[0] - debit == t.amount
                && credit - t.before[1] == t.amount,
            "E_PRECISION",
            "transfer",
            "debit/credit not exactly observable at this f64 resolution",
        )?;
    }
    require(
        t.after == [debit, credit],
        "E_BALANCE",
        "transfer.after",
        "declared after-state must match representable debit and credit exactly",
    )?;
    require(
        compare(
            t.before[0] + t.before[1],
            t.after[0] + t.after[1],
            1e-12,
            1e-12,
        )? && compare(t.before[0] - t.amount, t.after[0], 1e-12, 1e-12)?
            && compare(t.before[1] + t.amount, t.after[1], 1e-12, 1e-12)?,
        "E_BALANCE",
        "transfer",
        "proposal is not balanced",
    )
}
pub fn trajectory(t: &Trajectory) -> Result<()> {
    id(&t.id, "trajectory.id")?;
    id(&t.frame, "trajectory.frame")?;
    id(&t.base_revision, "trajectory.revision")?;
    require(
        t.samples.0.len() >= 2,
        "E_MISSING",
        "trajectory.samples",
        "at least two recorded samples required",
    )?;
    require(
        finite(t.mu_m3_s2)? > 0.
            && finite(t.semi_major_m)? > 0.
            && (0.0..1.0).contains(&finite(t.eccentricity)?),
        "E_RANGE",
        "trajectory.inputs",
        "elliptic reference regime only",
    )?;
    let mut last = None;
    for s in &t.samples.0 {
        valid_at(&t.validity, &s.time)?;
        vector(s.position_m)?;
        vector(s.velocity_m_s)?;
        let n = s.time.ticks()?;
        if let Some(old) = last {
            require(
                n > old,
                "E_TIME",
                "trajectory.samples",
                "samples must be strictly increasing",
            )?;
        }
        last = Some(n);
    }
    Ok(())
}
pub(crate) fn trial_result(
    id: &str,
    result: Result<()>,
    expected: Option<&str>,
    comparison: Option<bool>,
) -> Check {
    let observed = result.as_ref().err().map(|e| e.code).unwrap_or("VALID");
    let want = expected.unwrap_or("VALID");
    Check {
        id: id.into(),
        status: if observed == want { "PASS" } else { "FAIL" }.into(),
        expected: want.into(),
        observed: observed.into(),
        error: result.err(),
        comparison_match: comparison,
        resolved: None,
        effect_resolution: None,
    }
}
pub fn validate(f: &Fixture) -> Result<Vec<Check>> {
    require(
        f.schema_version == 1,
        "E_VERSION",
        "schema_version",
        "version 1 required",
    )?;
    id(&f.fixture_id, "fixture_id")?;
    require(
        [
            "synthetic-fixture",
            "analytical-reference",
            "boundary-fixture",
        ]
        .contains(&f.evidence.as_str())
            && !f.provenance.is_empty(),
        "E_EVIDENCE",
        "evidence",
        "explicit evidence/provenance required",
    )?;
    let mut checks = Vec::new();
    match &f.payload {
        Payload::World(w) => w.validate()?,
        Payload::Frames(f) => {
            let mut frame_ids = BTreeSet::new();
            for x in &f.frames.0 {
                frame(x)?;
                require(
                    frame_ids.insert(&x.id),
                    "E_DUPLICATE",
                    "frames",
                    "duplicate frame identity",
                )?;
            }
            let from = f
                .frames
                .0
                .iter()
                .find(|x| x.id == f.from)
                .ok_or_else(|| error("E_FRAME", "from", "unknown frame"))?;
            let to = f
                .frames
                .0
                .iter()
                .find(|x| x.id == f.to)
                .ok_or_else(|| error("E_FRAME", "to", "unknown frame"))?;
            for (name, actual, expected) in [
                (
                    "translated-frame",
                    translate(f.point_m, from.origin_m, to.origin_m)?,
                    f.expected_m,
                ),
                (
                    "relative-before-f32",
                    translate(f.point_m, [0.; 3], f.camera_m)?,
                    f.expected_relative_m,
                ),
            ] {
                let ok = actual
                    .iter()
                    .zip(expected)
                    .all(|(a, b)| compare(*a, b, 1e-12, 1e-12).unwrap_or(false));
                checks.push(trial_result(
                    name,
                    require(ok, "E_COMPARE", name, "coordinate mismatch"),
                    None,
                    Some(ok),
                ));
            }
        }
        Payload::Time(t) => {
            require(
                t.plus_ns.difference(&t.base)?.to_string() == t.expected_ns
                    && t.plus_ms.difference(&t.base)?.to_string() == t.expected_ms,
                "E_TIME",
                "time",
                "exact fine delta mismatch",
            )?;
            for text in &t.invalid_seconds.0 {
                let mut bad = t.base.clone();
                bad.seconds = text.clone();
                checks.push(trial_result(
                    &format!("reject-seconds-{text}"),
                    bad.ticks().map(|_| ()),
                    Some("E_CANONICAL_INTEGER"),
                    None,
                ));
            }
        }
        Payload::Trajectory(f) => {
            for t in &f.trajectories.0 {
                trajectory(t)?;
                // Independent invariant check of analytical samples, not a propagation solver.
                for (i, s) in t.samples.0.iter().enumerate() {
                    let [x, y, z] = s.position_m;
                    let e = t.eccentricity;
                    let a = t.semi_major_m;
                    let ellipse = ((x / a) + e).powi(2) + (y / (a * (1. - e * e).sqrt())).powi(2);
                    let ok = compare(ellipse, 1., 1e-12, 1e-12)? && z == 0.;
                    checks.push(trial_result(
                        &format!("{}-ellipse-{i}", t.id),
                        require(ok, "E_COMPARE", "trajectory", "ellipse invariant mismatch"),
                        None,
                        Some(ok),
                    ));
                }
            }
            let a = &f.acceleration;
            let actual = finite(a.g_m3_kg_s2 * a.mass_kg / (a.distance_m * a.distance_m))?;
            require(
                a.mass_kg > 0. && a.distance_m > 0. && a.g_m3_kg_s2 > 0.,
                "E_RANGE",
                "acceleration",
                "positive reference inputs",
            )?;
            let ok = compare(actual, a.expected_m_s2, a.abs_tolerance, a.rel_tolerance)?;
            checks.push(trial_result(
                "analytical-acceleration",
                require(ok, "E_COMPARE", "acceleration", "reference mismatch"),
                None,
                Some(ok),
            ));
        }
        Payload::Context(f) => {
            f.world.validate()?;
            for case in &f.cases.0 {
                let mut resolved = None;
                let result = resolve(&f.world, &f.fields.0, &case.request).and_then(|r| {
                    let result = require(
                        r.sources == case.expected_sources.0,
                        "E_COMPARE",
                        "sources",
                        "resolved source set differs",
                    );
                    resolved = Some(r);
                    result
                });
                let mut check =
                    trial_result(&case.id, result, case.expected_error.as_deref(), None);
                check.resolved = resolved;
                checks.push(check);
            }
        }
        Payload::Trials(f) => {
            for c in &f.cases.0 {
                let check = match c {
                    Trial::Quantity {
                        id,
                        value,
                        unit,
                        semantic,
                        expected_error,
                    } => trial_result(
                        id,
                        convert(*value, unit, semantic).map(|_| ()),
                        expected_error.as_deref(),
                        None,
                    ),
                    Trial::Compare {
                        id,
                        actual,
                        reference,
                        unit,
                        reference_unit,
                        abs,
                        rel,
                        expected_match,
                        expected_error,
                    } => {
                        let mut matched = None;
                        let result = (|| {
                            require(
                                unit == reference_unit,
                                "E_UNIT",
                                "comparison",
                                "unit mismatch",
                            )?;
                            let ok = compare(*actual, *reference, *abs, *rel)?;
                            matched = Some(ok);
                            require(
                                ok == *expected_match,
                                "E_COMPARE",
                                "comparison",
                                "comparator missed expectation",
                            )
                        })();
                        let mut row = trial_result(id, result, expected_error.as_deref(), matched);
                        if matched == Some(false) {
                            row.observed="MISMATCH (expected rejection/test success is not scientific agreement)".into();
                        }
                        check_label(&mut row);
                        row
                    }
                    Trial::Timestamp {
                        id,
                        value,
                        expected_error,
                    } => trial_result(
                        id,
                        value.ticks().map(|_| ()),
                        expected_error.as_deref(),
                        None,
                    ),
                    Trial::Request {
                        id,
                        value,
                        expected_error,
                    } => trial_result(
                        id,
                        request(value).map(|_| ()),
                        expected_error.as_deref(),
                        None,
                    ),
                };
                checks.push(check);
            }
        }
        Payload::Transfer(f) => {
            id(&f.base_revision, "base_revision")?;
            for p in &f.proposals.0 {
                checks.push(trial_result(
                    &p.id,
                    transfer(p),
                    p.expected_error.as_deref(),
                    None,
                ));
            }
        }
    }
    checks.insert(0, trial_result(&f.fixture_id, Ok(()), None, None));
    Ok(checks)
}
fn check_label(_row: &mut Check) {} // Presentation never changes the harness status.
pub fn parse(bytes: &[u8]) -> Result<Fixture> {
    crate::wire::decode(bytes)?;
    require(
        bytes.len() <= 1_048_576,
        "E_BUDGET",
        "document",
        "maximum 1 MiB JSON before parsing",
    )?;
    serde_json::from_slice(bytes).map_err(|e| error("E_SCHEMA", "document", &e.to_string()))
}
