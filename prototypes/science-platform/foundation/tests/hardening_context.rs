use genesis_foundation::contracts::*;
fn context() -> ContextFixture {
    let f = parse(include_bytes!("../fixtures/s06-context.json")).unwrap();
    let Payload::Context(c) = f.payload else {
        panic!()
    };
    c
}
#[test]
fn legacy_ids_cannot_shadow_subject_or_null_mass_entity() {
    let mut c = context();
    let q = c
        .cases
        .0
        .iter()
        .find(|x| x.id == "automatic")
        .unwrap()
        .request
        .clone();
    c.fields.0[0].id = q.subject.clone();
    assert_eq!(
        resolve(&c.world, &c.fields.0, &q).unwrap_err().code,
        "E_ID_COLLISION"
    );
    let mut anchor = c.world.entities.0[0].clone();
    anchor.id = "anchor".into();
    anchor.state_id = "anchor-state".into();
    anchor.mass_kg = None;
    c.world.entities.0.push(anchor);
    c.fields.0[0].id = "anchor".into();
    assert_eq!(
        resolve(&c.world, &c.fields.0, &q).unwrap_err().code,
        "E_ID_COLLISION"
    );
}
#[test]
fn legacy_duplicate_context_lists_reject() {
    let c = context();
    let mut q = c
        .cases
        .0
        .iter()
        .find(|x| x.id == "automatic")
        .unwrap()
        .request
        .clone();
    q.excluded = List(vec!["moon".into(), "moon".into()]);
    assert_eq!(
        resolve(&c.world, &c.fields.0, &q).unwrap_err().code,
        "E_DUPLICATE"
    );
    q.excluded = List(vec![]);
    q.required = List(vec!["star".into(), "star".into()]);
    assert_eq!(
        resolve(&c.world, &c.fields.0, &q).unwrap_err().code,
        "E_DUPLICATE"
    );
}
#[test]
fn legacy_unknown_effect_cannot_authorize_subject_generated_field() {
    let mut c = context();
    let q = c
        .cases
        .0
        .iter()
        .find(|x| x.id == "automatic")
        .unwrap()
        .request
        .clone();
    c.fields.0[0].source_id = q.subject.clone();
    assert_eq!(
        resolve(&c.world, &c.fields.0, &q).unwrap_err().code,
        "E_SELF_SOURCE"
    );
}
