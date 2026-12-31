use crate::{error, require, Result};
use serde::{Deserialize, Serialize};
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct ScientificTime {
    pub seconds: String,
    pub nanos: u32,
    pub epoch: String,
    pub scale: String,
}
impl ScientificTime {
    pub fn new(seconds: i64, nanos: u32) -> Result<Self> {
        let out = Self {
            seconds: seconds.to_string(),
            nanos,
            epoch: "genesis-epoch".into(),
            scale: "coordinate".into(),
        };
        out.ticks()?;
        Ok(out)
    }
    pub fn ticks(&self) -> Result<i128> {
        let n = self.seconds.parse::<i64>().map_err(|_| {
            error(
                "E_CANONICAL_INTEGER",
                "time.seconds",
                "canonical signed i64 string required",
            )
        })?;
        require(
            n.to_string() == self.seconds,
            "E_CANONICAL_INTEGER",
            "time.seconds",
            "noncanonical seconds",
        )?;
        require(
            self.nanos < 1_000_000_000,
            "E_RANGE",
            "time.nanos",
            "fraction must be normalized",
        )?;
        require(
            self.epoch == "genesis-epoch" && self.scale == "coordinate",
            "E_TIME",
            "time",
            "unsupported epoch or scale",
        )?;
        Ok(i128::from(n) * 1_000_000_000 + i128::from(self.nanos))
    }
    pub fn compatible(&self, other: &Self) -> Result<()> {
        self.ticks()?;
        other.ticks()?;
        require(
            self.epoch == other.epoch && self.scale == other.scale,
            "E_TIME",
            "time",
            "epoch/scale mismatch",
        )
    }
    pub fn difference(&self, other: &Self) -> Result<i128> {
        self.compatible(other)?;
        Ok(self.ticks()? - other.ticks()?)
    }
    pub fn add_nanos(&self, delta: i128) -> Result<Self> {
        let n = self
            .ticks()?
            .checked_add(delta)
            .ok_or_else(|| error("E_OVERFLOW", "time", "duration overflow"))?;
        let seconds = i64::try_from(n.div_euclid(1_000_000_000))
            .map_err(|_| error("E_OVERFLOW", "time", "i64 second overflow"))?;
        Self::new(seconds, n.rem_euclid(1_000_000_000) as u32)
    }
    pub fn local_seconds(&self, other: &Self) -> Result<f64> {
        let n = self.difference(other)?;
        require(
            n.abs() <= (1i128 << 20) * 1_000_000_000,
            "E_RANGE",
            "duration",
            "local f64 interval exceeds 2^20 seconds",
        )?;
        Ok(n as f64 / 1e9)
    }
}
#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn huge_age_fine_steps() {
        let a = ScientificTime::new(31_557_600_000_000_000, 0).unwrap();
        for n in [1, 1_000_000] {
            let b = a.add_nanos(n).unwrap();
            let c: ScientificTime =
                serde_json::from_str(&serde_json::to_string(&b).unwrap()).unwrap();
            assert_eq!(c.difference(&a).unwrap(), n);
        }
        assert!(a
            .local_seconds(&ScientificTime::new(0, 0).unwrap())
            .is_err());
    }
    #[test]
    fn normalization_and_limits() {
        let zero = ScientificTime::new(0, 0).unwrap();
        let minus = zero.add_nanos(-1).unwrap();
        assert_eq!(minus.seconds, "-1");
        assert_eq!(minus.nanos, 999_999_999);
        assert_eq!(minus.add_nanos(1).unwrap(), zero);
        assert!(ScientificTime::new(i64::MAX, 999_999_999)
            .unwrap()
            .add_nanos(1)
            .is_err());
        assert!(ScientificTime::new(i64::MIN, 0)
            .unwrap()
            .add_nanos(-1)
            .is_err());
        assert!(zero.add_nanos(i128::MAX).unwrap_err().code == "E_OVERFLOW");
        assert!(ScientificTime::new(0, 1_000_000_000).is_err());
    }
    #[test]
    fn canonical_strings() {
        for text in ["+1", "01", "-0", " 1", "1.0", "9223372036854775808", ""] {
            let mut t = ScientificTime::new(0, 0).unwrap();
            t.seconds = text.into();
            assert!(t.ticks().is_err(), "{text}");
        }
        let mut t = ScientificTime::new(0, 0).unwrap();
        t.scale = "UTC".into();
        assert!(t.ticks().is_err());
    }
}
