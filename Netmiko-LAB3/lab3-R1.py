#!/usr/bin/env python3
"""Lab 3 Netmiko - R1, tafel 7.

VEILIGE VOORBEREIDING: dit script toont uitsluitend de configuratie.
Het maakt geen SSH-verbinding en verandert niets op een router.
Deel 2 uit de lectoropdracht is hier als commandolijst voorbereid.
"""

TABLE = 7
HOSTNAME = f"LAB-SR{TABLE}-R01"

# Volgens Lab 3 en de Lab 1-adressering van tafel 7.
VLANS = (
    (17, "Management", "172.16.7.2"),
    (27, "VM-Hosts", "172.16.7.66"),
    (37, "Appliance-Servers", "172.16.7.130"),
    (47, "Data-Users", "172.16.7.194"),
)
MASK = "255.255.255.192"


def build_commands():
    commands = [
        f"hostname {HOSTNAME}",
        "interface GigabitEthernet0/0/0",
        "description LAN-uplink-naar-SW1",
        "no ip address",
        "no shutdown",
        "exit",
    ]

    for vlan_id, vlan_name, address in VLANS:
        commands.extend([
            f"interface GigabitEthernet0/0/0.{vlan_id}",
            f"description VLAN{vlan_id}-{vlan_name}",
            f"encapsulation dot1Q {vlan_id}",
            f"ip address {address} {MASK}",
        ])
        if vlan_id == 47:
            commands.append("ip helper-address 10.199.64.66")
        commands.append("exit")

    commands.extend([
        "interface GigabitEthernet0/0/0.99",
        "encapsulation dot1Q 99 native",
        "exit",
        "interface GigabitEthernet0/0/1",
        "description Uplink-naar-Centraal-Netwerk",
        "ip address 10.199.66.207 255.255.255.224",
        "no shutdown",
        "exit",
        # Lab 3 noemt expliciet OSPF-process 10 (Lab 1 gebruikt process 7).
        "router ospf 10",
        "network 10.199.66.192 0.0.0.31 area 0",
        "network 172.16.7.192 0.0.0.63 area 0",
        # Lab 3-voorbeeld gebruikt 'default-information originate'.
        "default-information originate",
        "exit",
        "ip access-list extended OUTSIDE_IN",
        "permit ospf any any",
        "deny ip any 172.16.7.0 0.0.0.63",
        "permit ip any 172.16.7.64 0.0.0.63",
        "permit ip any 172.16.7.128 0.0.0.63",
        "permit ip any 172.16.7.192 0.0.0.63",
        "exit",
        "ip access-list extended INSIDE_OUT",
        "permit ospf any any",
        "deny ip 172.16.7.0 0.0.0.63 any",
        "permit ip 172.16.7.64 0.0.0.63 any",
        "permit ip 172.16.7.128 0.0.0.63 any",
        "permit ip 172.16.7.192 0.0.0.63 any",
        "exit",
        "interface GigabitEthernet0/0/1",
        "ip access-group OUTSIDE_IN in",
        "ip access-group INSIDE_OUT out",
        "exit",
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
    print("LAB 3 | TAFEL 7 | R1 | ALLEEN PREVIEW - GEEN SSH OF CONFIGURATIE")
    print("BELANGRIJK: Lab 1 gebruikt OSPF 7; Lab 3 vraagt OSPF 10.")
    print("ACL's en default-information originate moeten op PXL eerst geverifieerd worden.")
    print("Dit voorbeeld is NIET bedoeld voor CSR1000v (192.168.56.101).\n")
    for number, cmd in enumerate(build_commands(), start=1):
        print(f"{number:02d}. {cmd}")
