from netmiko import Netmiko

device = {
    "device_type": "cisco_ios",
    "ip": "192.168.1.101",
    "username": "student",
    "password": "Meilab123",
    "port": 22,
}

# Connect to router
net_connect = Netmiko(**device)

# Execute command
output = net_connect.send_command("show ip interface brief")

# Disconnect
net_connect.disconnect()

# Print output type
print(type(output))
