from netmiko import Netmiko

# List of devices
devices = [
    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.101",
        "username": "student",
        "password": "Meilab123",
        "secret": "cisco",
        "port": 22,
    },

    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.102",
        "username": "student",
        "password": "Meilab123",
        "secret": "cisco",
        "port": 22,
    },

    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.103",
        "username": "student",
        "password": "Meilab123",
        "secret": "cisco",
        "port": 22,
    }
]

# Loop through each device
for device in devices:

    print("\nConnecting to:", device["ip"])

    # Connect to router
    net_connect = Netmiko(**device)

    # Display current prompt
    print(f"Default prompt: {net_connect.find_prompt()}")

    # Enter user EXEC mode
    net_connect.send_command_timing("disable")
    print(f"Disable command: {net_connect.find_prompt()}")

    # Return to privileged EXEC mode
    net_connect.enable()
    print(f"Enable command: {net_connect.find_prompt()}")

    # Disconnect
    net_connect.disconnect()
