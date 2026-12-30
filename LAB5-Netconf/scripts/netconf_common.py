from ncclient import manager
from getpass import getpass
from ncclient.operations import RPCError
from xml.dom import minidom

HOST = "192.168.56.101"
PORT = 830
USER = "cisco"


def connect(password):
    return manager.connect(
        host=HOST, port=PORT, username=USER, password=password,
        hostkey_verify=False, allow_agent=False, look_for_keys=False,
        device_params={"name": "iosxe"}, timeout=30,
    )


def pretty(reply):
    print(minidom.parseString(reply.xml).toprettyxml(indent="  "))

