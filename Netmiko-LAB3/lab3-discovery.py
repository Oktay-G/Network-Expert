
from getpass import getpass
from netmiko import ConnectHandler

device = {
    "device_type": "cisco_ios",
    "host": "192.168.56.101",
    "username": "cisco",
    "password": getpass("Wachtwoord: "),
}

commands = {
    "CDP NEIGHBORS": "show cdp neighbors",
    "LLDP NEIGHBORS": "show lldp neighbors",
    "ARP TABLE": "show ip arp",
    "INTERFACES": "show ip interface brief",
}

print("\n=== LAB 3 - NETWORK DISCOVERY ===")

with ConnectHandler(**device) as connection:
    print(f"\nVerbonden met: {connection.find_prompt()}")

    for title, command in commands.items():
        print(f"\n=== {title} ===")

        output = connection.send_command(command)

        if "not enabled" in output.lower():
            print("Protocol is niet ingeschakeld.")
        elif output.strip():
            print(output)
        else:
            print("Geen gegevens gevonden.")

print("\n=== DISCOVERY VOLTOOID ===")
print("Geen configuratiewijzigingen uitgevoerd.")
