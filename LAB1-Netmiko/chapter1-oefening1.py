
from netmiko import ConnectHandler
from getpass import getpass

# Gegevens van onze virtuele Cisco-router
device = {
    "device_type": "cisco_ios",
    "host": "192.168.56.101",
    "username": "cisco",
    "password": getpass("Wachtwoord: ")
}

# SSH-verbinding maken
connection = ConnectHandler(**device)

try:
    print("=== VERBONDEN MET ROUTER ===")
    print(connection.find_prompt())

    # Cisco CLI-commando uitvoeren
    output = connection.send_command("show ip interface brief")

    # Resultaat tonen
    print("\n=== INTERFACES ===")
    print(output)

finally:
    # SSH-verbinding altijd afsluiten
    connection.disconnect()

print("\nVerbinding afgesloten.")
