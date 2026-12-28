"""List every device of every site, on a console in your network or through the UniFi cloud."""

import os

from unifi_unofficial_sdk.network import Network


def connect() -> Network:
    if console_id := os.environ.get("UNIFI_CONSOLE_ID"):
        cloud = os.environ.get("UNIFI_CLOUD_URL", "https://api.ui.com")  # only tests change this
        return Network.cloud(console_id=console_id, api_key=os.environ["UNIFI_CLOUD_KEY"], base_url=cloud)
    return Network.local(base_url=os.environ["UNIFI_CONSOLE_URL"], api_key=os.environ["UNIFI_LOCAL_KEY"])


with connect() as client:
    for site in client.sites.iter_all():
        for device in client.devices.iter_all(site_id=site.id):
            print(f"{site.name}: {device.name} ({device.model})")
