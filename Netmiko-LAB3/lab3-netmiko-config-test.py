
import re
from pathlib import Path
from getpass import getpass
from netmiko import ConnectHandler

device = {
    "device_type": "cisco_ios",
    "host": "192.168.56.101",
    "username": "cisco",
    "password": getpass("Wachtwoord: "),
}

print("=== LAB 3 - ECHTE CONFIGURATIE VIA NETMIKO ===")

with ConnectHandler(**device) as connection:

    prompt = connection.find_prompt()
    print(f"\nVerbonden met: {prompt}")

    # Controleer dat we op de juiste oefenrouter zitten.
    interfaces = connection.send_command("show ip interface brief")

    if not prompt.startswith("CSR1kv#"):
        raise RuntimeError("Onverwachte router. Configuratie afgebroken.")

    if not re.search(
        r"^GigabitEthernet1\s+192\.168\.56\.101\s+.*up\s+up\s*$",
        interfaces,
        re.MULTILINE,
    ):
        raise RuntimeError("Managementinterface niet zoals verwacht.")

    running_config = connection.send_command("show running-config")

    if re.search(r"^interface Loopback307\s*$", running_config, re.MULTILINE):
        raise RuntimeError(
            "Loopback307 bestaat al. Er wordt niets gewijzigd."
        )

    # Bewaar een back-up buiten de Git-repository.
    backup_dir = Path.home() / "router-backups"
    backup_dir.mkdir(mode=0o700, exist_ok=True)
    backup_dir.chmod(0o700)

    backup = backup_dir / "CSR1000v-before-netmiko-config-test.cfg"
    backup.write_text(running_config + "\n")
    backup.chmod(0o600)

    print(f"\nBack-up opgeslagen: {backup}")

    # Testconfiguratie: geen IP-adres, routing of ACL's.
    commands = [
        "interface Loopback307",
        "description LAB3_NETMIKO_TEST",
    ]

    configuration_started = False

    try:
        print("\n=== CONFIGURATIE TOEPASSEN ===")

        configuration_started = True
        result = connection.send_config_set(commands)
        print(result)

        print("\n=== CONFIGURATIE VERIFIEREN ===")

        verification = connection.send_command(
            "show running-config | section ^interface Loopback307"
        )
        print(verification)

        if "description LAB3_NETMIKO_TEST" not in verification:
            raise RuntimeError("Configuratie niet bevestigd.")

        print("\nPASS: Netmiko heeft de configuratie toegepast.")

    finally:
        if configuration_started:
            print("\n=== TESTCONFIGURATIE TERUGDRAAIEN ===")

            try:
                result = connection.send_config_set(
                    ["no interface Loopback307"]
                )
                print(result)

                remaining = connection.send_command(
                    "show running-config | section ^interface Loopback307"
                )

                if remaining.strip():
                    print("WAARSCHUWING: Controleer Loopback307 handmatig.")
                else:
                    print("PASS: Loopback307 is verwijderd.")

            except Exception as error:
                print(f"WAARSCHUWING: Rollback niet bevestigd: {error}")
                print("Controleer de interface handmatig via SSH.")

print("\n=== TEST AFGEROND ===")
