
from netconf_common import connect, pretty
from ncclient.operations import RPCError
from getpass import getpass

# ==========================================
# LAB 5 - NETCONF IN DE PRAKTIJK
# Opdracht 6b - OSPF-configuratie uitlezen
# ==========================================

FILTER_OSPF = """
<native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">
  <router>
    <ospf xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-ospf"/>
  </router>
</native>
"""

password = getpass("Wachtwoord: ")

try:
    with connect(password) as m:
        print("=== NETCONF VERBINDING ===")
        print("Session-ID:", m.session_id)

        print("\n=== OSPF-CONFIGURATIE ===")

        reply = m.get_config(
            source="running",
            filter=("subtree", FILTER_OSPF)
        )

        pretty(reply)

except RPCError as e:
    print("\n=== NETCONF RPC-ERROR ===")
    print("Type:", e.type)
    print("Tag:", e.tag)
    print("Severity:", e.severity)
    print("Message:", e.message)

except Exception as e:
    print("\n=== FOUT ===")
    print(type(e).__name__, str(e))
