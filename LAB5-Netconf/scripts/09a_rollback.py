from getpass import getpass
from netconf_common import connect, pretty

ROLLBACK = """
<config xmlns="urn:ietf:params:xml:ns:netconf:base:1.0"
        xmlns:nc="urn:ietf:params:xml:ns:netconf:base:1.0">

  <native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">

    <hostname>CSR1kv</hostname>

    <router>
      <router-ospf xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-ospf">
        <ospf>
          <process-id nc:operation="remove">
            <id>107</id>
          </process-id>
        </ospf>
      </router-ospf>
    </router>

  </native>

  <interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">

    <interface nc:operation="remove">
      <name>Loopback307</name>
    </interface>

    <interface nc:operation="remove">
      <name>Loopback407</name>
    </interface>

  </interfaces>

</config>
"""

print("=== LAB 5 - OPDRACHT 9A - ROLLBACK ===")

with connect(getpass("Wachtwoord: ")) as m:
    print("Session-ID:", m.session_id)

    reply = m.edit_config(
        target="running",
        config=ROLLBACK
    )

    pretty(reply)
