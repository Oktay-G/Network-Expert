
from netconf_common import connect, pretty
from ncclient.operations import RPCError
from getpass import getpass

# Lab 5 - Opdracht 6b
# OSPF uitlezen met de juiste Cisco IOS XE-structuur

FILTER_OSPF = """
<native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">
  <router>
    <router-ospf xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-ospf">
      <ospf>
        <process-id>
          <id>10</id>
        </process-id>
      </ospf>
    </router-ospf>
  </router>
</native>
"""

password = getpass("Wachtwoord: ")

try:
    with connect(password) as m:
        print("=== OSPF VIA NETCONF ===")
        print("Session-ID:", m.session_id)

        reply = m.get_config(
            source="running",
            filter=("subtree", FILTER_OSPF)
        )

        pretty(reply)

except RPCError as e:
    print("NETCONF RPC-ERROR")
    print("Type:", e.type)
    print("Tag:", e.tag)
    print("Message:", e.message)

except Exception as e:
    print("FOUT:", type(e).__name__, str(e))
