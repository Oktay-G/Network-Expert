
from netconf_common import connect, pretty
from ncclient.operations import RPCError
from getpass import getpass

# ==========================================
# LAB 5 - OPDRACHT 6C
# OSPF toevoegen via NETCONF
# ==========================================

x = 5
OSPF_ID = 10

OSPF_NET = f"""
<config>
  <native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">
    <router>
      <router-ospf xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-ospf">
        <ospf>
          <process-id>
            <id>{OSPF_ID}</id>
            <network>
              <ip>10.50.{x}.0</ip>
              <wildcard>0.0.0.255</wildcard>
              <area>0</area>
            </network>
          </process-id>
        </ospf>
      </router-ospf>
    </router>
  </native>
</config>
"""

password = getpass("Wachtwoord: ")

try:
    with connect(password) as m:
        print("=== OSPF TOEVOEGEN VIA NETCONF ===")
        print("Session-ID:", m.session_id)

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
