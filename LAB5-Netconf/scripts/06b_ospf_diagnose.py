
from netconf_common import connect, pretty
from ncclient.operations import RPCError
from getpass import getpass
from pathlib import Path

# Lab 5 - Opdracht 6b
# Diagnose: Cisco native configuratie uitlezen

FILTER_NATIVE = """
<native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native"/>
"""

password = getpass("Wachtwoord: ")

try:
    with connect(password) as m:
        print("=== NETCONF VERBINDING ===")
        print("Session-ID:", m.session_id)

        print("\n=== NATIVE CONFIGURATIE OPVRAGEN ===")

        reply = m.get_config(
            source="running",
            filter=("subtree", FILTER_NATIVE)
        )

        # Volledige XML bewaren
        output = Path(__file__).resolve().parent.parent / "ospf_diagnose.xml"
        output.write_text(reply.xml, encoding="utf-8")

        print("XML opgeslagen in:", output)
        print("Aantal tekens:", len(reply.xml))

        # Onderzoek of het XML-antwoord OSPF bevat
        if "ospf" in reply.xml.lower():
            print("OSPF gevonden in de XML.")
        else:
            print("Geen OSPF gevonden in de XML.")

except RPCError as e:
    print("NETCONF RPC-ERROR")
    print("Type:", e.type)
    print("Tag:", e.tag)
    print("Message:", e.message)

except Exception as e:
    print("FOUT:", type(e).__name__, str(e))
