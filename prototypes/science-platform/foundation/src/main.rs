use genesis_foundation::{contracts::*, error, require, Result};
use serde_json::json;
use std::{
    io::{Read, Write},
    path::Path,
};
fn read(path: &Path) -> Result<Vec<u8>> {
    let f = std::fs::File::open(path).map_err(|e| error("E_IO", "file", &e.to_string()))?;
    let mut bytes = Vec::new();
    f.take(1_048_577)
        .read_to_end(&mut bytes)
        .map_err(|e| error("E_IO", "file", &e.to_string()))?;
    require(
        bytes.len() <= 1_048_576,
        "E_BUDGET",
        "file",
        "maximum 1 MiB",
    )?;
    Ok(bytes)
}
fn execute() -> Result<serde_json::Value> {
    let args: Vec<String> = std::env::args().collect();
    require(
        args.len() == 3,
        "E_ARGUMENT",
        "command",
        "validate FILE or report FIXTURE_DIR",
    )?;
    if args[1] == "validate" {
        let f = parse(&read(Path::new(&args[2]))?)?;
        let checks = validate(&f)?;
        require(
            checks.iter().all(|c| c.status == "PASS"),
            "E_COMPARE",
            "checks",
            "one or more fixture assertions failed",
        )?;
        return Ok(
            json!({"status":"VALID","fixture_id":f.fixture_id,"checks":checks,"semantics":semantics(&f)?}),
        );
    }
    require(
        args[1] == "report",
        "E_ARGUMENT",
        "command",
        "unknown command",
    )?;
    let dir = Path::new(&args[2]);
    let bytes = read(&dir.join("catalog.json"))?;
    let cat: Catalog =
        serde_json::from_slice(&bytes).map_err(|e| error("E_SCHEMA", "catalog", &e.to_string()))?;
    require(
        cat.schema_version == 1 && cat.files.0.len() == 8,
        "E_VERSION",
        "catalog",
        "version 1, eight fixtures",
    )?;
    let mut fixtures = Vec::new();
    let mut all = Vec::new();
    let mut ids = std::collections::BTreeSet::new();
    for name in cat.files.0 {
        require(
            !name.contains('/')
                && !name.contains('\\')
                && !name.contains("..")
                && name.ends_with(".json"),
            "E_ID",
            "catalog.file",
            "basename JSON only",
        )?;
        let f = parse(&read(&dir.join(&name))?)?;
        require(
            ids.insert(f.fixture_id.clone()),
            "E_DUPLICATE",
            "catalog",
            "fixture ID repeated",
        )?;
        let checks = validate(&f)?;
        all.extend(checks.clone());
        fixtures.push(json!({"file":name,"fixture_id":f.fixture_id,"evidence":f.evidence,"checks":checks,"semantics":semantics(&f)?}));
    }
    let passed = all.iter().filter(|c| c.status == "PASS").count();
    Ok(
        json!({"schema_version":1,"status":if passed==all.len(){"PASS"}else{"FAIL"},"catalog_id":cat.catalog_id,"passed":passed,"failed":all.len()-passed,"fixtures":fixtures,"scope":"recorded R0 validation; no live physics"}),
    )
}
fn semantics(f: &Fixture) -> Result<serde_json::Value> {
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
fn main() {
    let (out, code) = match execute() {
        Ok(v) => {
            let fail = v.get("status").and_then(|s| s.as_str()) == Some("FAIL");
            (v, if fail { 1 } else { 0 })
        }
        Err(e) => (json!({"status":"REJECTED","error":e}), 1),
    };
    let mut stdout = std::io::stdout().lock();
    let _ = writeln!(stdout, "{}", serde_json::to_string_pretty(&out).unwrap());
    std::process::exit(code);
}
