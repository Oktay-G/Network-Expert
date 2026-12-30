from netconf_common import connect, pretty
from getpass import getpass

CONFIG = """<config xmlns:nc="urn:ietf:params:xml:ns:netconf:base:1.0">
  <interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
    <interface nc:operation="remove"><name>Loopback105</name></interface>
  </interfaces>
</config>"""
with connect(getpass("Wachtwoord: ")) as m:
    pretty(m.edit_config(target="running", config=CONFIG))
