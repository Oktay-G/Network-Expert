from netconf_common import connect
from getpass import getpass

with connect(getpass("Wachtwoord: ")) as m:
    capabilities = list(m.server_capabilities)
    print("Session-ID:", m.session_id)
    print("Aantal capabilities:", len(capabilities))
    for cap in capabilities:
        if "module=ietf-interfaces&" in cap or "module=Cisco-IOS-XE-native&" in cap:
            print(cap)
