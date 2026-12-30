from netconf_common import connect, pretty
from ncclient.operations import RPCError
from getpass import getpass

CONFIG = """<config xmlns:nc="urn:ietf:params:xml:ns:netconf:base:1.0">
  <interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
    <interface nc:operation="delete"><name>Loopback105</name></interface>
  </interfaces>
</config>"""
with connect(getpass("Wachtwoord: ")) as m:
    try:
        pretty(m.edit_config(target="running", config=CONFIG))
    except RPCError as e:
        print("RPC-error:", "type=",e.type,"tag=",e.tag,"severity=",e.severity,"message=",e.message)
