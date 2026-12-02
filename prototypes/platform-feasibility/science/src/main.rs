//! Disposable fixed-central-mass velocity-Verlet fixture, in SI units.
use serde::{Deserialize, Serialize};
use std::io::{self, Read};
use std::time::Instant;
const MU: f64 = 1.32712440018e20;
const R: f64 = 149_597_870_700.0;
#[derive(Deserialize)]
#[serde(deny_unknown_fields)]
struct Request {
    steps: u32,
    seed: u32,
}
#[derive(Debug, Serialize, PartialEq)]
struct State {
    steps: u32,
    seed: u32,
    period_s: f64,
    position_m: [f64; 2],
    velocity_m_s: [f64; 2],
    position_error_relative: f64,
    period_error_relative: f64,
    max_energy_drift_relative: f64,
    max_angular_momentum_drift_relative: f64,
}
fn norm(v: [f64; 2]) -> f64 {
    v[0].hypot(v[1])
}
fn acceleration(x: [f64; 2]) -> [f64; 2] {
    let f = -MU / norm(x).powi(3);
    [x[0] * f, x[1] * f]
}
fn integrate(q: &Request) -> Result<State, &'static str> {
    if !(128..=1_000_000).contains(&q.steps) {
        return Err("steps must be in [128, 1000000]");
    }
    let random = q.seed.wrapping_mul(1_664_525).wrapping_add(1_013_904_223);
    let phase = f64::from(random) / 4_294_967_296.0 * std::f64::consts::TAU;
    let initial = [R * phase.cos(), R * phase.sin()];
    let speed = (MU / R).sqrt();
    let mut x = initial;
    let mut v = [-speed * phase.sin(), speed * phase.cos()];
    let period = std::f64::consts::TAU * (R.powi(3) / MU).sqrt();
    let dt = period / f64::from(q.steps);
    let e0 = speed.powi(2) / 2.0 - MU / R;
    let h0 = R * speed;
    let (mut de, mut dh, mut angle) = (0.0_f64, 0.0_f64, 0.0_f64);
    for _ in 0..q.steps {
        let a = acceleration(x);
        let old = x;
        for j in 0..2 {
            x[j] += v[j] * dt + 0.5 * a[j] * dt * dt;
        }
        let next = acceleration(x);
        for j in 0..2 {
            v[j] += 0.5 * (a[j] + next[j]) * dt;
        }
        angle += (old[0] * x[1] - old[1] * x[0]).atan2(old[0] * x[0] + old[1] * x[1]);
        de = de.max(((norm(v).powi(2) / 2.0 - MU / norm(x) - e0) / e0).abs());
        dh = dh.max(((x[0] * v[1] - x[1] * v[0] - h0) / h0).abs());
    }
    let s = State {
        steps: q.steps,
        seed: q.seed,
        period_s: period,
        position_m: x,
        velocity_m_s: v,
        position_error_relative: norm([x[0] - initial[0], x[1] - initial[1]]) / R,
        period_error_relative: (std::f64::consts::TAU / angle - 1.0).abs(),
        max_energy_drift_relative: de,
        max_angular_momentum_drift_relative: dh,
    };
    if !s.position_error_relative.is_finite() || !de.is_finite() {
        return Err("non-finite result");
    }
    Ok(s)
}
fn run() -> Result<(), Box<dyn std::error::Error>> {
    let mut input = String::new();
    io::stdin().take(4097).read_to_string(&mut input)?;
    if input.len() > 4096 {
        return Err("request exceeds 4096 bytes".into());
    }
    let q: Request = serde_json::from_str(&input)?;
    let start = Instant::now();
    let state = integrate(&q)?;
    println!(
        "{}",
        serde_json::json!({"state":state,"runtime_ms":start.elapsed().as_secs_f64()*1000.0})
    );
    Ok(())
}
fn main() {
    if std::env::args().any(|arg| arg == "--delay-test") {
        std::thread::sleep(std::time::Duration::from_secs(10));
    }
    if let Err(e) = run() {
        eprintln!("{e}");
        std::process::exit(2);
    }
}
#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn convergence_conservation_repeatability() {
        let q = Request {
            steps: 4096,
            seed: 42,
        };
        let a = integrate(&q).unwrap();
        let b = integrate(&Request {
            steps: 8192,
            seed: 42,
        })
        .unwrap();
        assert_eq!(a, integrate(&q).unwrap());
        assert!(a.position_error_relative < 6e-6);
        assert!(b.position_error_relative < a.position_error_relative / 3.5);
        assert!(a.max_energy_drift_relative < 1e-10);
        assert!(a.max_angular_momentum_drift_relative < 1e-11);
    }
    #[test]
    fn invalid_requests() {
        assert!(integrate(&Request { steps: 0, seed: 0 }).is_err());
        assert!(integrate(&Request {
            steps: 1_000_001,
            seed: 0
        })
        .is_err());
        assert!(serde_json::from_str::<Request>("{\"steps\":-1,\"seed\":42}").is_err());
        assert!(
            serde_json::from_str::<Request>("{\"steps\":4096,\"seed\":42,\"extra\":0}").is_err()
        );
    }
}
