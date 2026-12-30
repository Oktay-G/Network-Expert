
from netconf_common import connect, pretty
from ncclient.operations import RPCError
from getpass import getpass

# ==========================================
# LAB 5 - OPDRACHT 7
# NETCONF RPC-fouten afhandelen
# ==========================================

x = 5

# 'enabled' verwacht een boolean: true of false.
# Wij gebruiken bewust de ongeldige waarde 'maybe'.

BAD = f"""
<config>
  <interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
    <interface>
      <name>Loopback{100 + x}</name>
      <enabled>maybe</enabled>
    </interface>
  </interfaces>
</config>
"""

password = getpass("Wachtwoord: ")

try:
    with connect(password) as m:
        print("=== NETCONF FOUTAFHANDELING ===")
        print("Session-ID:", m.session_id)

        reply = m.edit_config(
            target="running",
            config=BAD
        )

        pretty(reply)

except RPCError as e:
    print("\n=== RPC-ERROR GEDETECTEERD ===")
    print("Type:", e.type)
    print("Tag:", e.tag)
    print("Severity:", e.severity)
    print("Path:", e.path)
    print("Message:", e.message)

except Exception as e:
    print("\n=== ANDERE FOUT ===")
    print(type(e).__name__, str(e))
