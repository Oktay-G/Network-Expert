
from getpass import getpass
from netconf_common import connect, pretty

x = 7

CONFIG = f"""
<config xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">

  <native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">

    <hostname>CSR1kv-NC{x}</hostname>

    <router>
      <router-ospf xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-ospf">
        <ospf>
          <process-id>
            <id>{100 + x}</id>

            <network>
              <ip>10.51.{x}.0</ip>
              <wildcard>0.0.0.255</wildcard>
              <area>0</area>
            </network>

            <network>
              <ip>10.52.{x}.0</ip>
              <wildcard>0.0.0.255</wildcard>
              <area>0</area>
            </network>

          </process-id>
        </ospf>
      </router-ospf>
    </router>

  </native>

  <interfaces
    xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces"
    xmlns:ianaift="urn:ietf:params:xml:ns:yang:iana-if-type">

    <interface>
      <name>Loopback{300 + x}</name>
      <description>NETCONF LAB5 Loopback307</description>
      <type>ianaift:softwareLoopback</type>
      <enabled>true</enabled>
      <ipv4 xmlns="urn:ietf:params:xml:ns:yang:ietf-ip">
        <address>
          <ip>10.51.{x}.1</ip>
          <netmask>255.255.255.0</netmask>
        </address>
      </ipv4>
    </interface>

    <interface>
      <name>Loopback{400 + x}</name>
      <description>NETCONF LAB5 Loopback407</description>
      <type>ianaift:softwareLoopback</type>
      <enabled>true</enabled>
      <ipv4 xmlns="urn:ietf:params:xml:ns:yang:ietf-ip">
        <address>
          <ip>10.52.{x}.1</ip>
          <netmask>255.255.255.0</netmask>
        </address>
      </ipv4>
    </interface>

  </interfaces>

</config>
"""

print("=== LAB 5 - OPDRACHT 9A ===")
print("Hostname: CSR1kv-NC7")
print("Loopback307: 10.51.7.1/24")
print("Loopback407: 10.52.7.1/24")
print("OSPF-proces: 107")

with connect(getpass("Wachtwoord: ")) as m:
    print("Session-ID:", m.session_id)

    reply = m.edit_config(
        target="running",
        config=CONFIG
    )

    pretty(reply)
