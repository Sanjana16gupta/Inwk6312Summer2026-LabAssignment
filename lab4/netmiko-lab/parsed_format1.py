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

# Execute command with TextFSM parsing
output = net_connect.send_command(
    "show ip interface brief",
    use_textfsm=True
)

# Disconnect
net_connect.disconnect()

# Print data type
print(type(output))

# Print interfaces
for interface in output:
    print(interface["interface"])
