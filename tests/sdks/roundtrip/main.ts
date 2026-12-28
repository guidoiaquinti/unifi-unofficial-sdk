import { readFileSync } from "node:fs";
import { type Ipv4Rule, type RulePage, isRuleIpv4Rule, isRuleMacRule, isRulePlainRule } from "./generated/types.js";

const result: Record<string, unknown> = {};
const cases = JSON.parse(readFileSync(0, "utf8")) as Record<string, RulePage>;
for (const [name, page] of Object.entries(cases)) {
  const rule = page.data[0]!;
  const kind = isRuleIpv4Rule(rule) ? "Ipv4Rule" : isRuleMacRule(rule) ? "MacRule" : isRulePlainRule(rule) ? "PlainRule" : "Unknown";
  result[name] = { kind, json: { data: page.data } };
}
const built: Ipv4Rule = { type: "IPV4", id: "1", protocolFilter: ["TCP"], note: null };
result["built"] = { kind: "Ipv4Rule", json: built };
console.log(JSON.stringify(result));
