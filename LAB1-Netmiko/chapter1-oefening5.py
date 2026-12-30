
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

    @classmethod
    def tearDownClass(cls):
        cls.connection.disconnect()

    def test_correcte_hostname(self):
        self.assertIn("hostname CSR1kv", self.config)

    def test_verkeerde_hostname(self):
        self.assertIn("hostname Router-PXL", self.config)


if __name__ == "__main__":
    unittest.main(verbosity=2)
