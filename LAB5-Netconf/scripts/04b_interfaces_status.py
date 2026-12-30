from netconf_common import connect, pretty
from getpass import getpass

FILTER = """<interfaces-state xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
  <interface><name/><oper-status/></interface>
</interfaces-state>"""
with connect(getpass("Wachtwoord: ")) as m:
    print("GET-CONFIG:")
    pretty(m.get_config(source="running", filter=("subtree", FILTER)))
    print("GET:")
    pretty(m.get(filter=("subtree", FILTER)))
