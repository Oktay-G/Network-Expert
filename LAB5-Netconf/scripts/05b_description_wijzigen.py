from netconf_common import connect, pretty
from getpass import getpass

CONFIG = """<config>
  <interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
    <interface>
      <name>Loopback105</name>
      <description>Gewijzigd via NETCONF - Lab 5</description>
    </interface>
  </interfaces>
</config>"""
with connect(getpass("Wachtwoord: ")) as m:
    pretty(m.edit_config(target="running", config=CONFIG))
