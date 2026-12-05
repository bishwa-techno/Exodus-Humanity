use serde_json::{json, Value};
use std::collections::VecDeque;

pub fn summarize(samples: &[f64]) -> Value {
    if samples.is_empty() {
        return Value::Null;
    }
    let mut sorted = samples.to_vec();
    sorted.sort_by(f64::total_cmp);
    let median = sorted[sorted.len() / 2];
    json!({"samples":samples.len(),"median_fps":1000.0/median,
        "p95_frame_ms":sorted[(sorted.len() as f64*0.95).ceil() as usize-1],
        "frame_drops_over_50ms":samples.iter().filter(|x|**x>50.0).count()})
}
#[derive(Default)]
pub struct Metrics {
    pub callbacks: u64,
    pub submitted: u64,
    pub skipped: u64,
    pub reconfigured: u64,
    pub zero_size: u64,
    pub interrupted: bool,
    samples: VecDeque<(f64, f64)>,
    input: VecDeque<f64>,
}
impl Metrics {
    pub fn record(
        &mut self,
        outcome: u32,
        age_s: f64,
        dt_ms: Option<f64>,
    ) -> Result<(), &'static str> {
        if !(1..=7).contains(&outcome) {
            return Err("unknown frame outcome");
        }
        self.callbacks += 1;
        if outcome <= 2 {
            self.submitted += 1;
        } else {
            self.skipped += 1;
        }
        if outcome == 2 || outcome == 5 {
            self.reconfigured += 1;
        }
        if outcome == 6 {
            self.zero_size += 1;
        }
        if let Some(dt) = dt_ms {
            if (30.0..=330.0).contains(&age_s) && dt.is_finite() && dt > 0.0 {
                if self.samples.len() == 18_000 {
                    self.samples.pop_front();
                }
                self.samples.push_back((age_s, dt));
            }
        }
        Ok(())
    }
    pub fn input_proxy(&mut self, ms: f64) {
        if ms.is_finite() && ms >= 0.0 {
            if self.input.len() == 256 {
                self.input.pop_front();
            }
            self.input.push_back(ms);
        }
    }
    pub fn report(&self, age_s: f64) -> Value {
        let all: Vec<_> = self.samples.iter().map(|x| x.1).collect();
        let early: Vec<_> = self
            .samples
            .iter()
            .filter(|x| x.0 < 90.0)
            .map(|x| x.1)
            .collect();
        let late: Vec<_> = self
            .samples
            .iter()
            .filter(|x| x.0 >= 270.0)
            .map(|x| x.1)
            .collect();
        json!({"frames":{"callbacks":self.callbacks,"submitted_frames":self.submitted,"skipped_frames":self.skipped,"reconfigured_frames":self.reconfigured,"zero_size_skips":self.zero_size,"displayed_frames":Value::Null},
            "warmup_s":30,"measurement_s":(age_s-30.0).clamp(0.0,300.0),"required_measurement_s":300,
            "benchmark_status":if self.interrupted {"INVALID_INTERRUPTED"} else if age_s>=330.0&&!all.is_empty(){"RECORDED_REQUIRES_DEVICE_REVIEW"}else{"NOT RUN"},
            "cadence":summarize(&all),"early":summarize(&early),"late":summarize(&late),"input_to_next_native_callback_ms":self.input,
            "metric_source":"native worker callback cadence, not GPU/display or touch-to-photon","thermal_temperature_c":Value::Null})
    }
}
#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn skips_and_submissions_are_distinct() {
        let mut m = Metrics::default();
        for n in 1..=6 {
            m.record(n, 31.0, Some(16.0)).unwrap();
        }
        let r = m.report(31.0);
        assert_eq!(r["frames"]["submitted_frames"], 2);
        assert_eq!(r["frames"]["skipped_frames"], 4);
        assert_eq!(r["frames"]["reconfigured_frames"], 2);
        assert!(r["frames"]["displayed_frames"].is_null());
        assert!(m.record(0, 31.0, None).is_err());
    }
    #[test]
    fn measurement_window_and_interruption() {
        let mut m = Metrics::default();
        m.record(1, 20.0, Some(16.0)).unwrap();
        assert!(m.report(20.0)["cadence"].is_null());
        m.record(1, 31.0, Some(16.0)).unwrap();
        m.record(1, 329.0, Some(51.0)).unwrap();
        assert_eq!(
            m.report(331.0)["benchmark_status"],
            "RECORDED_REQUIRES_DEVICE_REVIEW"
        );
        m.interrupted = true;
        assert_eq!(m.report(331.0)["benchmark_status"], "INVALID_INTERRUPTED");
    }
    #[test]
    fn bounded_samples_and_percentiles() {
        let mut m = Metrics::default();
        for _ in 0..20_000 {
            m.record(1, 100.0, Some(16.0)).unwrap();
        }
        for _ in 0..300 {
            m.input_proxy(4.0);
        }
        assert_eq!(m.samples.len(), 18_000);
        assert_eq!(m.input.len(), 256);
        assert_eq!(
            summarize(&[10.0, 20.0, 30.0, 40.0, 60.0])["p95_frame_ms"],
            60.0
        );
    }
}
