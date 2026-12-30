
from netmiko import ConnectHandler
from getpass import getpass

# Lijst van netwerktoestellen
devices = [
    {
        "name": "CSR1000v",
        "host": "192.168.56.101"
    }
]

username = "cisco"
password = getpass("Wachtwoord: ")

# Alle toestellen één voor één controleren
for device in devices:

    print(f"\n=== VERBINDEN MET {device['name']} ===")

    connection_data = {
        "device_type": "cisco_ios",
        "host": device["host"],
        "username": username,
        "password": password
    }

    try:
        with ConnectHandler(**connection_data) as connection:

            print("Verbonden met:", connection.find_prompt())

            output = connection.send_command(
                "show ip interface brief"
            )

            print("\n=== INTERFACES ===")
            print(output)

    except Exception as error:
        print(f"Verbinding mislukt: {error}")

print("\n=== ALLE DEVICES GECONTROLEERD ===")
