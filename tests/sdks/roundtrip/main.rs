use std::collections::BTreeMap;

use serde_json::{json, Value};
use unifi_unofficial_sdk::torture::{Ipv4Rule, Rule, RulePage};

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let cases: BTreeMap<String, Value> = serde_json::from_reader(std::io::stdin())?;
    let mut result = BTreeMap::new();
    for (name, raw) in cases {
        let page: RulePage = serde_json::from_value(raw)?;
        let kind = match &page.data[0] {
            Rule::Ipv4Rule(_) => "Ipv4Rule",
            Rule::MacRule(_) => "MacRule",
            Rule::PlainRule(_) => "PlainRule",
            _ => "Unknown",
        };
        result.insert(name, json!({"kind": kind, "json": page}));
    }
    let mut built = Ipv4Rule::default();
    built.id = "1".into();
    built.protocol_filter = vec!["TCP".into()];
    built.note = Some(None);
    result.insert("built".into(), json!({"kind": "Ipv4Rule", "json": built}));
    println!("{}", serde_json::to_string(&result)?);
    Ok(())
}
