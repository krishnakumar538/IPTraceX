import ipaddress
import subprocess
import shutil


def scan_network(network):

    try:
        subnet = ipaddress.ip_network(
            network,
            strict=False
        )
    except ValueError:
        raise ValueError("Invalid network range")

    if not subnet.is_private:
        raise ValueError(
            "Only private LAN networks are allowed"
        )

    if subnet.num_addresses > 256:
        raise ValueError(
            "Network range too large. Use /24 or smaller."
        )

    if not shutil.which("nmap"):
        raise RuntimeError("Nmap is not installed")

    command = [
        "nmap",
        "-sn",
        "-oX",
        "-",
        str(subnet)
    ]

    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        timeout=60,
        check=True
    )

    import xml.etree.ElementTree as ET

    root = ET.fromstring(result.stdout)

    devices = []

    for host in root.findall("host"):

        status = host.find("status")

        if status is None or status.get("state") != "up":
            continue

        address = host.find("address")

        if address is None:
            continue

        devices.append({
            "ip": address.get("addr"),
            "type": address.get("addrtype")
        })

    return devices
