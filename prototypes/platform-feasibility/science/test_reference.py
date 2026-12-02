from reference import reference

def test_independent_reference():
    r=reference()
    assert r["position_error_relative"]<1e-9
    assert r["period_error_relative"]<1e-9
    assert r["max_energy_drift_relative"]<1e-9
    assert r["max_angular_momentum_drift_relative"]<1e-9
