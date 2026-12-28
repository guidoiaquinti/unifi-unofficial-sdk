// List every device of every site, on a console in your network or through the UniFi cloud.
import { Network } from "unifi-unofficial-sdk/network";

const env = process.env;

function connect(): Network {
  if (env.UNIFI_CONSOLE_ID) {
    const baseUrl = env.UNIFI_CLOUD_URL ?? "https://api.ui.com"; // only tests change this
    return Network.cloud({ consoleId: env.UNIFI_CONSOLE_ID, apiKey: env.UNIFI_CLOUD_KEY!, baseUrl });
  }
  return Network.local({ baseUrl: env.UNIFI_CONSOLE_URL!, apiKey: env.UNIFI_LOCAL_KEY! });
}

const client = connect();
for await (const site of client.sites.listAll()) {
  for await (const device of client.devices.listAll(site.id)) {
    console.log(`${site.name}: ${device.name} (${device.model})`);
  }
}
