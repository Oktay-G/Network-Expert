
from netmiko import ConnectHandler
from getpass import getpass

device = {
    "device_type": "cisco_ios",
    "host": "192.168.56.101",
    "username": "cisco",
    "password": getpass("Wachtwoord: ")
}

with ConnectHandler(**device) as connection:

    output = connection.send_command("show ip interface brief")

    print("\n=== INTERFACE OVERZICHT ===")
    print(output)

    totaal = 0
    actief = 0

    for regel in output.splitlines()[1:]:
        kolommen = regel.split()

        if len(kolommen) < 6:
            continue

        totaal += 1

        status = kolommen[-2].lower()
        protocol = kolommen[-1].lower()

        if status == "up" and protocol == "up":
            actief += 1

    print("\n=== ANALYSE ===")
    print(f"Totaal interfaces: {totaal}")
    print(f"Actieve interfaces: {actief}")
    print(f"Niet-actieve interfaces: {totaal - actief}")

print("\nSSH-verbinding afgesloten.")
