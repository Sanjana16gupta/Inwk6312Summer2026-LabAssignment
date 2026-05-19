from netmiko import Netmiko

# List of all routers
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

    # Connect to router
    net_connect = Netmiko(**device)

    # Run command
    output = net_connect.send_command("show version")

    # Disconnect
    net_connect.disconnect()

    # Find uptime text
    result = output.find("uptime is")

    # Extract uptime line
    begin = int(result)
    end = begin + 50

    # Print uptime
    print(device["ip"] + " => " + output[begin:end])
