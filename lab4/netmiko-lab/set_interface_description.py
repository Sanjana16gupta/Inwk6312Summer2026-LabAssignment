from netmiko import Netmiko

# Device list (add more routers if needed)
devices = [
    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.101",
        "username": "student",
        "password": "Meilab123",
        "port": 22,
    }
]

# Description to apply
description = "Description set with Netmiko"

# Configuration commands
description_config = [
    "interface GigabitEthernet3",
    f"description {description}"
]

# Loop through devices
for device in devices:

    net_connect = Netmiko(**device)

    print("\nConfiguring device:", device["ip"])

    output = net_connect.send_config_set(description_config)

    print(output)

    net_connect.disconnect()
