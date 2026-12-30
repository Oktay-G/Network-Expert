
from netconf_common import connect, pretty
from ncclient.operations import RPCError
from getpass import getpass

# ==========================================
# LAB 5 - NETCONF IN DE PRAKTIJK
# Opdracht 6c - OSPF-network verwijderen
# ==========================================

HOST = "192.168.56.101"
x = 5
OSPF_ID = 10

# ==========================================
# XML - OSPF NETWORK VERWIJDEREN
# ==========================================

REMOVE_OSPF = f"""
<config xmlns:nc="urn:ietf:params:xml:ns:netconf:base:1.0">
  <native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">
    <router>
      <router-ospf xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-ospf">
        <ospf>
          <process-id>
            <id>{OSPF_ID}</id>
            <network nc:operation="remove">
              <ip>10.50.{x}.0</ip>
              <wildcard>0.0.0.255</wildcard>
            </network>
          </process-id>
        </ospf>
      </router-ospf>
    </router>
  </native>
</config>
"""

# ==========================================
# NETCONF VERBINDING
# ==========================================

password = getpass("Wachtwoord: ")

try:
    with connect(password) as m:

        print("=== OSPF NETWORK VERWIJDEREN ===")
        print("Session-ID:", m.session_id)
        print("OSPF-proces:", OSPF_ID)
        print(f"Network: 10.50.{x}.0")
        print("Operatie: remove")

        reply = m.edit_config(
            target="running",
            config=REMOVE_OSPF
        )

        pretty(reply)

        print("OSPF-network verwijderingsverzoek succesvol uitgevoerd.")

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
