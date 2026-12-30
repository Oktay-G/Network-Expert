
from netmiko import ConnectHandler
from getpass import getpass

device = {
    "device_type": "cisco_ios",
    "host": "192.168.56.101",
    "username": "cisco",
    "password": getpass("Wachtwoord: ")
}

with ConnectHandler(**device) as connection:

    print("\n=== VERBINDING ===")
    prompt = connection.find_prompt()
    print(prompt)

    if prompt != "CSR1kv#":
        raise RuntimeError("Onverwachte router. Gestopt.")

    # Controleren of de interface al bestaat
    bestaand = connection.send_command(
        "show running-config | section ^interface Loopback101"
    )

    if bestaand.strip():
        raise RuntimeError(
            "Loopback101 bestaat al. Geen wijzigingen uitgevoerd."
        )

    try:
        print("\n=== CONFIGURATIE TOEPASSEN ===")

        commands = [
            "interface Loopback101",
            "description CHAPTER1_OEFENING3"
        ]

        result = connection.send_config_set(commands)
        print(result)

        print("\n=== CONFIGURATIE CONTROLEREN ===")

        output = connection.send_command(
            "show running-config | section ^interface Loopback101"
        )
        print(output)

        if "description CHAPTER1_OEFENING3" not in output:
            raise RuntimeError("Configuratie niet bevestigd.")

        print("\nPASS: Interface correct aangemaakt.")

    finally:
        print("\n=== CONFIGURATIE TERUGDRAAIEN ===")

        connection.send_config_set([
            "no interface Loopback101"
        ])

        controle = connection.send_command(
            "show running-config | section ^interface Loopback101"
        )

        if not controle.strip():
            print("PASS: Loopback101 verwijderd.")
        else:
            print("WAARSCHUWING: Controleer Loopback101.")

print("\n=== OEFENING AFGEROND ===")
