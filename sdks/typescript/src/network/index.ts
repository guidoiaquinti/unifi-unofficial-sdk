import { type ConsoleOptions, type LocalOptions, consoleTransport, localTransport } from "../core/http.js";
import { NetworkApi } from "./generated/api.js";

export * from "./generated/api.js";
export * from "./generated/types.js";

const PREFIX = "/proxy/network/integration";

/** Network runs on a console. Create a client with `Network.local` or `Network.cloud`. */
export class Network extends NetworkApi {
  /** Connect to a console on your network, with an API key created on that console. */
  static local(options: LocalOptions): Network {
    return new Network(localTransport(PREFIX, options));
  }

  /** Connect to a console through the UniFi cloud, with a cloud API key. */
  static cloud(options: ConsoleOptions): Network {
    return new Network(consoleTransport(PREFIX, options));
  }
}
