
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

    up = []
    down = []
    admin_down = []

    for line in output.splitlines()[1:]:
        parts = line.split()

        if len(parts) < 6:
            continue

        name = parts[0]
        status = " ".join(parts[4:-1])

        if status == "up":
            up.append(name)
        elif status == "administratively down":
            admin_down.append(name)
        elif status == "down":
            down.append(name)

    print("\n=== INTERFACE STATUS ===")
    print(f"UP ({len(up)}): {up}")
    print(f"DOWN ({len(down)}): {down}")
    print(f"ADMIN DOWN ({len(admin_down)}): {admin_down}")
