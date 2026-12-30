
import json
from getpass import getpass
from urllib.parse import quote

import requests

requests.packages.urllib3.disable_warnings()

HOST = "192.168.56.101"
USER = "cisco"
PASSWORD = getpass("Wachtwoord: ")

BASE = f"https://{HOST}/restconf/data"

HEADERS = {
    "Accept": "application/yang-data+json",
    "Content-Type": "application/yang-data+json",
}


def call(method, path, body=None):
    r = requests.request(
        method,
        f"{BASE}/{path}",
        auth=(USER, PASSWORD),
        headers=HEADERS,
        data=json.dumps(body) if body else None,
        verify=False,
        timeout=30,
    )

    print(method, path, "->", r.status_code)
    return r


r = call("GET", "ietf-interfaces:interfaces")

print(r)
print(json.dumps(r.json(), indent=4))

print("\n=== INTERFACE OVERZICHT ===")

for itf in r.json()["ietf-interfaces:interfaces"]["interface"]:
    ipv4 = itf.get("ietf-ip:ipv4", {}).get("address", [])
    ip = ipv4[0]["ip"] if ipv4 else "-"

    print(f'{itf["name"]:28} {str(itf["enabled"]):6} {ip}')
