from getpass import getpass
from netconf_common import connect, pretty

x = 7

DELETE_LOOP = f"""
<config xmlns="urn:ietf:params:xml:ns:netconf:base:1.0"
        xmlns:nc="urn:ietf:params:xml:ns:netconf:base:1.0">
  <native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">
    <interface>
      <Loopback nc:operation="remove">
        <name>{200 + x}</name>
      </Loopback>
    </interface>
  </native>
</config>
"""

print("=== LAB 5 - LOOPBACK VERWIJDEREN ===")
print(f"Interface: Loopback{200 + x}")

with connect(getpass("Wachtwoord: ")) as m:
    print("Session-ID:", m.session_id)

    reply = m.edit_config(
        target="running",
        config=DELETE_LOOP
    )

    pretty(reply)
