from netmiko import ConnectHandler

devices = [

    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.101",
        "username": "student",
        "password": "Meilab123",
        "port": 22,
    },

    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.102",
        "username": "student",
        "password": "Meilab123",
        "port": 22,
    },

    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.103",
        "username": "student",
        "password": "Meilab123",
        "port": 22,
    }
]

# Loop through devices
for device in devices:

    print("=" * 100)
    print(f"Connecting to {device['ip']}")

    # Connect
    net_connect = ConnectHandler(**device)

    # Execute command
    output = net_connect.send_command("show ip interface brief")

    # Print output
    print(output)

    # Disconnect
    net_connect.disconnect()

    print("=" * 100)
