from getpass import getpass
from netconf_common import connect, pretty

# Tafelnummer
x = 7

# Cisco-native YANG-configuratie
NATIVE_LOOP = f"""
<config xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
  <native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">
    <interface>
      <Loopback>
        <name>{200 + x}</name>
        <description>Via het native model, tafel {x}</description>
      </Loopback>
    </interface>
  </native>
</config>
"""

print("=== LAB 5 - VRAAG 17 ===")
print(f"Interface: Loopback{200 + x}")

with connect(getpass("Wachtwoord: ")) as m:
    print("Session-ID:", m.session_id)

    reply = m.edit_config(
        target="running",
        config=NATIVE_LOOP
    )

    pretty(reply)
