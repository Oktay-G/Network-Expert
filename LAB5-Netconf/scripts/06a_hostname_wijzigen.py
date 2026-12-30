from netconf_common import connect, pretty
from getpass import getpass

CONFIG = """<config xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
  <native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">
    <hostname>CSR1kv-NC5</hostname>
  </native>
</config>"""
with connect(getpass("Wachtwoord: ")) as m:
    pretty(m.edit_config(target="running", config=CONFIG))
