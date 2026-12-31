use genesis_foundation::{
    contracts::{parse, Payload},
    effects::{self, EffectCase, EffectFixture},
};
fn fixture() -> EffectFixture {
    serde_json::from_slice(include_bytes!(
        "../fixtures/extensions/s10-missing-entity-v2.json"
    ))
    .unwrap()
}
fn missing(case: &EffectCase, f: &EffectFixture) {
    let before = serde_json::to_vec(&(case, &f.payload.data.world)).unwrap();
    let e =
        effects::resolve(&f.payload.data.world, &case.contributors.0, &case.request).unwrap_err();
    assert_eq!(e.code, "E_MISSING");
    assert_eq!(e.path, "contribution.entity_id");
    assert!(e.context.contains("absent-entity") && e.context.contains("contribution"));
    assert_eq!(
        before,
        serde_json::to_vec(&(case, &f.payload.data.world)).unwrap()
    );
}
fn cases(prefix: &str) {
    let f = fixture();
    let selected: Vec<_> = f
        .payload
        .data
        .cases
        .0
        .iter()
        .filter(|c| c.id.starts_with(prefix))
        .collect();
    assert!(!selected.is_empty());
    for c in selected {
        missing(c, &f);
    }
}
#[test]
fn explicit_single_reference_rejects() {
    cases("final-a-");
}
#[test]
fn explicit_later_pair_rejects_before_overlap() {
    cases("final-b-");
}
#[test]
fn automatic_candidate_rejects_before_sort() {
    cases("final-c-");
}
#[test]
fn hybrid_nonexplicit_nonexcluded_candidate_rejects_before_sort() {
    let f = fixture();
    let c = f
        .payload
        .data
        .cases
        .0
        .iter()
        .find(|c| c.id.starts_with("final-d-"))
        .unwrap();
    let bad = c
        .contributors
        .0
        .iter()
        .find(|c| c.entity_id == "absent-entity")
        .unwrap();
    assert!(!c.request.explicit.0.contains(&bad.id) && !c.request.excluded.0.contains(&bad.id));
    missing(c, &f);
}
#[test]
fn input_and_id_order_do_not_bypass_membership() {
    cases("final-e-");
}
#[test]
fn excluded_and_unselected_references_always_belong_to_snapshot() {
    cases("final-f-");
}
#[test]
fn original_effect_results_and_immutability_are_preserved() {
    let f: EffectFixture = serde_json::from_slice(include_bytes!(
        "../fixtures/extensions/s09-effect-context-v2.json"
    ))
    .unwrap();
    let before = serde_json::to_vec(&f).unwrap();
    let checks = effects::validate(&f).unwrap();
    assert_eq!(checks.len(), 41);
    assert!(checks.iter().all(|c| c.status == "PASS"));
    assert_eq!(before, serde_json::to_vec(&f).unwrap());
}
#[test]
fn snapshot_scope_precedes_reference_membership() {
    let mut f = fixture();
    let c = &mut f.payload.data.cases.0[0];
    c.request.world_id = "other-world".into();
    assert_eq!(
        effects::resolve(&f.payload.data.world, &c.contributors.0, &c.request)
            .unwrap_err()
            .code,
        "E_CONTEXT"
    );
}
#[test]
fn adjacent_legacy_field_reference_is_checked() {
    let f = parse(include_bytes!("../fixtures/s06-context.json")).unwrap();
    let Payload::Context(mut c) = f.payload else {
        panic!()
    };
    c.fields.0[0].source_id = "absent-entity".into();
    assert_eq!(
        genesis_foundation::contracts::resolve(&c.world, &c.fields.0, &c.cases.0[0].request)
            .unwrap_err()
            .code,
        "E_MISSING"
    );
}
