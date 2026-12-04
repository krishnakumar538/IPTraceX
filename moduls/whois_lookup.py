import requests
import ipaddress


def rdap_lookup(ip):

    address = ipaddress.ip_address(ip)

    if not address.is_global:
        raise ValueError("Public IP required")

    url = f"https://rdap.org/ip/{address}"

    response = requests.get(
        url,
        timeout=15,
        headers={
            "Accept": "application/rdap+json"
        }
    )

    response.raise_for_status()

    data = response.json()

    return {
        "handle": data.get("handle"),
        "name": data.get("name"),
        "type": data.get("type"),
        "start_address": data.get("startAddress"),
        "end_address": data.get("endAddress"),
        "country": data.get("country"),
        "entities": [
            entity.get("handle")
            for entity in data.get("entities", [])
        ]
    }
