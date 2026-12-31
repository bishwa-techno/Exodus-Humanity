//! Local structural schema interpreter. No scientific admissibility decisions.
use crate::{error, require, Result};
use serde::de::{Deserialize, Deserializer, MapAccess, SeqAccess, Visitor};
use serde_json::{Map, Number, Value};
use std::fmt;
struct Unique(Value);
impl<'de> Deserialize<'de> for Unique {
    fn deserialize<D: Deserializer<'de>>(d: D) -> std::result::Result<Self, D::Error> {
        struct V;
        impl<'de> Visitor<'de> for V {
            type Value = Unique;
            fn expecting(&self, f: &mut fmt::Formatter) -> fmt::Result {
                f.write_str("bounded JSON without duplicate keys")
            }
            fn visit_bool<E: serde::de::Error>(self, x: bool) -> std::result::Result<Unique, E> {
                Ok(Unique(Value::Bool(x)))
            }
            fn visit_unit<E: serde::de::Error>(self) -> std::result::Result<Unique, E> {
                Ok(Unique(Value::Null))
            }
            fn visit_i64<E: serde::de::Error>(self, x: i64) -> std::result::Result<Unique, E> {
                Ok(Unique(Value::Number(x.into())))
            }
            fn visit_u64<E: serde::de::Error>(self, x: u64) -> std::result::Result<Unique, E> {
                Ok(Unique(Value::Number(x.into())))
            }
            fn visit_f64<E: serde::de::Error>(self, x: f64) -> std::result::Result<Unique, E> {
                Number::from_f64(x)
                    .map(|n| Unique(Value::Number(n)))
                    .ok_or_else(|| E::custom("E_FINITE"))
            }
            fn visit_str<E: serde::de::Error>(self, x: &str) -> std::result::Result<Unique, E> {
                Ok(Unique(Value::String(x.into())))
            }
            fn visit_string<E: serde::de::Error>(
                self,
                x: String,
            ) -> std::result::Result<Unique, E> {
                Ok(Unique(Value::String(x)))
            }
            fn visit_seq<A: SeqAccess<'de>>(
                self,
                mut a: A,
            ) -> std::result::Result<Unique, A::Error> {
                let mut out = Vec::new();
                while let Some(v) = a.next_element::<Unique>()? {
                    if out.len() == 256 {
                        return Err(serde::de::Error::custom("E_SCHEMA array budget"));
                    }
                    out.push(v.0);
                }
                Ok(Unique(Value::Array(out)))
            }
            fn visit_map<A: MapAccess<'de>>(
                self,
                mut a: A,
            ) -> std::result::Result<Unique, A::Error> {
                let mut out = Map::new();
                while let Some(k) = a.next_key::<String>()? {
                    if out.contains_key(&k) {
                        return Err(serde::de::Error::custom("E_DUPLICATE JSON key"));
                    }
                    out.insert(k, a.next_value::<Unique>()?.0);
                }
                Ok(Unique(Value::Object(out)))
            }
        }
        d.deserialize_any(V)
    }
}
fn canonical(s: &str) -> bool {
    s == "0" || {
        let x = s.strip_prefix('-').unwrap_or(s);
        !x.is_empty() && !x.starts_with('0') && x.bytes().all(|b| b.is_ascii_digit())
    }
}
fn walk(v: &Value, s: &Value, root: &Value, path: &str, depth: usize) -> Result<()> {
    require(depth <= 64, "E_BUDGET", path, "maximum depth 64")?;
    let known = [
        "$ref",
        "$defs",
        "$schema",
        "$id",
        "title",
        "description",
        "type",
        "properties",
        "required",
        "additionalProperties",
        "allOf",
        "anyOf",
        "oneOf",
        "const",
        "enum",
        "items",
        "minItems",
        "maxItems",
        "minLength",
        "maxLength",
        "pattern",
        "minimum",
        "maximum",
        "format",
    ];
    require(
        s.as_object()
            .is_some_and(|o| o.keys().all(|k| known.contains(&k.as_str()))),
        "E_SCHEMA",
        path,
        "unsupported schema keyword",
    )?;
    if let Some(format) = s.get("format") {
        require(
            format == "canonical-i64",
            "E_SCHEMA",
            path,
            "unsupported schema format",
        )?;
    }
    if let Some(reference) = s.get("$ref").and_then(Value::as_str) {
        let name = reference
            .strip_prefix("#/$defs/")
            .ok_or_else(|| error("E_SCHEMA", path, "local schema ref required"))?;
        require(
            !name.contains('/') && root["$defs"].get(name).is_some(),
            "E_SCHEMA",
            path,
            "unknown or nonlocal schema ref",
        )?;
        return walk(v, &root["$defs"][name], root, path, depth + 1);
    }
    for rule in ["allOf", "anyOf", "oneOf"] {
        if let Some(branches) = s.get(rule).and_then(Value::as_array) {
            if rule == "allOf" {
                for b in branches {
                    walk(v, b, root, path, depth + 1)?;
                }
                continue;
            }
            if rule == "oneOf" {
                let matching: Vec<_> = branches
                    .iter()
                    .filter(|b| {
                        ["kind", "type"].iter().any(|tag| {
                            b.pointer(&format!("/properties/{tag}/const"))
                                .is_some_and(|expected| v.get(*tag) == Some(expected))
                        })
                    })
                    .collect();
                if matching.len() == 1 {
                    walk(v, matching[0], root, path, depth + 1)?;
                    continue;
                }
            }
            if rule == "anyOf" {
                let matching: Vec<_> = branches
                    .iter()
                    .filter(|b| {
                        (b.get("type").and_then(Value::as_str) == Some("null")) == v.is_null()
                    })
                    .collect();
                if matching.len() == 1 {
                    walk(v, matching[0], root, path, depth + 1)?;
                    continue;
                }
            }
            let count = branches
                .iter()
                .filter(|b| walk(v, b, root, path, depth + 1).is_ok())
                .count();
            require(
                if rule == "anyOf" {
                    count > 0
                } else {
                    count == 1
                },
                "E_SCHEMA",
                path,
                "schema union mismatch",
            )?;
        }
    }
    if let Some(typ) = s.get("type").and_then(Value::as_str) {
        let good = match typ {
            "object" => v.is_object(),
            "array" => v.is_array(),
            "string" => v.is_string(),
            "boolean" => v.is_boolean(),
            "null" => v.is_null(),
            "integer" => v.is_i64() || v.is_u64(),
            "number" => v.as_f64().is_some_and(f64::is_finite),
            _ => false,
        };
        require(good, "E_SCHEMA", path, "wire type mismatch")?;
    }
    if let Some(c) = s.get("const") {
        require(v == c, "E_SCHEMA", path, "constant mismatch")?;
    }
    if let Some(values) = s.get("enum").and_then(Value::as_array) {
        require(values.contains(v), "E_SCHEMA", path, "enum mismatch")?;
    }
    if let Some(obj) = v.as_object() {
        if let Some(props) = s.get("properties").and_then(Value::as_object) {
            if let Some(required) = s.get("required").and_then(Value::as_array) {
                for k in required {
                    require(
                        obj.contains_key(k.as_str().unwrap_or("")),
                        "E_SCHEMA",
                        path,
                        "missing required field",
                    )?;
                }
            }
            for (k, value) in obj {
                let p = format!("{path}.{k}");
                if let Some(schema) = props.get(k) {
                    walk(value, schema, root, &p, depth + 1)?;
                } else {
                    require(
                        s.get("additionalProperties") != Some(&Value::Bool(false)),
                        "E_SCHEMA",
                        &p,
                        "unknown field",
                    )?;
                }
            }
        }
    }
    if let Some(array) = v.as_array() {
        if let Some(items) = s.get("items") {
            require(
                array.len() >= s.get("minItems").and_then(Value::as_u64).unwrap_or(0) as usize
                    && array.len()
                        <= s.get("maxItems").and_then(Value::as_u64).unwrap_or(256) as usize,
                "E_SCHEMA",
                path,
                "array length bound",
            )?;
            for (i, value) in array.iter().enumerate() {
                walk(value, items, root, &format!("{path}[{i}]"), depth + 1)?;
            }
        }
    }
    if let Some(text) = v.as_str() {
        require(
            text.chars().count()
                >= s.get("minLength").and_then(Value::as_u64).unwrap_or(0) as usize,
            "E_SCHEMA",
            path,
            "minimum string length",
        )?;
        require(
            text.chars().count()
                <= s.get("maxLength")
                    .and_then(Value::as_u64)
                    .unwrap_or(1048576) as usize,
            "E_SCHEMA",
            path,
            "string length bound",
        )?;
        if let Some(pattern) = s.get("pattern").and_then(Value::as_str) {
            let good = match pattern {
                "^[a-z0-9_.-]{1,64}$" => {
                    !text.is_empty()
                        && text.len() <= 64
                        && text.bytes().all(|b| {
                            b.is_ascii_lowercase() || b.is_ascii_digit() || b"_.-".contains(&b)
                        })
                }
                "^(0|-?[1-9][0-9]*)$" => canonical(text),
                _ => return Err(error("E_SCHEMA", path, "unsupported pattern")),
            };
            require(
                good,
                if s.get("format").is_some() {
                    "E_CANONICAL_INTEGER"
                } else {
                    "E_ID"
                },
                path,
                "string pattern",
            )?;
        }
        if s.get("format").and_then(Value::as_str) == Some("canonical-i64") {
            require(
                canonical(text) && text.parse::<i64>().is_ok(),
                "E_CANONICAL_INTEGER",
                path,
                "canonical i64 string range",
            )?;
        }
    }
    if s.get("type").and_then(Value::as_str) == Some("integer") {
        let n = v
            .as_i64()
            .map(i128::from)
            .or_else(|| v.as_u64().map(i128::from))
            .ok_or_else(|| error("E_SCHEMA", path, "integer token required"))?;
        for (key, lower) in [("minimum", true), ("maximum", false)] {
            if let Some(bound) = s.get(key) {
                let b = bound
                    .as_i64()
                    .map(i128::from)
                    .or_else(|| bound.as_u64().map(i128::from))
                    .ok_or_else(|| error("E_SCHEMA", path, "integer schema bound"))?;
                require(
                    if lower { n >= b } else { n <= b },
                    "E_RANGE",
                    path,
                    "integer bound",
                )?;
            }
        }
    }
    if s.get("type").and_then(Value::as_str) == Some("number") {
        let n = v
            .as_f64()
            .ok_or_else(|| error("E_SCHEMA", path, "number required"))?;
        if let Some(min) = s.get("minimum").and_then(Value::as_f64) {
            require(n >= min, "E_RANGE", path, "number minimum")?;
        }
        if let Some(max) = s.get("maximum").and_then(Value::as_f64) {
            require(n <= max, "E_RANGE", path, "number maximum")?;
        }
    }
    Ok(())
}
fn scan(v: &Value, depth: usize) -> Result<()> {
    require(depth <= 64, "E_BUDGET", "document", "maximum JSON depth 64")?;
    if let Some(a) = v.as_array() {
        for x in a {
            scan(x, depth + 1)?;
        }
    }
    if let Some(o) = v.as_object() {
        for x in o.values() {
            scan(x, depth + 1)?;
        }
    }
    Ok(())
}
pub fn decode(bytes: &[u8]) -> Result<Value> {
    require(
        bytes.len() <= 1048576,
        "E_BUDGET",
        "document",
        "maximum 1 MiB before parsing",
    )?;
    let mut de = serde_json::Deserializer::from_slice(bytes);
    let value = Unique::deserialize(&mut de)
        .map_err(|e| error("E_SCHEMA", "document", &e.to_string()))?
        .0;
    de.end()
        .map_err(|e| error("E_SCHEMA", "document", &e.to_string()))?;
    scan(&value, 0)?;
    let version = value
        .get("schema_version")
        .and_then(Value::as_u64)
        .ok_or_else(|| {
            error(
                "E_VERSION",
                "schema_version",
                "integer schema version required",
            )
        })?;
    let source = match version {
        1 => include_str!("../schemas/foundation-v1.schema.json"),
        2 => include_str!("../schemas/foundation-v2.schema.json"),
        _ => {
            return Err(error(
                "E_VERSION",
                "schema_version",
                "unsupported wire version",
            ))
        }
    };
    if version == 2
        && value.pointer("/payload/kind").and_then(Value::as_str) != Some("effect_context")
    {
        return Err(error(
            "E_VERSION",
            "schema_version",
            "v2 is the explicit effect-context extension only",
        ));
    }
    let schema: Value = serde_json::from_str(source)
        .map_err(|_| error("E_SCHEMA", "schema", "invalid embedded schema"))?;
    walk(&value, &schema, &schema, "$", 0)?;
    Ok(value)
}
