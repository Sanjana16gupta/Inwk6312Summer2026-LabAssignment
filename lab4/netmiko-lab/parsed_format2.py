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
        "show ip interface brief",
        use_textfsm=True
    )

    net_connect.disconnect()

    for intf in output:
        print(
            intf.get("interface") or intf.get("intf") or intf.get("Interface"),
            intf.get("ip_address") or intf.get("ipaddr") or intf.get("IP-Address"),
            intf.get("status") or intf.get("Status"),
            intf.get("protocol") or intf.get("proto") or intf.get("Protocol"),
        )
