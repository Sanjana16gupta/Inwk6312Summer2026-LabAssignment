from netmiko import Netmiko

devices = [
    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.101",
        "username": "student",
        "password": "Meilab123",
        "port": 22,
    }
]

# Loopback configuration
loopback_config = [
    "interface Loopback0",
    "ip address 10.10.10.1 255.255.255.0",
    "description Loopback created with Netmiko"
]

for device in devices:

    net_connect = Netmiko(**device)

    print("\nConfiguring device:", device["ip"])

    output = net_connect.send_config_set(loopback_config)

    print(output)

    net_connect.disconnect()
