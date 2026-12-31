use genesis_foundation::{contracts::*, math::*, time::ScientificTime};
#[test]
fn nested_aggregates_and_multiple_field_views_count_once() {
    let Payload::World(w) = fixture("s04-composite").payload else {
        panic!()
    };
    let mut q = ContextRequest {
        subject: "hypothetical-ecology".into(),
        mode: ContextMode::Explicit,
        explicit: List(vec!["planet".into(), "ocean-1".into()]),
        excluded: List(vec![]),
        override_policy: None,
        required: List(vec![]),
        time: w.time.clone(),
        frame: "root".into(),
        budget: Budget {
            max_sources: 64,
            max_samples: 256,
            max_work: 10000,
        },
    };
    assert_eq!(resolve(&w, &[], &q).unwrap_err().code, "E_DOUBLE_COUNT");
    q.mode = ContextMode::Automatic;
    q.explicit = List(vec![]);
    assert_eq!(resolve(&w, &[], &q).unwrap().sources, vec!["planet"]);
    q.mode = ContextMode::Hybrid;
    q.explicit = List(vec!["ocean-1".into()]);
    q.override_policy = Some("prefer_explicit".into());
    let r = resolve(&w, &[], &q).unwrap();
    assert!(r.sources.contains(&"ocean-1".into()));
    assert!(!r.sources.contains(&"planet".into()) && !r.sources.contains(&"ocean".into()));
    let Payload::Context(mut c) = fixture("s06-context").payload else {
        panic!()
    };
    let mut second = c.fields.0[0].clone();
    second.id = "star-field-2".into();
    c.fields.0.push(second);
    let q = &c.cases.0.iter().find(|x| x.id == "hybrid").unwrap().request;
    assert_eq!(
        resolve(&c.world, &c.fields.0, q).unwrap().sources,
        vec!["star-field", "unknown-field"]
    );
}
fn fixture(name: &str) -> Fixture {
    parse(
        &std::fs::read(format!(
            "{}/fixtures/{name}.json",
            env!("CARGO_MANIFEST_DIR")
        ))
        .unwrap(),
    )
    .unwrap()
}
#[test]
fn immutable_registry_and_contract_requests() {
    let f = fixture("s01-solar");
    let Payload::World(w) = f.payload else {
        panic!()
    };
    let before = serde_json::to_string(&w).unwrap();
    let r = Registry::new(w).unwrap();
    assert_eq!(r.definition().entity_ids.0.len(), 6);
    assert_eq!(r.snapshot().revision, "r1");
    assert_eq!(r.snapshot().state_refs.0.len(), 6);
    assert_eq!(r.entity("moon").unwrap().id, "moon");
    assert!(r.entity("missing").is_err());
    assert_eq!(before, serde_json::to_string(r.world()).unwrap());
    let Payload::Trials(t) = fixture("s07-trials").payload else {
        panic!()
    };
    for case in t.cases.0 {
        if let Trial::Request {
            value,
            expected_error,
            ..
        } = case
        {
            let before = serde_json::to_string(&value).unwrap();
            let result = request(&value);
            assert_eq!(before, serde_json::to_string(&value).unwrap());
            if expected_error.is_none() {
                let out = result.unwrap();
                assert_eq!(out.status, "unavailable");
                assert_eq!(out.base_revision, value.base_revision);
            }
        }
    }
}

#[test]
fn scenario_and_event_are_noncommitting_descriptors() {
    let t = ScientificTime::new(0, 0).unwrap().wire();
    let q = ScenarioRequest {
        scenario_id: "scenario-1".into(),
        base_revision: "r1".into(),
        model_id: "fixture-model".into(),
        model_version: "1".into(),
        validity: Validity {
            from: t.clone(),
            until: t.clone(),
        },
        budget: Budget {
            max_sources: 8,
            max_samples: 32,
            max_work: 1000,
        },
        evidence: "synthetic-fixture".into(),
    };
    assert_eq!(scenario(&q).unwrap_err().code, "E_UNSUPPORTED");
    let mut e = EventCandidate {
        id: "event-1".into(),
        base_revision: "r1".into(),
        time: t,
        kind: "fixture-candidate".into(),
        evidence: "synthetic-fixture".into(),
    };
    assert!(event(&e).is_ok());
    e.kind = "actual-collision".into();
    assert_eq!(event(&e).unwrap_err().code, "E_UNSUPPORTED");
}
#[test]
fn immutable_context_and_explicit_sources() {
    let Payload::Context(c) = fixture("s06-context").payload else {
        panic!()
    };
    let before = serde_json::to_string(&c).unwrap();
    for case in &c.cases.0 {
        let result = resolve(&c.world, &c.fields.0, &case.request);
        match &case.expected_error {
            Some(code) => assert_eq!(result.unwrap_err().code, code),
            None => assert_eq!(result.unwrap().sources, case.expected_sources.0),
        }
    }
    assert_eq!(before, serde_json::to_string(&c).unwrap());
}
#[test]
fn transfer_proposals_do_not_commit() {
    let Payload::Transfer(t) = fixture("s08-transfer").payload else {
        panic!()
    };
    let before = serde_json::to_string(&t).unwrap();
    assert!(transfer(&t.proposals.0[0]).is_ok());
    assert_eq!(transfer(&t.proposals.0[1]).unwrap_err().code, "E_BALANCE");
    assert_eq!(before, serde_json::to_string(&t).unwrap());
}
#[test]
fn deterministic_time_properties() {
    for sec in [-1000000, -1, 0, 1, 1000000, i64::MAX - 1, i64::MIN + 1] {
        for nanos in [0, 1, 999999999] {
            let t = ScientificTime::new(sec, nanos).unwrap();
            for d in [-1000000001, -1, 0, 1, 1000000001] {
                let target = t.ticks().unwrap() + d;
                if target < i128::from(i64::MIN) * 1_000_000_000
                    || target > i128::from(i64::MAX) * 1_000_000_000 + 999_999_999
                {
                    assert_eq!(t.add_nanos(d).unwrap_err().code, "E_OVERFLOW");
                    continue;
                }
                let later = t.add_nanos(d).unwrap();
                assert_eq!(later.difference(&t).unwrap(), d);
                assert_eq!(later.add_nanos(-d).unwrap(), t);
            }
        }
    }
}
#[test]
fn dimensional_properties_and_finite_ranges() {
    for v in [-100., -1., 0., 1., 100.] {
        let q = Quantity::<Length>::new(v).unwrap();
        assert_eq!(q.checked_add(Quantity::new(0.).unwrap()).unwrap(), q);
        let a = Vec3::<Length>::new([v, 1., -2.]).unwrap();
        assert!(a.normalized().unwrap().norm().unwrap() - 1. < 1e-12);
    }
    assert!(compare(0., 0., f64::NAN, 0.).is_err());
    assert!(convert(f64::MAX, "km", "length").is_err());
    assert!(Vec3::<Length>::new([f64::MAX, 0., 0.])
        .unwrap()
        .dot(Vec3::<Length>::new([2., 0., 0.]).unwrap())
        .is_err());
}
#[test]
fn source_frames_and_unknown_state_reject() {
    let Payload::World(mut w) = fixture("s01-solar").payload else {
        panic!()
    };
    w.frame.orientation = "rotating".into();
    assert_eq!(w.validate().unwrap_err().code, "E_FRAME");
    let Payload::World(mut w) = fixture("s04-composite").payload else {
        panic!()
    };
    w.relationships.0.push(Relationship {
        from: "planet".into(),
        to: "ocean".into(),
        relation: "component_of".into(),
    });
    assert_eq!(w.validate().unwrap_err().code, "E_RELATION");
}
