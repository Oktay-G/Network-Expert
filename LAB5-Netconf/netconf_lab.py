
from ncclient import manager
from ncclient.operations import RPCError
from getpass import getpass
import xml.dom.minidom

# ==========================================
# LAB 5 - NETCONF IN DE PRAKTIJK
# Opdracht 6a - Hostname wijzigen
# ==========================================

# Cisco CSR1000v in VirtualBox
HOST = "192.168.56.101"
PORT = 830
USER = "student"
PASSWORD = getpass("Wachtwoord: ")

# Tafelnummer
x = 5

# ==========================================
# NETCONF VERBINDING
# ==========================================

def connect():
    return manager.connect(
        host=HOST,
        port=PORT,
        username=USER,
        password=PASSWORD,
        hostkey_verify=False,
        allow_agent=False,
        look_for_keys=False,
        device_params={"name": "iosxe"},
        timeout=30,
    )


# ==========================================
# XML LEESBAAR WEERGEVEN
# ==========================================

def pretty(reply):
    print(
        xml.dom.minidom.parseString(
            reply.xml
        ).toprettyxml(indent="  ")
    )


# ==========================================
# OPDRACHT 6A - HOSTNAME WIJZIGEN
# ==========================================

HOSTNAME = f"""
<config>
  <native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">
    <hostname>CSR1kv-NC{x}</hostname>
  </native>
</config>
"""


# ==========================================
# SCRIPT UITVOEREN
# ==========================================

try:
    with connect() as m:
        print("=== NETCONF VERBINDING ===")
        print("Session-ID:", m.session_id)

        print("\n=== HOSTNAME WIJZIGEN ===")
        print("Nieuwe hostname:", f"CSR1kv-NC{x}")

        reply = m.edit_config(
            target="running",
            config=HOSTNAME
        )

        pretty(reply)

        print("Hostname succesvol gewijzigd via NETCONF.")

except RPCError as e:
    print("\n=== NETCONF RPC-ERROR ===")
    print("Type:", e.type)
    print("Tag:", e.tag)
    print("Severity:", e.severity)
    print("Message:", e.message)

except Exception as e:
    print("\n=== FOUT ===")
    print(type(e).__name__, str(e))
