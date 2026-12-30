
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

OSPF_PAD = (
    "Cisco-IOS-XE-native:native/router/"
    "Cisco-IOS-XE-ospf:router-ospf/ospf/process-id=107"
)

OSPF_BODY = {
    "Cisco-IOS-XE-ospf:process-id": {
        "id": 107,
        "network": [
            {
                "ip": "10.50.7.0",
                "wildcard": "0.0.0.255",
                "area": 0
            }
        ]
    }
}

r = call("PATCH", OSPF_PAD, OSPF_BODY)
print(r.text)