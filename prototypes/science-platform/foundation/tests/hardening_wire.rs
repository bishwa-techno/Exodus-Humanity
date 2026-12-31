use genesis_foundation::{contracts::*, wire};
fn solar() -> serde_json::Value {
    serde_json::from_slice(
        &std::fs::read(format!(
            "{}/fixtures/s01-solar.json",
            env!("CARGO_MANIFEST_DIR")
        ))
        .unwrap(),
    )
    .unwrap()
}
#[test]
fn reported_structural_types_reject_but_semantics_are_separate() {
    let mut f = solar();
    f["provenance"] = serde_json::json!(123);
    assert!(wire::decode(&serde_json::to_vec(&f).unwrap()).is_err());
    let mut f = solar();
    f["payload"]["data"]["entities"][0]["provenance"] = serde_json::json!(123);
    assert!(wire::decode(&serde_json::to_vec(&f).unwrap()).is_err());
    let mut f = solar();
    f["payload"]["data"]["entities"][0]["representation"] =
        serde_json::json!({"type":"layered","layer_ids":["missing"]});
    let decoded = wire::decode(&serde_json::to_vec(&f).unwrap()).unwrap();
    let typed: Fixture = serde_json::from_value(decoded).unwrap();
    let Payload::World(w) = typed.payload else {
        panic!()
    };
    assert_eq!(Registry::new(w).err().unwrap().code, "E_MISSING");
}
#[test]
fn generic_json_tree_preserves_declared_f64_value() {
    let raw = serde_json::to_vec(&solar()).unwrap();
    let f = wire::decode(&raw).unwrap();
    assert_eq!(
        f["payload"]["data"]["entities"][0]["mass_kg"]
            .as_f64()
            .unwrap(),
        1e20
    );
}
