
from netmiko import ConnectHandler
from getpass import getpass

device = {
    "device_type": "cisco_ios",
    "host": "192.168.56.101",
    "username": "cisco",
    "password": getpass("Wachtwoord: ")
}

with ConnectHandler(**device) as connection:
    print("Verbonden met de router!")

    output = connection.send_command(
        "show ip interface brief"
    )

    print(output)
