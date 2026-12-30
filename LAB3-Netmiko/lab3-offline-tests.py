
import unittest
from pathlib import Path

BASE = Path.home() / "network-expert-referenties" / "lab1-tafel7"


class Lab1ReferentieTests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.r1 = (BASE / "R1.cfg").read_text()
        cls.sw1 = (BASE / "SW1.cfg").read_text()

    def test_router_hostname(self):
        self.assertIn("hostname Router", self.r1)

    def test_router_vlan_interfaces(self):
        ip_adressen = {
            17: "172.16.7.2",
            27: "172.16.7.66",
            37: "172.16.7.130",
            47: "172.16.7.194",
        }

        for vlan, ip in ip_adressen.items():
            with self.subTest(vlan=vlan):
                self.assertIn(
                    f"interface GigabitEthernet0/0/0.{vlan}",
                    self.r1
                )
                self.assertIn(
                    f"ip address {ip} 255.255.255.192",
                    self.r1
                )

    def test_router_dhcp_relay(self):
        self.assertIn(
            "ip helper-address 10.199.64.66",
            self.r1
        )

    def test_router_ospf_lab1(self):
        self.assertIn("router ospf 7", self.r1)

    def test_switch_vlans(self):
        for vlan in (17, 27, 37, 47, 99):
            with self.subTest(vlan=vlan):
                self.assertIn(f"vlan {vlan}", self.sw1)

    def test_switch_management(self):
        self.assertIn(
            "ip address 172.16.7.4 255.255.255.192",
            self.sw1
        )
        self.assertIn(
            "ip default-gateway 172.16.7.2",
            self.sw1
        )

    def test_switch_trunk_lab1(self):
        self.assertIn(
            "interface GigabitEthernet1/0/24",
            self.sw1
        )
        self.assertIn(
            "switchport trunk native vlan 99",
            self.sw1
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
