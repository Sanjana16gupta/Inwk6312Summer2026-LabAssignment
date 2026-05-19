from netmiko import ConnectHandler

# Define routers
r1 = {
    "device_type": "cisco_ios",
    "ip": "192.168.1.101",
    "username": "student",
    "password": "Meilab123",
    "port": 22,
}

r2 = {
    "device_type": "cisco_ios",
    "ip": "192.168.1.102",
    "username": "student",
    "password": "Meilab123",
    "port": 22,
}

r3 = {
    "device_type": "cisco_ios",
    "ip": "192.168.1.103",
    "username": "student",
    "password": "Meilab123",
    "port": 22,
}

# Loop through routers
for device in (r1, r2, r3):

    # Connect to router
    net_connect = ConnectHandler(**device)

    # Run command
    output = net_connect.send_command("show interface description")

    # Print results
    print("=" * 100)
    print(f"Connected to: {device['ip']}")
    print(output)
    print("=" * 100)

    # Disconnect
    net_connect.disconnect()
