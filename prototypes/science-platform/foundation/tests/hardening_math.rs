use genesis_foundation::{
    contracts::{transfer, TransferProposal},
    math::*,
    time::{ScientificTime, TimeWire},
};
#[test]
fn equal_invalid_wire_times_are_not_domain_times() {
    let good = ScientificTime::new(0, 0).unwrap();
    let mut bad = good.wire();
    bad.nanos = 1_000_000_000;
    let equal = bad.clone();
    assert_eq!(bad, equal);
    assert!(bad.verified().is_err() && equal.verified().is_err());
    assert!(serde_json::from_value::<ScientificTime>(serde_json::to_value(&bad).unwrap()).is_err());
    let p = Position::new(Vec3::new([1., 2., 3.]).unwrap(), "root", good.clone()).unwrap();
    let d = Displacement::new(Vec3::new([0.; 3]).unwrap(), "root", good).unwrap();
    assert_eq!(p.displaced(&d).unwrap(), p);
}
#[test]
fn frame_time_and_origin_boundaries() {
    let t = ScientificTime::new(0, 0).unwrap();
    let p = Position::new(Vec3::new([-1., 2., 3.]).unwrap(), "root", t.clone()).unwrap();
    assert!(Position::new(Vec3::new([0.; 3]).unwrap(), "bad/frame", t.clone()).is_err());
    let wrong = Displacement::new(Vec3::new([0.; 3]).unwrap(), "other", t.clone()).unwrap();
    assert_eq!(p.displaced(&wrong).unwrap_err().code, "E_FRAME");
    let later =
        Displacement::new(Vec3::new([0.; 3]).unwrap(), "root", t.add_nanos(1).unwrap()).unwrap();
    assert_eq!(p.displaced(&later).unwrap_err().code, "E_TIME");
    for (epoch, scale) in [("other", "coordinate"), ("genesis-epoch", "UTC")] {
        let wire = TimeWire {
            seconds: "0".into(),
            nanos: 0,
            epoch: epoch.into(),
            scale: scale.into(),
        };
        assert_eq!(wire.verified().unwrap_err().code, "E_TIME");
    }
    assert!(project([f64::MAX, 0., 0.], [0.; 3]).is_err());
    assert_eq!(
        project([1e12 + 0.25, -2., 0.], [1e12, 0., 0.]).unwrap(),
        [0.25, -2., 0.]
    );
    // A syntactically valid frame token is not proof of registry membership.
    assert!(Position::new(Vec3::new([0.; 3]).unwrap(), "not-in-registry", t).is_ok());
}
#[test]
fn dimensions_reject_invalid_operands_and_serde() {
    for e in [-128, -17, 17, 127] {
        assert!(Dimension::new([e, 0, 0, 0, 0, 0, 0]).is_err());
        let text = format!("[{e},0,0,0,0,0,0]");
        assert!(serde_json::from_str::<Dimension>(&text).is_err());
    }
    let a = Dimension::new([16; 7]).unwrap();
    let b = Dimension::new([-16; 7]).unwrap();
    assert_eq!(a.combine(b, false).unwrap().exponents(), [0; 7]);
    assert!(a.combine(a, false).is_err());
    assert!(Derived::new(f64::INFINITY, a).is_err());
}
#[test]
fn finite_extremes_and_underflow_policy() {
    assert!(Quantity::<AbsoluteTemperature>::new(-f64::MIN_POSITIVE).is_err());
    assert!(Quantity::<AbsoluteTemperature>::new(0.).is_ok());
    let tiny = f64::from_bits(1);
    assert_eq!(
        Vec3::<Length>::new([tiny, 0., 0.])
            .unwrap()
            .normalized()
            .unwrap()
            .raw(),
        [1., 0., 0.]
    );
    assert_eq!(
        Quantity::<Length>::new(tiny)
            .unwrap()
            .multiply(Quantity::<Ratio>::new(0.5).unwrap())
            .unwrap()
            .value(),
        0.
    );
    assert!(Quantity::<Length>::new(f64::MAX)
        .unwrap()
        .multiply(Quantity::<Ratio>::new(2.).unwrap())
        .is_err());
    assert_eq!(
        Quantity::<Length>::new(1e20)
            .unwrap()
            .checked_add(Quantity::new(1.).unwrap())
            .unwrap()
            .value(),
        1e20
    );
}
#[test]
fn deterministic_exact_time_endpoints() {
    let mut seed = 0x524f525f54494d45u64;
    for _ in 0..512 {
        seed = seed.wrapping_mul(6364136223846793005).wrapping_add(1);
        let sec = (seed as i64) % 1_000_000_000;
        let ns = (seed % 1_000_000_000) as u32;
        let t = ScientificTime::new(sec, ns).unwrap();
        for d in [-1_000_000_001, -1, 0, 1, 1_000_000_001] {
            assert_eq!(t.add_nanos(d).unwrap().add_nanos(-d).unwrap(), t);
        }
    }
    for (sec, ns, d) in [(i64::MIN, 0, -1), (i64::MAX, 999_999_999, 1)] {
        assert_eq!(
            ScientificTime::new(sec, ns)
                .unwrap()
                .add_nanos(d)
                .unwrap_err()
                .code,
            "E_OVERFLOW"
        );
    }
    let age = ScientificTime::new(31_557_600_000_000_000, 0).unwrap();
    assert_eq!(age.add_nanos(1).unwrap().difference(&age).unwrap(), 1);
}
fn proposal(before: [f64; 2], after: [f64; 2], amount: f64) -> TransferProposal {
    TransferProposal {
        id: "transfer".into(),
        from: "source".into(),
        to: "sink".into(),
        species: "water".into(),
        unit: "kg".into(),
        before,
        after,
        amount,
        expected_error: None,
    }
}
#[test]
fn transfers_do_not_hide_overdraft_or_resolution_loss() {
    assert_eq!(
        transfer(&proposal([0., 1.], [0., 1.], 1e-13))
            .unwrap_err()
            .code,
        "E_BALANCE"
    );
    assert_eq!(
        transfer(&proposal([1e20, 1e20], [1e20, 1e20], 1.))
            .unwrap_err()
            .code,
        "E_PRECISION"
    );
    assert!(transfer(&proposal([8., 2.], [7.5, 2.5], 0.5)).is_ok());
    assert!(transfer(&proposal([0., 1e300], [0., 1e300], 0.)).is_ok());
    assert_eq!(
        transfer(&proposal([100., 10.], [95., 16.], 5.))
            .unwrap_err()
            .code,
        "E_BALANCE"
    );
    assert_eq!(
        transfer(&proposal([1., 1.], [1., 1.], -1.))
            .unwrap_err()
            .code,
        "E_RANGE"
    );
}
