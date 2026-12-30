from netconf_common import connect, pretty
from getpass import getpass

FILTER = """<interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
  <interface><name>Loopback105</name></interface>
</interfaces>"""
with connect(getpass("Wachtwoord: ")) as m:
    pretty(m.get_config(source="running", filter=("subtree", FILTER)))
