
from netconf_common import connect, pretty
from ncclient.operations import RPCError
from getpass import getpass

# ==========================================
# LAB 5 - NETCONF IN DE PRAKTIJK
# Opdracht 6c - OSPF toevoegen
# ==========================================

x = 5
OSPF_ID = 10

# OSPF configureren via Cisco-IOS-XE-ospf
OSPF_NET = f"""
<config>
  <native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">
    <router>
      <ospf xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-ospf">
        <id>{OSPF_ID}</id>
        <network>
          <ip>10.50.{x}.0</ip>
          <mask>0.0.0.255</mask>
          <area>0</area>
        </network>
      </ospf>
    </router>
  </native>
</config>
"""

password = getpass("Wachtwoord: ")

try:
    with connect(password) as m:
        print("=== NETCONF VERBINDING ===")
        print("Session-ID:", m.session_id)

        print("\n=== OSPF CONFIGUREREN ===")
        print("OSPF-proces:", OSPF_ID)
        print(f"Network: 10.50.{x}.0")
        print("Wildcard: 0.0.0.255")
        print("Area: 0")

        reply = m.edit_config(
            target="running",
            config=OSPF_NET
        )

        pretty(reply)

except RPCError as e:
    print("\n=== NETCONF RPC-ERROR ===")
    print("Type:", e.type)
    print("Tag:", e.tag)
    print("Severity:", e.severity)
    print("Path:", e.path)
    print("Message:", e.message)

except Exception as e:
    print("\n=== FOUT ===")
    print(type(e).__name__, str(e))
