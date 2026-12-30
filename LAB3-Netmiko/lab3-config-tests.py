
import unittest
import runpy
from pathlib import Path

MAP = Path(__file__).resolve().parent

router = runpy.run_path(str(MAP / "lab3-R1.py"))
switch = runpy.run_path(str(MAP / "lab3-SW1.py"))

r1 = router["build_commands"]()
sw1 = switch["build_commands"]()


def section(commands, header):
    start = commands.index(header) + 1
    end = commands.index("exit", start)
    return commands[start:end]


class Lab3ConfiguratieTests(unittest.TestCase):

    def test_router_hostname(self):
        self.assertIn("hostname LAB-SR7-R01", r1)

    def test_router_vlan_interfaces(self):
        adressen = {
            17: "172.16.7.2",
            27: "172.16.7.66",
            37: "172.16.7.130",
            47: "172.16.7.194",
        }

        for vlan, adres in adressen.items():
            with self.subTest(vlan=vlan):
                interface = section(
                    r1,
                    f"interface GigabitEthernet0/0/0.{vlan}"
                )
                self.assertIn(
                    f"encapsulation dot1Q {vlan}", interface
                )
                self.assertIn(
                    f"ip address {adres} 255.255.255.192",
                    interface
                )

    def test_router_ospf(self):
        ospf = section(r1, "router ospf 10")
        self.assertIn(
            "network 10.199.66.192 0.0.0.31 area 0",
            ospf
        )
        self.assertIn(
            "network 172.16.7.192 0.0.0.63 area 0",
            ospf
        )

    def test_router_acls(self):
        self.assertIn(
            "ip access-list extended OUTSIDE_IN", r1
        )
        self.assertIn(
            "ip access-list extended INSIDE_OUT", r1
        )
        self.assertIn("ip access-group OUTSIDE_IN in", r1)
        self.assertIn("ip access-group INSIDE_OUT out", r1)

    def test_switch_vlans(self):
        for vlan in (17, 27, 37, 47, 99):
            with self.subTest(vlan=vlan):
                self.assertIn(f"vlan {vlan}", sw1)

    def test_switch_accesspoorten(self):
        poorten = {
            "1-5": 27,
            "6-10": 37,
            "11-20": 47,
            "21-22": 17,
        }

        for bereik, vlan in poorten.items():
            with self.subTest(bereik=bereik):
                config = section(
                    sw1,
                    f"interface range GigabitEthernet1/0/{bereik}"
                )
                self.assertIn("switchport mode access", config)
                self.assertIn(
                    f"switchport access vlan {vlan}", config
                )

    def test_switch_trunk_en_management(self):
        trunk = section(
            sw1,
            "interface range GigabitEthernet1/0/23-24"
        )
        self.assertIn("switchport mode trunk", trunk)
        self.assertIn(
            "switchport trunk native vlan 99", trunk
        )

        beheer = section(sw1, "interface Vlan17")
        self.assertIn(
            "ip address 172.16.7.4 255.255.255.192",
            beheer
        )
        self.assertIn(
            "ip default-gateway 172.16.7.2", sw1
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
