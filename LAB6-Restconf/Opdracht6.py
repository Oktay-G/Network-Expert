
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


x = 7

NAME = f"Loopback{100 + x}"
PAD = f"ietf-interfaces:interfaces/interface={quote(NAME, safe='')}"

BODY = {
    "ietf-interfaces:interface": {
        "name": NAME,
        "description": f"Aangemaakt via RESTCONF door tafel {x}",
        "type": "iana-if-type:softwareLoopback",
        "enabled": True,
        "ietf-ip:ipv4": {
            "address": [
                {
                    "ip": f"10.50.{x}.1",
                    "netmask": "255.255.255.0"
                }
            ]
        }
    }
}

PATCH_BODY = {
    "ietf-interfaces:interface": {
        "name": NAME,
        "description": "Gewijzigd via PATCH"
    }
}

r = call("PATCH", PAD, PATCH_BODY)
print(r.text)
