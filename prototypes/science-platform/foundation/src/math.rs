//! Semantic operations reject incompatible types at compile time.
//!
//! ```compile_fail
//! use genesis_foundation::math::*;
//! let e=Quantity::<Energy>::new(1.).unwrap();
//! let t=Quantity::<Torque>::new(1.).unwrap();
//! e.checked_add(t);
//! ```
//! ```compile_fail
//! use genesis_foundation::{math::*,time::ScientificTime};
//! let p=Position::new(Vec3::new([0.;3]).unwrap(),"root",ScientificTime::new(0,0).unwrap()).unwrap();
//! let invalid=p.clone()+p;
//! ```
use crate::{error, require, Result};
use serde::{Deserialize, Serialize};
use std::marker::PhantomData;

pub fn finite(x: f64) -> Result<f64> {
    require(x.is_finite(), "E_FINITE", "value", "finite f64 required")?;
    Ok(x)
}
#[derive(Debug, Clone, Copy, PartialEq, Eq, Serialize, Deserialize)]
#[serde(try_from = "[i8;7]", into = "[i8;7]")]
pub struct Dimension([i8; 7]);
impl TryFrom<[i8; 7]> for Dimension {
    type Error = crate::Error;
    fn try_from(x: [i8; 7]) -> Result<Self> {
        Self::new(x)
    }
}
impl From<Dimension> for [i8; 7] {
    fn from(x: Dimension) -> Self {
        x.0
    }
}
impl Dimension {
    pub fn new(exponents: [i8; 7]) -> Result<Self> {
        let value = Self(exponents);
        value.validate()?;
        Ok(value)
    }
    pub fn exponents(self) -> [i8; 7] {
        self.0
    }
    fn validate(self) -> Result<()> {
        require(
            self.0.iter().all(|x| (-16..=16).contains(x)),
            "E_DIMENSION",
            "dimension",
            "operand exponents outside ±16",
        )
    }
    pub fn combine(self, other: Self, divide: bool) -> Result<Self> {
        self.validate()?;
        other.validate()?;
        let mut out = [0; 7];
        for (i, item) in out.iter_mut().enumerate() {
            let n = i16::from(self.0[i])
                + if divide {
                    -i16::from(other.0[i])
                } else {
                    i16::from(other.0[i])
                };
            require(
                (-16..=16).contains(&n),
                "E_DIMENSION",
                "dimension",
                "exponent outside ±16",
            )?;
            *item = n as i8;
        }
        Ok(Self(out))
    }
}
mod sealed {
    pub trait Sealed {}
}
pub trait Semantic: Copy + sealed::Sealed {
    const NAME: &'static str;
    const DIM: Dimension;
}
pub trait Additive: Semantic {}
macro_rules! semantics {
    ($($name:ident,$text:literal,$dim:expr;)+) => {$ (
        #[derive(Debug, Clone, Copy, PartialEq)] pub struct $name;
        impl sealed::Sealed for $name{}
        impl Semantic for $name { const NAME:&'static str=$text; const DIM:Dimension=Dimension($dim); }
    )+};
}
semantics! {
    Length,"length",[1,0,0,0,0,0,0]; Mass,"mass",[0,1,0,0,0,0,0];
    Duration,"duration",[0,0,1,0,0,0,0]; Velocity,"velocity",[1,0,-1,0,0,0,0];
    Acceleration,"acceleration",[1,0,-2,0,0,0,0]; Force,"force",[1,1,-2,0,0,0,0];
    Energy,"energy",[2,1,-2,0,0,0,0]; Torque,"torque",[2,1,-2,0,0,0,0];
    AbsoluteTemperature,"absolute_temperature",[0,0,0,1,0,0,0];
    DeltaTemperature,"delta_temperature",[0,0,0,1,0,0,0];
    Ratio,"ratio",[0,0,0,0,0,0,0]; Angle,"angle",[0,0,0,0,0,0,0];
}
macro_rules! additive { ($($t:ty),+) => {$(impl Additive for $t {})+}; }
additive!(
    Length,
    Duration,
    Velocity,
    Acceleration,
    Force,
    Energy,
    Torque,
    DeltaTemperature,
    Ratio,
    Angle
);
#[derive(Debug, Clone, Copy, PartialEq)]
pub struct Quantity<S: Semantic> {
    value: f64,
    marker: PhantomData<S>,
}
impl<S: Semantic> Quantity<S> {
    pub fn new(value: f64) -> Result<Self> {
        S::DIM.validate()?;
        finite(value)?;
        if S::NAME == "mass" {
            require(
                value > 0.,
                "E_RANGE",
                "mass",
                "physical mass must be positive",
            )?;
        }
        if S::NAME == "absolute_temperature" {
            require(
                value >= 0.,
                "E_RANGE",
                "temperature",
                "kelvin must be nonnegative",
            )?;
        }
        Ok(Self {
            value,
            marker: PhantomData,
        })
    }
    pub fn value(self) -> f64 {
        self.value
    }
    pub fn from_unit(value: f64, unit: &str) -> Result<Self> {
        Self::new(convert(value, unit, S::NAME)?)
    }
    pub fn multiply<T: Semantic>(self, rhs: Quantity<T>) -> Result<Derived> {
        Ok(Derived {
            value: finite(self.value * rhs.value)?,
            dimension: S::DIM.combine(T::DIM, false)?,
        })
    }
    pub fn divide<T: Semantic>(self, rhs: Quantity<T>) -> Result<Derived> {
        require(rhs.value != 0., "E_RANGE", "divisor", "division by zero")?;
        Ok(Derived {
            value: finite(self.value / rhs.value)?,
            dimension: S::DIM.combine(T::DIM, true)?,
        })
    }
}
impl<S: Additive> Quantity<S> {
    pub fn checked_add(self, rhs: Self) -> Result<Self> {
        Self::new(finite(self.value + rhs.value)?)
    }
    pub fn checked_sub(self, rhs: Self) -> Result<Self> {
        Self::new(finite(self.value - rhs.value)?)
    }
}
#[derive(Debug, Clone, Copy)]
pub struct Derived {
    value: f64,
    dimension: Dimension,
}
impl Derived {
    pub fn new(value: f64, dimension: Dimension) -> Result<Self> {
        finite(value)?;
        dimension.validate()?;
        Ok(Self { value, dimension })
    }
    pub fn value(self) -> f64 {
        self.value
    }
    pub fn dimension(self) -> Dimension {
        self.dimension
    }
}
pub fn convert(value: f64, unit: &str, semantic: &str) -> Result<f64> {
    finite(value)?;
    let (kind, factor, offset) = match unit {
        "m" => ("length", 1., 0.),
        "km" => ("length", 1000., 0.),
        "kg" => ("mass", 1., 0.),
        "g" => ("mass", 0.001, 0.),
        "s" => ("duration", 1., 0.),
        "min" => ("duration", 60., 0.),
        "h" => ("duration", 3600., 0.),
        "m/s" => ("velocity", 1., 0.),
        "m/s2" => ("acceleration", 1., 0.),
        "N" => ("force", 1., 0.),
        "J" => ("energy", 1., 0.),
        "N*m" => ("torque", 1., 0.),
        "K" => ("absolute_temperature", 1., 0.),
        "degC" => ("absolute_temperature", 1., 273.15),
        "delta_K" | "delta_degC" => ("delta_temperature", 1., 0.),
        "1" => ("ratio", 1., 0.),
        "rad" => ("angle", 1., 0.),
        _ => return Err(error("E_UNIT", "unit", "unsupported unit")),
    };
    require(
        kind == semantic,
        "E_SEMANTIC",
        "semantic",
        "unit semantic mismatch",
    )?;
    let result = finite(value * factor + offset)?;
    if kind == "mass" {
        require(result > 0., "E_RANGE", "mass", "positive mass required")?;
    }
    if kind == "absolute_temperature" {
        require(result >= 0., "E_RANGE", "temperature", "negative kelvin")?;
    }
    Ok(result)
}
#[derive(Debug, Clone, Copy, PartialEq)]
pub struct Vec3<S: Semantic> {
    raw: [f64; 3],
    marker: PhantomData<S>,
}
impl<S: Semantic> Vec3<S> {
    pub fn new(raw: [f64; 3]) -> Result<Self> {
        for x in raw {
            finite(x)?;
        }
        Ok(Self {
            raw,
            marker: PhantomData,
        })
    }
    pub fn raw(self) -> [f64; 3] {
        self.raw
    }
    pub fn checked_add(self, rhs: Self) -> Result<Self> {
        Self::new(std::array::from_fn(|i| self.raw[i] + rhs.raw[i]))
    }
    pub fn checked_sub(self, rhs: Self) -> Result<Self> {
        Self::new(std::array::from_fn(|i| self.raw[i] - rhs.raw[i]))
    }
    pub fn scale(self, n: f64) -> Result<Self> {
        finite(n)?;
        Self::new(self.raw.map(|x| x * n))
    }
    pub fn dot<T: Semantic>(self, rhs: Vec3<T>) -> Result<Derived> {
        Ok(Derived {
            value: finite(
                self.raw
                    .iter()
                    .zip(rhs.raw)
                    .try_fold(0., |a, (x, y)| finite(a + finite(x * y)?))?,
            )?,
            dimension: S::DIM.combine(T::DIM, false)?,
        })
    }
    pub fn cross<T: Semantic>(self, rhs: Vec3<T>) -> Result<([f64; 3], Dimension)> {
        let a = self.raw;
        let b = rhs.raw;
        let out = [
            a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0],
        ];
        for x in out {
            finite(x)?;
        }
        Ok((out, S::DIM.combine(T::DIM, false)?))
    }
    pub fn norm(self) -> Result<f64> {
        finite(self.raw[0].hypot(self.raw[1]).hypot(self.raw[2]))
    }
    pub fn normalized(self) -> Result<Vec3<Ratio>> {
        let n = self.norm()?;
        require(n > 0., "E_RANGE", "vector", "zero norm")?;
        Vec3::new(self.raw.map(|x| x / n))
    }
}
#[derive(Debug, Clone, PartialEq)]
pub struct Position {
    coordinates: Vec3<Length>,
    frame: String,
    time: crate::time::ScientificTime,
}
#[derive(Debug, Clone, PartialEq)]
pub struct Displacement {
    vector: Vec3<Length>,
    frame: String,
    time: crate::time::ScientificTime,
}
fn frame_id(s: &str) -> Result<()> {
    require(
        !s.is_empty()
            && s.len() <= 64
            && s.bytes()
                .all(|b| b.is_ascii_lowercase() || b.is_ascii_digit() || b"_.-".contains(&b)),
        "E_FRAME",
        "frame",
        "valid local frame identifier required; registry membership is separate",
    )
}
impl Displacement {
    pub fn new(
        vector: Vec3<Length>,
        frame: impl Into<String>,
        time: crate::time::ScientificTime,
    ) -> Result<Self> {
        let frame = frame.into();
        frame_id(&frame)?;
        time.ticks()?;
        Ok(Self {
            vector,
            frame,
            time,
        })
    }
    pub fn vector(&self) -> Vec3<Length> {
        self.vector
    }
    pub fn frame(&self) -> &str {
        &self.frame
    }
    pub fn time(&self) -> &crate::time::ScientificTime {
        &self.time
    }
}
impl Position {
    pub fn new(
        coordinates: Vec3<Length>,
        frame: impl Into<String>,
        time: crate::time::ScientificTime,
    ) -> Result<Self> {
        let frame = frame.into();
        frame_id(&frame)?;
        time.ticks()?;
        Ok(Self {
            coordinates,
            frame,
            time,
        })
    }
    pub fn coordinates(&self) -> Vec3<Length> {
        self.coordinates
    }
    pub fn frame(&self) -> &str {
        &self.frame
    }
    pub fn time(&self) -> &crate::time::ScientificTime {
        &self.time
    }
    pub fn difference(&self, other: &Self) -> Result<Displacement> {
        frame_id(&self.frame)?;
        frame_id(&other.frame)?;
        require(
            self.frame == other.frame,
            "E_FRAME",
            "position",
            "frame mismatch",
        )?;
        self.time.compatible(&other.time)?;
        require(
            self.time == other.time,
            "E_TIME",
            "position",
            "timestamp mismatch",
        )?;
        Ok(Displacement {
            vector: self.coordinates.checked_sub(other.coordinates)?,
            frame: self.frame.clone(),
            time: self.time.clone(),
        })
    }
    pub fn displaced(&self, d: &Displacement) -> Result<Self> {
        frame_id(&self.frame)?;
        frame_id(&d.frame)?;
        self.time.compatible(&d.time)?;
        require(
            self.frame == d.frame,
            "E_FRAME",
            "displacement",
            "frame mismatch",
        )?;
        require(
            self.time == d.time,
            "E_TIME",
            "displacement",
            "timestamp mismatch",
        )?;
        Ok(Self {
            coordinates: self.coordinates.checked_add(d.vector)?,
            ..self.clone()
        })
    }
}
/// Static translation only: global = origin + local; do not cast before subtraction.
pub fn translate(point: [f64; 3], from: [f64; 3], to: [f64; 3]) -> Result<[f64; 3]> {
    for x in point.into_iter().chain(from).chain(to) {
        finite(x)?;
    }
    let out = std::array::from_fn(|i| point[i] + (from[i] - to[i]));
    for x in out {
        finite(x)?;
    }
    Ok(out)
}
pub fn project(point: [f64; 3], origin: [f64; 3]) -> Result<[f32; 3]> {
    let local = translate(point, [0.; 3], origin)?;
    let out = local.map(|x| x as f32);
    require(
        out.iter().all(|x| x.is_finite()),
        "E_RANGE",
        "projection",
        "f32 display overflow",
    )?;
    Ok(out)
}
pub fn compare(actual: f64, reference: f64, abs: f64, rel: f64) -> Result<bool> {
    for x in [actual, reference, abs, rel] {
        finite(x)?;
    }
    require(
        abs >= 0. && rel >= 0.,
        "E_RANGE",
        "tolerance",
        "nonnegative tolerance required",
    )?;
    let bound = finite(abs + finite(rel * reference.abs())?)?;
    Ok(finite(actual - reference)?.abs() <= bound)
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn conversions_and_semantics() {
        assert_eq!(
            Quantity::<Length>::from_unit(1., "km").unwrap().value(),
            1000.
        );
        assert_eq!(convert(0., "degC", "absolute_temperature").unwrap(), 273.15);
        assert_eq!(
            convert(10., "delta_degC", "delta_temperature").unwrap(),
            10.
        );
        assert!(convert(1., "J", "torque").is_err());
        assert!(convert(1., "kg", "force").is_err());
        assert!(convert(1., "rad", "ratio").is_err());
        assert!(Quantity::<Mass>::new(0.).is_err());
        assert!(Quantity::<AbsoluteTemperature>::new(-1.).is_err());
    }
    #[test]
    fn dimensions_checked() {
        assert!(Dimension([17, 0, 0, 0, 0, 0, 0])
            .combine(Dimension([-17, 0, 0, 0, 0, 0, 0]), false)
            .is_err());
        let v = Quantity::<Length>::new(6.)
            .unwrap()
            .divide(Quantity::<Duration>::new(2.).unwrap())
            .unwrap();
        assert_eq!(v.dimension, Velocity::DIM);
        assert_eq!(v.value, 3.);
        assert!(Dimension([16; 7])
            .combine(Dimension([1; 7]), false)
            .is_err());
        assert!(Quantity::<Length>::new(1.)
            .unwrap()
            .divide(Quantity::<Duration>::new(0.).unwrap())
            .is_err());
    }
    #[test]
    fn vector_checks() {
        let v = Vec3::<Length>::new([3., 4., 0.]).unwrap();
        assert_eq!(v.norm().unwrap(), 5.);
        assert_eq!(
            Vec3::<Length>::new([1., 0., 0.])
                .unwrap()
                .cross(Vec3::<Length>::new([0., 1., 0.]).unwrap())
                .unwrap()
                .0,
            [0., 0., 1.]
        );
        assert!(Vec3::<Length>::new([0.; 3]).unwrap().normalized().is_err());
        assert!(Vec3::<Length>::new([f64::MAX; 3])
            .unwrap()
            .scale(2.)
            .is_err());
        assert!(finite(f64::NAN).is_err());
        assert!(finite(f64::INFINITY).is_err());
    }
    #[test]
    fn projection_preserves_detail() {
        let p = [1e12 + 0.25, 2., -3.];
        let saved = p;
        assert_eq!(project(p, [1e12, 0., 0.]).unwrap(), [0.25, 2., -3.]);
        assert_eq!((p[0] as f32) - 1e12_f32, 0.);
        assert_eq!(p, saved);
        assert_eq!(
            translate(
                translate([2., 3., 4.], [10., 0., 0.], [0.; 3]).unwrap(),
                [0.; 3],
                [10., 0., 0.]
            )
            .unwrap(),
            [2., 3., 4.]
        );
    }
    #[test]
    fn comparison_boundaries() {
        assert!(compare(1e-13, 0., 1e-12, 1e-9).unwrap());
        assert!(!compare(2., 1., 1e-12, 1e-9).unwrap());
        assert!(compare(1., 1., -1., 0.).is_err());
        assert!(compare(f64::MAX, -f64::MAX, 0., 0.).is_err());
        assert!(compare(1., f64::MAX, 1., f64::MAX).is_err());
    }
    #[test]
    fn point_displacement() {
        let t = crate::time::ScientificTime::new(0, 0).unwrap();
        let a = Position {
            coordinates: Vec3::new([3., 4., 0.]).unwrap(),
            frame: "root".into(),
            time: t.clone(),
        };
        let b = Position {
            coordinates: Vec3::new([0.; 3]).unwrap(),
            ..a.clone()
        };
        assert_eq!(b.displaced(&a.difference(&b).unwrap()).unwrap(), a);
        let other = Position {
            frame: "other".into(),
            ..b.clone()
        };
        assert!(a.difference(&other).is_err());
        let later = Position {
            time: t.add_nanos(1).unwrap(),
            ..b
        };
        assert!(a.difference(&later).is_err());
    }
}
