import { readFileSync } from "node:fs";
import type { Case } from "./calls.js";
import { run } from "./tables.js";

const task = JSON.parse(readFileSync(0, "utf8")) as { url: string; cases: Case[] };
const results: unknown[] = [];
for (const test of task.cases) {
  try {
    let value = await run(task.url, test);
    if (typeof value === "object" && value !== null && "data" in value && value.data instanceof Uint8Array) {
      value = { length: value.data.length, contentType: (value as { contentType?: unknown }).contentType };
    }
    results.push({ value: value ?? null });
  } catch (error) {
    results.push({ error: String(error) });
  }
}
process.stdout.write(JSON.stringify(results));
