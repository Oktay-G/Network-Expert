
from netmiko import ConnectHandler
from getpass import getpass
from pathlib import Path

device = {
    "device_type": "cisco_ios",
    "host": "192.168.56.101",
    "username": "cisco",
    "password": getpass("Wachtwoord: ")
}

with ConnectHandler(**device) as connection:
    print("=== VERBONDEN MET ROUTER ===")
    print(connection.find_prompt())

    print("\n=== INTERFACES ===")
    print(connection.send_command("show ip interface brief"))

    print("\n=== ROUTING ===")
    print(connection.send_command("show ip route"))

    print("\n=== OSPF ===")
    print(connection.send_command("show ip ospf neighbor"))

    config = connection.send_command("show running-config")

    backup_dir = Path.home() / "router-backups"
    backup_dir.mkdir(exist_ok=True)
    backup_dir.chmod(0o700)

    backup = backup_dir / "CSR1000v-LAB3-verification.cfg"
    backup.write_text(config + "\n")
    backup.chmod(0o600)

    print("\n=== RUNNING CONFIG ===")
    print("Configuratie lokaal opgeslagen:", backup)
    print("Controleer het bestand lokaal; voeg het niet toe aan Git.")

print("\nVerbinding afgesloten.")
