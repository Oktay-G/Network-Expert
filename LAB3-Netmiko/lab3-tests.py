
import unittest
from getpass import getpass
from netmiko import ConnectHandler

device = {
    "device_type": "cisco_ios",
    "host": "192.168.56.101",
    "username": "cisco",
    "password": getpass("Wachtwoord: ")
}


class RouterTests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.connection = ConnectHandler(**device)

        cls.config = cls.connection.send_command(
            "show running-config"
        )

        cls.interfaces = cls.connection.send_command(
            "show ip interface brief"
        )

        cls.routes = cls.connection.send_command(
            "show ip route"
        )

    @classmethod
    def tearDownClass(cls):
        cls.connection.disconnect()

    def test_hostname(self):
        self.assertIn("hostname CSR1kv", self.config)

    def test_interface_ip(self):
        self.assertIn("192.168.56.101", self.interfaces)

    def test_interface_status(self):
        self.assertIn(
            "up                    up",
            self.interfaces
        )

    def test_connected_route(self):
        self.assertIn(
            "192.168.56.0/24",
            self.routes
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
