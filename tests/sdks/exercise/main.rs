mod calls;
mod tables;

use serde_json::{json, Value};

#[tokio::main(flavor = "current_thread")]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let task: Value = serde_json::from_reader(std::io::stdin())?;
    let mut results = Vec::new();
    for case in task["cases"].as_array().ok_or("no cases")? {
        results.push(match tables::run(task["url"].as_str().ok_or("no url")?, case).await {
            Ok(value) => json!({"value": value}),
            Err(error) => json!({"error": error.to_string()}),
        });
    }
    println!("{}", serde_json::to_string(&results)?);
    Ok(())
}
