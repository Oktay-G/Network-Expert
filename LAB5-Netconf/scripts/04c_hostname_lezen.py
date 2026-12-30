from netconf_common import connect, pretty
from getpass import getpass

FILTER = """<native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">
  <hostname/>
</native>"""
with connect(getpass("Wachtwoord: ")) as m:
    pretty(m.get_config(source="running", filter=("subtree", FILTER)))
