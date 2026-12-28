import { type CloudOptions, cloudTransport } from "../core/http.js";
import { MobilityApi } from "./generated/api.js";

export * from "./generated/api.js";
export * from "./generated/types.js";

/** Mobility runs in the UniFi cloud. Create a client with `Mobility.cloud`. */
export class Mobility extends MobilityApi {
  static cloud(options: CloudOptions): Mobility {
    return new Mobility(cloudTransport(options));
  }
}
