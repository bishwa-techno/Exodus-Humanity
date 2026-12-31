//! R0 finite scientific primitives. No propagation, gravity service or state mutation.
pub mod contracts;
pub mod effects;
pub mod math;
pub mod time;
pub mod wire;
use serde::Serialize;
#[derive(Debug, Clone, Serialize, PartialEq)]
pub struct Error {
    pub code: &'static str,
    pub path: String,
    pub context: String,
}
impl std::fmt::Display for Error {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        write!(f, "{} at {}: {}", self.code, self.path, self.context)
    }
}
impl std::error::Error for Error {}
pub type Result<T> = std::result::Result<T, Error>;
pub fn error(code: &'static str, path: &str, context: &str) -> Error {
    Error {
        code,
        path: path.into(),
        context: context.into(),
    }
}
pub fn require(ok: bool, code: &'static str, path: &str, context: &str) -> Result<()> {
    if ok {
        Ok(())
    } else {
        Err(error(code, path, context))
    }
}
