//! V2 fixture contribution accounting. Descriptor selection, never force addition.
use crate::{
    contracts::{id, valid_at, Budget, ContextMode, List, Validity, World},
    error, require,
    time::TimeWire,
    Result,
};
use serde::{Deserialize, Deserializer, Serialize};
use std::collections::{BTreeMap, BTreeSet};
fn required<'de, T: Deserialize<'de>, D: Deserializer<'de>>(
    d: D,
) -> std::result::Result<T, D::Error> {
    T::deserialize(d)
}
macro_rules! dto{($name:ident{$($key:ident:$typ:ty),*$(,)?})=>{#[derive(Debug,Clone,Serialize,Deserialize)]#[serde(deny_unknown_fields)]pub struct $name{$(#[serde(deserialize_with="required")]pub $key:$typ),*}};}
dto!(EffectFixture {
    schema_version: u32,
    fixture_id: String,
    evidence: String,
    provenance: String,
    payload: EffectPayload
});
dto!(EffectPayload {
    kind: String,
    data: EffectCases
});
dto!(EffectCases{world:World,cases:List<EffectCase>});
dto!(EffectCase{id:String,contributors:List<Contribution>,request:EffectRequest,expected_sources:List<String>,expected_error:Option<String>});
dto!(Contribution {
    id: String,
    entity_id: String,
    representation_id: String,
    model_id: String,
    model_version: String,
    effect: Effect,
    role: Role,
    coverage: Coverage,
    frame: String,
    validity: Validity,
    value: FieldValue
});
dto!(Coverage {
    inventory_id: String,
    region_id: String,
    scope: Scope
});
dto!(EffectRequest{world_id:String,timeline_id:String,base_revision:String,subject:String,operation:String,mode:ContextMode,explicit:List<String>,excluded:List<String>,required:List<String>,allow_subject_inputs:bool,time:TimeWire,frame:String,budget:Budget});
#[derive(Debug, Clone, Copy, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum Effect {
    GravitationalAcceleration,
    MagneticFluxDensity,
    ThermalIrradiance,
    Unavailable,
}
#[derive(Debug, Clone, Copy, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum Role {
    ResolvedEntity,
    PrescribedField,
    Aggregate,
    SubjectInput,
}
#[derive(Debug, Clone, Copy, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum Scope {
    Entity,
    Subtree,
    Independent,
}
#[derive(Debug, Clone, Serialize, Deserialize)]
#[serde(tag = "type", rename_all = "snake_case", deny_unknown_fields)]
pub enum FieldValue {
    Vector { components: [f64; 3], unit: String },
    Scalar { value: f64, unit: String },
    Unknown { unit: String },
}
impl FieldValue {
    fn unit(&self) -> &str {
        match self {
            Self::Vector { unit, .. } | Self::Scalar { unit, .. } | Self::Unknown { unit } => unit,
        }
    }
    fn known(&self) -> bool {
        !matches!(self, Self::Unknown { .. })
    }
}
#[derive(Debug, Clone, Serialize)]
pub struct Resolution {
    pub status: &'static str,
    pub world_id: String,
    pub timeline_id: String,
    pub revision: String,
    pub sources: Vec<String>,
    pub included: Vec<Contribution>,
    pub excluded: BTreeMap<String, String>,
    pub unknown: Vec<String>,
    pub scientific_operation: &'static str,
}
fn unique(items: &[String], path: &str) -> Result<BTreeSet<String>> {
    let mut set = BTreeSet::new();
    for item in items {
        id(item, path)?;
        require(
            set.insert(item.clone()),
            "E_DUPLICATE",
            path,
            "duplicate source key",
        )?;
    }
    Ok(set)
}
fn ancestors(w: &World) -> BTreeMap<String, BTreeSet<String>> {
    let mut result = BTreeMap::new();
    for e in &w.entities.0 {
        let mut found = BTreeSet::new();
        let mut pending = vec![e.id.clone()];
        while let Some(current) = pending.pop() {
            for r in &w.relationships.0 {
                if r.relation == "component_of" && r.from == current && found.insert(r.to.clone()) {
                    pending.push(r.to.clone());
                }
            }
        }
        result.insert(e.id.clone(), found);
    }
    result
}
fn overlap(
    a: &Contribution,
    b: &Contribution,
    parents: &BTreeMap<String, BTreeSet<String>>,
) -> Result<bool> {
    let a_parents = entity_parents(parents, a)?;
    let b_parents = entity_parents(parents, b)?;
    if a.effect != b.effect {
        return Ok(false);
    }
    let same = a.entity_id == b.entity_id;
    let ap = b_parents.contains(&a.entity_id) && a.coverage.scope == Scope::Subtree;
    let bp = a_parents.contains(&b.entity_id) && b.coverage.scope == Scope::Subtree;
    if !same && !ap && !bp {
        return Ok(false);
    }
    require(
        a.coverage.inventory_id == b.coverage.inventory_id
            && a.coverage.region_id == b.coverage.region_id,
        "E_COVERAGE",
        "coverage",
        "same-effect physical/aggregate coverage is ambiguous",
    )?;
    Ok(true)
}
fn entity_parents<'a>(
    parents: &'a BTreeMap<String, BTreeSet<String>>,
    c: &Contribution,
) -> Result<&'a BTreeSet<String>> {
    parents.get(&c.entity_id).ok_or_else(|| {
        error(
            "E_MISSING",
            "contribution.entity_id",
            &format!(
                "contribution {} references absent entity {} in the selected snapshot",
                c.id, c.entity_id
            ),
        )
    })
}
fn source<'a>(map: &BTreeMap<String, &'a Contribution>, key: &str) -> Result<&'a Contribution> {
    map.get(key).copied().ok_or_else(|| {
        error(
            "E_MISSING",
            "source.key",
            &format!("source {key} is unavailable"),
        )
    })
}
fn contributor(w: &World, c: &Contribution, q: &EffectRequest) -> Result<()> {
    for x in [
        &c.id,
        &c.entity_id,
        &c.representation_id,
        &c.model_id,
        &c.coverage.inventory_id,
        &c.coverage.region_id,
    ] {
        id(x, "contribution.identity")?;
    }
    require(
        w.entities.0.iter().any(|e| e.id == c.entity_id),
        "E_MISSING",
        "contribution.entity_id",
        "missing physical entity",
    )?;
    require(
        c.model_id == "fixture-effects" && c.model_version == "2",
        "E_MODEL",
        "contribution.model",
        "fixture model/version only",
    )?;
    require(
        c.frame == q.frame,
        "E_FRAME",
        "contribution.frame",
        "frame mismatch",
    )?;
    valid_at(&c.validity, &q.time)?;
    let (unit, inventory) = match c.effect {
        Effect::GravitationalAcceleration => ("m/s2", "mass"),
        Effect::MagneticFluxDensity => ("T", "magnetic-source"),
        Effect::ThermalIrradiance => ("W/m2", "luminosity"),
        Effect::Unavailable => {
            return Err(error(
                "E_EFFECT",
                "contribution.effect",
                "effect capability unavailable",
            ))
        }
    };
    require(
        c.value.unit() == unit,
        "E_UNIT",
        "contribution.value",
        "effect-specific quantity/unit required",
    )?;
    require(
        c.coverage.inventory_id == inventory,
        "E_COVERAGE",
        "coverage.inventory_id",
        "unsupported inventory/effect mapping",
    )?;
    require(
        c.coverage.region_id == "local-fixture",
        "E_COVERAGE",
        "coverage.region_id",
        "only the declared uniform local fixture region is supported",
    )?;
    match &c.value {
        FieldValue::Vector { components, .. } => {
            require(
                c.effect != Effect::ThermalIrradiance,
                "E_UNIT",
                "contribution.value",
                "thermal irradiance scalar required",
            )?;
            for x in components {
                crate::math::finite(*x)?;
            }
        }
        FieldValue::Scalar { value, .. } => {
            require(
                c.effect == Effect::ThermalIrradiance,
                "E_UNIT",
                "contribution.value",
                "vector effect requires vector value",
            )?;
            crate::math::finite(*value)?;
        }
        FieldValue::Unknown { .. } => {}
    }
    if c.entity_id == q.subject {
        require(
            c.effect != Effect::GravitationalAcceleration,
            "E_SELF_SOURCE",
            "contribution.entity_id",
            "external gravity excludes self contribution",
        )?;
        require(
            c.role == Role::SubjectInput && q.allow_subject_inputs,
            "E_ROLE",
            "contribution.role",
            "subject-generated descriptor needs explicit supported subject-input policy",
        )?;
    } else {
        require(
            c.role != Role::SubjectInput,
            "E_ROLE",
            "contribution.role",
            "subject-input role requires the subject entity",
        )?;
    }
    if c.role == Role::Aggregate {
        require(
            c.coverage.scope == Scope::Subtree,
            "E_COVERAGE",
            "coverage.scope",
            "aggregate requires declared subtree inventory",
        )?;
    }
    Ok(())
}
pub fn resolve(w: &World, items: &[Contribution], q: &EffectRequest) -> Result<Resolution> {
    w.validate()?;
    require(
        q.world_id == w.world_id && q.timeline_id == w.timeline_id && q.base_revision == w.revision,
        "E_CONTEXT",
        "context.scope",
        "world/timeline/revision mismatch",
    )?;
    require(
        q.operation == "inspect-effects",
        "E_UNSUPPORTED",
        "context.operation",
        "descriptor inspection only; no force engine",
    )?;
    require(
        q.frame == w.frame.id,
        "E_FRAME",
        "context.frame",
        "frame mismatch",
    )?;
    require(
        q.time == w.time,
        "E_TIME",
        "context.time",
        "snapshot time mismatch",
    )?;
    q.time.ticks()?;
    require(
        w.entities.0.iter().any(|e| e.id == q.subject),
        "E_MISSING",
        "context.subject",
        "subject unavailable",
    )?;
    require(
        (1..=64).contains(&q.budget.max_sources)
            && (1..=256).contains(&q.budget.max_samples)
            && (1..=100000).contains(&q.budget.max_work),
        "E_BUDGET",
        "budget",
        "bounded descriptors required",
    )?;
    require(
        items.len() <= 64,
        "E_BUDGET",
        "contributors",
        "maximum 64 fixture contributors",
    )?;
    let mut map = BTreeMap::new();
    let mut representations = BTreeSet::new();
    for c in items {
        id(&c.id, "contribution.id")?;
        require(
            !w.entities.0.iter().any(|e| e.id == c.id),
            "E_ID_COLLISION",
            "contribution.id",
            "contribution key collides with entity, including subject/massless entity",
        )?;
        require(
            map.insert(c.id.clone(), c).is_none(),
            "E_DUPLICATE",
            "contributors",
            "duplicate contribution key",
        )?;
        require(
            representations.insert(&c.representation_id),
            "E_DUPLICATE",
            "representation_id",
            "ambiguous duplicate representation key",
        )?;
    }
    let parents = ancestors(w);
    // Every supplied entity reference belongs to this snapshot, even when the
    // descriptor is excluded or unselected. Other contributor validation keeps
    // its existing selection-dependent semantics. Preparation precedes every
    // coverage comparison and priority-key calculation; iteration is ID-stable.
    for c in map.values() {
        id(&c.entity_id, "contribution.entity_id")?;
        entity_parents(&parents, c)?;
    }
    let explicit = unique(&q.explicit.0, "explicit")?;
    let exclusions = unique(&q.excluded.0, "excluded")?;
    let required = unique(&q.required.0, "required")?;
    for k in explicit.iter().chain(&exclusions).chain(&required) {
        require(
            map.contains_key(k),
            "E_MISSING",
            "source.key",
            "source/coverage unavailable",
        )?;
    }
    require(
        explicit.is_disjoint(&exclusions),
        "E_CONTEXT",
        "context",
        "ambiguous inclusion/exclusion",
    )?;
    require(
        q.mode != ContextMode::Automatic || explicit.is_empty(),
        "E_CONTEXT",
        "context.mode",
        "automatic cannot override",
    )?;
    let mut selected = explicit.clone();
    let mut excluded: BTreeMap<String, String> = exclusions
        .iter()
        .map(|s| (s.clone(), "explicit exclusion".into()))
        .collect();
    for a in &explicit {
        contributor(w, source(&map, a)?, q)?;
        for b in &explicit {
            if a < b {
                require(
                    !overlap(source(&map, a)?, source(&map, b)?, &parents)?,
                    "E_DOUBLE_COUNT",
                    "explicit",
                    "same effect and physical accounting contribution counted twice",
                )?;
            }
        }
    }
    if q.mode != ContextMode::Explicit {
        let mut ordered: Vec<_> = map
            .iter()
            .filter(|(s, _)| !explicit.contains(*s) && !exclusions.contains(*s))
            .map(|(key, c)| {
                Ok((
                    usize::from(c.role != Role::Aggregate),
                    entity_parents(&parents, c)?.len(),
                    usize::from(c.role != Role::ResolvedEntity),
                    key.clone(),
                ))
            })
            .collect::<Result<Vec<_>>>()?;
        ordered.sort();
        for (_, _, _, key) in ordered {
            contributor(w, source(&map, &key)?, q)?;
            let mut reason = None;
            for old in &selected {
                if overlap(source(&map, &key)?, source(&map, old)?, &parents)? {
                    reason = Some(format!(
                        "same-effect accounting overlap with {old}; explicit/aggregate precedence"
                    ));
                    break;
                }
            }
            if let Some(reason) = reason {
                excluded.insert(key, reason);
            } else {
                selected.insert(key);
            }
        }
    }
    for key in &selected {
        contributor(w, source(&map, key)?, q)?;
    }
    let unknown: Vec<_> = selected
        .iter()
        .map(|s| Ok((s.clone(), source(&map, s)?.value.known())))
        .collect::<Result<Vec<_>>>()?
        .into_iter()
        .filter_map(|(key, known)| (!known).then_some(key))
        .collect();
    for key in &required {
        require(
            selected.contains(key),
            "E_MISSING",
            "required",
            "required source excluded",
        )?;
        require(
            !unknown.contains(key),
            "E_UNKNOWN",
            "required",
            "required field is unknown, never zero",
        )?;
    }
    require(
        selected.len() <= q.budget.max_sources as usize,
        "E_BUDGET",
        "sources",
        "required source budget exceeded",
    )?;
    for key in map.keys() {
        if !selected.contains(key) {
            excluded
                .entry(key.clone())
                .or_insert("not selected by explicit context".into());
        }
    }
    Ok(Resolution {
        status: "DESCRIPTORS_ONLY",
        world_id: w.world_id.clone(),
        timeline_id: w.timeline_id.clone(),
        revision: w.revision.clone(),
        sources: selected.iter().cloned().collect(),
        included: selected
            .iter()
            .map(|s| source(&map, s).cloned())
            .collect::<Result<Vec<_>>>()?,
        excluded,
        unknown,
        scientific_operation: "NOT IMPLEMENTED: no vector sum, force calculation or state update",
    })
}
pub fn validate(f: &EffectFixture) -> Result<Vec<crate::contracts::Check>> {
    require(
        f.schema_version == 2 && f.payload.kind == "effect_context",
        "E_VERSION",
        "fixture",
        "explicit v2 effect-context extension required",
    )?;
    id(&f.fixture_id, "fixture.id")?;
    require(
        f.evidence == "synthetic-fixture" && !f.provenance.is_empty(),
        "E_EVIDENCE",
        "fixture",
        "synthetic descriptor provenance required",
    )?;
    f.payload.data.world.validate()?;
    require(
        !f.payload.data.cases.0.is_empty(),
        "E_MISSING",
        "cases",
        "nonempty effect fixture required",
    )?;
    let mut out = Vec::new();
    let mut case_ids = BTreeSet::new();
    for case in &f.payload.data.cases.0 {
        id(&case.id, "case.id")?;
        require(
            case_ids.insert(&case.id),
            "E_DUPLICATE",
            "cases",
            "duplicate fixture case ID",
        )?;
        let mut resolution = None;
        let result =
            resolve(&f.payload.data.world, &case.contributors.0, &case.request).and_then(|r| {
                let ok = r.sources == case.expected_sources.0;
                resolution = Some(r);
                require(ok, "E_COMPARE", "sources", "source set mismatch")
            });
        let mut check =
            crate::contracts::trial_result(&case.id, result, case.expected_error.as_deref(), None);
        check.effect_resolution = resolution;
        out.push(check);
    }
    Ok(out)
}
