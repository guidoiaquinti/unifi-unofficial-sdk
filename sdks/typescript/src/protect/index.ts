import { type ConsoleOptions, type LocalOptions, consoleTransport, localTransport } from "../core/http.js";
import { ProtectApi } from "./generated/api.js";

export * from "./generated/api.js";
export * from "./generated/types.js";

const PREFIX = "/proxy/protect/integration";

/** Protect runs on a console. Create a client with `Protect.local` or `Protect.cloud`. */
export class Protect extends ProtectApi {
  /** Connect to a console on your network, with an API key created on that console. */
  static local(options: LocalOptions): Protect {
    return new Protect(localTransport(PREFIX, options));
  }

  /** Connect to a console through the UniFi cloud, with a cloud API key. */
  static cloud(options: ConsoleOptions): Protect {
    return new Protect(consoleTransport(PREFIX, options));
  }
}
