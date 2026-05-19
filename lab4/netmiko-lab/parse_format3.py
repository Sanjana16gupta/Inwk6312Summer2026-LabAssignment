from netmiko import Netmiko

devices = [
    {"device_type": "cisco_ios", "ip": "192.168.1.101", "username": "student", "password": "Meilab123", "port": 22},
    {"device_type": "cisco_ios", "ip": "192.168.1.102", "username": "student", "password": "Meilab123", "port": 22},
    {"device_type": "cisco_ios", "ip": "192.168.1.103", "username": "student", "password": "Meilab123", "port": 22},
]

for device in devices:
    print("\n" + "=" * 60)
    print(f"Device: {device['ip']}")

    net_connect = Netmiko(**device)

    output = net_connect.send_command(
        "show ip route",
        use_textfsm=True
    )

    net_connect.disconnect()

    for route in output:
        print(
            "Protocol:", route.get("protocol"),
            "| Network:", route.get("network"),
            "| Distance:", route.get("distance"),
            "| Metric:", route.get("metric")
        )
