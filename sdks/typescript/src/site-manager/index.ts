import { type CloudOptions, cloudTransport } from "../core/http.js";
import { SiteManagerApi } from "./generated/api.js";

export * from "./generated/api.js";
export * from "./generated/types.js";

/** Site Manager runs in the UniFi cloud. Create a client with `SiteManager.cloud`. */
export class SiteManager extends SiteManagerApi {
  static cloud(options: CloudOptions): SiteManager {
    return new SiteManager(cloudTransport(options));
  }
}
