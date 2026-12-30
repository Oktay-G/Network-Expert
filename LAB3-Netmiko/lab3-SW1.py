#!/usr/bin/env python3
"""Lab 3 Netmiko - SW1, tafel 7.

VEILIGE VOORBEREIDING: dit script toont uitsluitend de configuratie.
Het maakt geen SSH-verbinding en verandert niets op een switch.
Deel 3 uit de lectoropdracht is hier als commandolijst voorbereid.
"""

TABLE = 7
HOSTNAME = f"LAB-SR{TABLE}-SW01"
VLANS = {
    17: "Management",
    27: "VM-Hosts",
    37: "Appliance-Servers",
    47: "Data-Users",
    99: "Native-Vlan",
}


def build_commands():
    commands = [f"hostname {HOSTNAME}"]

    for vlan_id, vlan_name in VLANS.items():
        commands.extend([f"vlan {vlan_id}", f"name {vlan_name}", "exit"])

    # Poortindeling exact volgens deel 3 van Lab 3.
    for first, last, vlan_id in ((1, 5, 27), (6, 10, 37), (11, 20, 47), (21, 22, 17)):
        commands.extend([
            f"interface range GigabitEthernet1/0/{first}-{last}",
            "switchport mode access",
            f"switchport access vlan {vlan_id}",
            "no shutdown",
            "exit",
        ])

    # Lab 3 noemt zowel poort 23 als 24 als uplink.
    commands.extend([
        "interface range GigabitEthernet1/0/23-24",
        "switchport mode trunk",
        "switchport trunk allowed vlan 17,27,37,47,99",
        "switchport trunk native vlan 99",
        "no shutdown",
        "exit",
        "interface Vlan17",
        "description Management-SW01",
        "ip address 172.16.7.4 255.255.255.192",
        "no shutdown",
        "exit",
        "ip default-gateway 172.16.7.2",
    ])
    return commands


def send_config_later(device, commands):
    """Netmiko-bouwblok voor wanneer de fysieke PXL-configuratie veilig is bevestigd.

    Deze functie wordt NERGENS automatisch aangeroepen. Bij normaal uitvoeren
    met `python3 lab3-*.py` wordt alleen een preview getoond.
    """
    from netmiko import ConnectHandler

    with ConnectHandler(**device) as connection:
        return connection.send_config_set(commands)


if __name__ == "__main__":
    print("LAB 3 | TAFEL 7 | SW1 | ALLEEN PREVIEW - GEEN SSH OF CONFIGURATIE")
    print("BELANGRIJK: Lab 1 documenteert alleen Gi1/0/24 als trunk.")
    print("Controleer Gi1/0/23 en overige switchpoorten eerst fysiek op PXL.")
    print("Dit voorbeeld is NIET bedoeld voor CSR1000v (192.168.56.101).\n")
    for number, cmd in enumerate(build_commands(), start=1):
        print(f"{number:02d}. {cmd}")
