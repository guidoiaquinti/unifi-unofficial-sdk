import { type ConsoleOptions, type LocalOptions, consoleTransport, localTransport } from "../core/http.js";
import { InnerspaceApi } from "./generated/api.js";

export * from "./generated/api.js";
export * from "./generated/types.js";

const PREFIX = "/proxy/innerspace/integration";

/** InnerSpace runs on a console. Create a client with `Innerspace.local` or `Innerspace.cloud`. */
export class Innerspace extends InnerspaceApi {
  /** Connect to a console on your network, with an API key created on that console. */
  static local(options: LocalOptions): Innerspace {
    return new Innerspace(localTransport(PREFIX, options));
  }

  /** Connect to a console through the UniFi cloud, with a cloud API key. */
  static cloud(options: ConsoleOptions): Innerspace {
    return new Innerspace(consoleTransport(PREFIX, options));
  }
}
