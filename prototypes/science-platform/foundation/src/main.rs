use genesis_foundation::{contracts::*, effects, error, require, wire, Error, Result};
use serde_json::{json, Value};
use std::{
    io::{Read, Write},
    path::Path,
};
fn read(path: &Path) -> Result<Vec<u8>> {
    let f = std::fs::File::open(path).map_err(|e| error("E_IO", "file", &e.to_string()))?;
    let mut b = Vec::new();
    f.take(1048577)
        .read_to_end(&mut b)
        .map_err(|e| error("E_IO", "file", &e.to_string()))?;
    require(
        b.len() <= 1048576,
        "E_BUDGET",
        "file",
        "maximum 1 MiB before parse",
    )?;
    Ok(b)
}
fn rejected(e: Error, structure: bool) -> Value {
    json!({"status":"REJECTED","structural_status":if structure{"REJECTED_STRUCTURE"}else{"STRUCTURALLY_VALID"},"scientific_status":if structure{"NOT_EVALUATED"}else{"REJECTED_SEMANTICS"},"harness_status":"FAIL","snapshot_accepted":false,"publication_performed":false,"error":e})
}
fn rows(checks: &[Check], world: bool) -> Vec<Value> {
    checks
        .iter()
        .map(|c| {
            let mut v = serde_json::to_value(c).unwrap();
            v["structural_status"] = json!("STRUCTURALLY_VALID");
            v["harness_status"] = json!(c.status);
            v["scientific_status"] = json!(if c.error.is_some() {
                "REJECTED_SEMANTICS"
            } else if c.comparison_match == Some(false) {
                "REJECTED_COMPARISON"
            } else if world {
                "SCIENTIFICALLY_VALID"
            } else {
                "NOT_EVALUATED"
            });
            v
        })
        .collect()
}
fn semantics(f: &Fixture) -> Result<Value> {
    Ok(match &f.payload {
        Payload::Time(t) => {
            json!({"delta_ns":t.plus_ns.difference(&t.base)?.to_string(),"delta_ms":t.plus_ms.difference(&t.base)?.to_string(),"base_ticks":t.base.ticks()?.to_string()})
        }
        Payload::World(w) => {
            json!({"entities":w.entities.0.len(),"sum_of_declared_mass_entries_kg":w.entities.0.iter().filter_map(|e|e.mass_kg).try_fold(0.,|a,b|genesis_foundation::math::finite(a+b))?,"revision":w.revision})
        }
        Payload::Frames(x) => {
            json!({"relative_m":genesis_foundation::math::translate(x.point_m,[0.;3],x.camera_m)?})
        }
        Payload::Trajectory(x) => {
            json!({"sample_counts":x.trajectories.0.iter().map(|t|t.samples.0.len()).collect::<Vec<_>>()})
        }
        Payload::Context(x) => json!({"cases":x.cases.0.len()}),
        Payload::Trials(x) => json!({"cases":x.cases.0.len()}),
        Payload::Transfer(x) => json!({"cases":x.proposals.0.len()}),
    })
}
fn assess(bytes: &[u8]) -> Value {
    let doc = match wire::decode(bytes) {
        Ok(v) => v,
        Err(e) => return rejected(e, true),
    };
    let result: Result<Value> = (|| {
        if doc["schema_version"] == 1 {
            let f: Fixture = serde_json::from_value(doc.clone())
                .map_err(|e| error("E_SCHEMA", "document", &e.to_string()))?;
            let checks = validate(&f)?;
            let world = matches!(f.payload, Payload::World(_));
            let sem = semantics(&f)?;
            if checks.iter().any(|c| c.status != "PASS") {
                let mut v = rejected(
                    error(
                        "E_COMPARE",
                        "checks",
                        "fixture expectations did not match canonical outcomes",
                    ),
                    false,
                );
                v["checks"] = json!(rows(&checks, world));
                return Ok(v);
            }
            Ok(
                json!({"status":"VALID","status_compatibility":"legacy fixture-harness alias only; use explicit authority statuses","structural_status":"STRUCTURALLY_VALID","scientific_status":if world{"SCIENTIFICALLY_VALID"}else{"NOT_EVALUATED"},"harness_status":"PASS","snapshot_accepted":world,"publication_performed":false,"fixture_id":f.fixture_id,"checks":rows(&checks,world),"semantics":sem,"projection":doc,"context_policy":"v1 historical unspecified-effect fixture; not gravity"}),
            )
        } else {
            let f: effects::EffectFixture = serde_json::from_value(doc.clone())
                .map_err(|e| error("E_SCHEMA", "extension", &e.to_string()))?;
            let checks = effects::validate(&f)?;
            if checks.iter().any(|c| c.status != "PASS") {
                let mut v = rejected(
                    error(
                        "E_COMPARE",
                        "checks",
                        "effect fixture expectations mismatch",
                    ),
                    false,
                );
                v["checks"] = json!(rows(&checks, false));
                return Ok(v);
            }
            Ok(
                json!({"status":"VALID","status_compatibility":"fixture-harness alias, not accepted scientific snapshot","structural_status":"STRUCTURALLY_VALID","scientific_status":"NOT_EVALUATED","harness_status":"PASS","snapshot_accepted":false,"publication_performed":false,"fixture_id":f.fixture_id,"checks":rows(&checks,false),"semantics":{"cases":f.payload.data.cases.0.len()},"projection":doc}),
            )
        }
    })();
    match result {
        Ok(v) => v,
        Err(e) => rejected(e, false),
    }
}
fn execute() -> Result<Value> {
    let args: Vec<_> = std::env::args().collect();
    require(
        args.len() == 3,
        "E_ARGUMENT",
        "command",
        "decode/validate FILE or report FIXTURE_DIR",
    )?;
    if args[1] == "decode" {
        return Ok(
            match read(Path::new(&args[2])).and_then(|b| wire::decode(&b)) {
                Ok(v) => {
                    json!({"status":"STRUCTURALLY_VALID","structural_status":"STRUCTURALLY_VALID","scientific_status":"NOT_EVALUATED","snapshot_accepted":false,"authority":"transport only; no scientific publication","fixture_id":v["fixture_id"],"projection":v})
                }
                Err(e) => {
                    json!({"status":"REJECTED_STRUCTURE","structural_status":"REJECTED_STRUCTURE","scientific_status":"NOT_EVALUATED","snapshot_accepted":false,"error":e})
                }
            },
        );
    }
    if args[1] == "validate" {
        return Ok(match read(Path::new(&args[2])) {
            Ok(b) => assess(&b),
            Err(e) => rejected(e, true),
        });
    }
    require(
        args[1] == "report",
        "E_ARGUMENT",
        "command",
        "unknown command",
    )?;
    let dir = Path::new(&args[2]);
    let cat: Catalog = serde_json::from_slice(&read(&dir.join("catalog.json"))?)
        .map_err(|e| error("E_SCHEMA", "catalog", &e.to_string()))?;
    require(
        cat.schema_version == 1 && cat.files.0.len() == 8,
        "E_VERSION",
        "catalog",
        "eight canonical v1 fixtures required",
    )?;
    let mut files = cat.files.0;
    let extensions = [
        "extensions/s09-effect-context-v2.json",
        "extensions/s10-missing-entity-v2.json",
    ];
    for extension in extensions {
        if dir.join(extension).is_file() {
            files.push(extension.into());
        }
    }
    let mut fixtures = Vec::new();
    let mut checks = Vec::new();
    let mut ids = std::collections::BTreeSet::new();
    for name in files {
        require(
            (!name.contains('/') || extensions.contains(&name.as_str()))
                && !name.contains('\\')
                && !name.contains("..")
                && name.ends_with(".json"),
            "E_ID",
            "catalog.file",
            "only declared fixture paths",
        )?;
        let result = assess(&read(&dir.join(&name))?);
        require(
            result["status"] == "VALID",
            "E_COMPARE",
            &name,
            &result.get("error").unwrap_or(&Value::Null).to_string(),
        )?;
        let id = result["fixture_id"].as_str().unwrap();
        require(
            ids.insert(id.to_string()),
            "E_DUPLICATE",
            "catalog",
            "duplicate fixture ID",
        )?;
        let data: Value = serde_json::from_slice(&read(&dir.join(&name))?).unwrap();
        let rows = result["checks"].as_array().unwrap();
        checks.extend(rows.iter().cloned());
        fixtures.push(json!({"file":name,"fixture_id":id,"evidence":data["evidence"],"schema_version":data["schema_version"],"checks":rows,"semantics":result["semantics"],"structural_status":result["structural_status"],"scientific_status":result["scientific_status"],"harness_status":result["harness_status"]}));
    }
    let passed = checks.iter().filter(|v| v["status"] == "PASS").count();
    Ok(
        json!({"schema_version":1,"status":if passed==checks.len(){"PASS"}else{"FAIL"},"catalog_id":cat.catalog_id,"passed":passed,"failed":checks.len()-passed,"fixtures":fixtures,"scientific_status":"NOT_EVALUATED","scope":"recorded fixture harness; individual authority status is explicit; no live physics"}),
    )
}
fn main() {
    let out = match execute() {
        Ok(v) => v,
        Err(e) => rejected(e, true),
    };
    let fail = matches!(
        out["status"].as_str(),
        Some("FAIL" | "REJECTED" | "REJECTED_STRUCTURE")
    );
    let mut stream = std::io::stdout().lock();
    let _ = writeln!(stream, "{}", serde_json::to_string_pretty(&out).unwrap());
    std::process::exit(i32::from(fail));
}
