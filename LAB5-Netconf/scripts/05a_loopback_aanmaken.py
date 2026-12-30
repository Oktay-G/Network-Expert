from netconf_common import connect, pretty
from getpass import getpass

x = 5
CONFIG = f"""<config>
  <interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces"
              xmlns:ianaift="urn:ietf:params:xml:ns:yang:iana-if-type">
    <interface>
      <name>Loopback{100 + x}</name>
      <description>Aangemaakt via NETCONF door tafel {x}</description>
      <type>ianaift:softwareLoopback</type>
      <enabled>true</enabled>
      <ipv4 xmlns="urn:ietf:params:xml:ns:yang:ietf-ip">
        <address><ip>10.50.{x}.1</ip><netmask>255.255.255.0</netmask></address>
      </ipv4>
    </interface>
  </interfaces>
</config>"""
with connect(getpass("Wachtwoord: ")) as m:
    pretty(m.edit_config(target="running", config=CONFIG))
