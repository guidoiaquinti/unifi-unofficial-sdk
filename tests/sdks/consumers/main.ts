import { readFileSync } from "node:fs";
import { Socket } from "node:net";
import { inspect } from "node:util";
import { ApiError, UnifiError } from "unifi-unofficial-sdk/core";
import { Protect } from "unifi-unofficial-sdk/protect";
import { type IspMetricsQuery, SiteManager } from "unifi-unofficial-sdk/site-manager";

interface Scenario {
  name: string;
  action: string;
  apiKey: string;
  baseUrl: string;
  timeoutMs: number;
  id?: string;
  retries?: number;
}

let keepAlive = false;
const setKeepAlive = Socket.prototype.setKeepAlive;
Socket.prototype.setKeepAlive = function (enable, delay) {
  keepAlive ||= enable === true;
  return setKeepAlive.call(this, enable, delay);
};

function describe(error: UnifiError): Record<string, unknown> {
  const result: Record<string, unknown> = { kind: error.kind, text: String(error) };
  if (error instanceof ApiError) {
    const { status, code = null, traceId = null, retryAfter = null, body } = error;
    Object.assign(result, { status, code, traceId, retryAfter, body });
  }
  return result;
}

async function stream(scenario: Scenario, result: Record<string, unknown>): Promise<void> {
  const { apiKey, baseUrl, timeoutMs: timeout } = scenario;
  const options = { apiKey, baseUrl, timeout, retry: { baseDelay: 10 } };
  const cloud = scenario.action === "stream-cloud";
  const client = cloud ? Protect.cloud({ ...options, consoleId: "AB12:34" }) : Protect.local(options);
  const ids: unknown[] = [];
  result["ids"] = ids;
  const stop = scenario.action === "stream-closed" ? { signal: AbortSignal.timeout(200) } : {};
  keepAlive = false;
  try {
    for await (const event of client.subscribe.events(stop)) {
      ids.push(event["type"]);
      if (scenario.action !== "stream-flood") continue;
      await new Promise((resolve) => setTimeout(resolve, 1000));
      break;
    }
  } finally {
    result["keepAlive"] = keepAlive;
  }
}

async function execute(client: SiteManager, scenario: Scenario, result: Record<string, unknown>): Promise<void> {
  if (scenario.action.startsWith("stream")) {
    await stream(scenario, result);
  } else if (scenario.action === "list") {
    const ids: Array<string | undefined> = [];
    result["ids"] = ids;
    for await (const host of client.hosts.listAll({ pageSize: "2" })) ids.push(host.id);
  } else if (scenario.action === "devices") {
    await client.devices.list({ hostIds: ["a", "b&c"] });
  } else if (scenario.action === "get") {
    result["json"] = await client.hosts.get(scenario.id!);
  } else if (scenario.action === "query") {
    const query: IspMetricsQuery = { sites: [{ hostId: "h", siteId: "s" }] };
    await client.ispMetrics.query("5m", query);
  }
}

const { scenarios } = JSON.parse(readFileSync(0, "utf8")) as { scenarios: Scenario[] };
const results: Record<string, Record<string, unknown>> = {};
for (const scenario of scenarios) {
  const result: Record<string, unknown> = (results[scenario.name] = {});
  try {
    const { apiKey, baseUrl, timeoutMs: timeout, retries } = scenario;
    const retry = retries === undefined ? { baseDelay: 10 } : { maxRetries: retries };
    const client = SiteManager.cloud({ apiKey, baseUrl, timeout, retry });
    result["debug"] = inspect(client, { depth: 9, showHidden: true }) + JSON.stringify(client);
    await execute(client, scenario, result);
  } catch (error) {
    if (!(error instanceof UnifiError)) throw error;
    result["error"] = describe(error);
  }
}
console.log(JSON.stringify(results));
