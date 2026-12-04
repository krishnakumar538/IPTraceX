def analyze_ip(ip):
    return {
        "ip": ip,
        "country": None,
        "city": None,
        "isp": None,
        "asn": None,
        "latitude": None,
        "longitude": None
    }

import ipaddress
import requests


def validate_ip(ip):
    try:
        return ipaddress.ip_address(ip)
    except ValueError:
        raise ValueError("Invalid IP address")


def get_ip_intelligence(ip):

    address = validate_ip(ip)

    if not address.is_global:
        raise ValueError("Enter a public IP address")

    url = f"https://ipapi.co/{address}/json/"

    try:
        response = requests.get(
            url,
            timeout=10
        )

        response.raise_for_status()
        data = response.json()

        if data.get("error"):
            raise ValueError("IP intelligence lookup failed")

        return {
            "ip": str(address),
            "version": address.version,
            "country": data.get("country_name"),
            "country_code": data.get("country_code"),
            "city": data.get("city"),
            "region": data.get("region"),
            "postal": data.get("postal"),
            "isp": data.get("org"),
            "asn": data.get("asn"),
            "timezone": data.get("timezone"),
        }

    except requests.RequestException as error:
        raise RuntimeError(
            f"IP intelligence service unavailable: {error}"
        )

import ipaddress
import requests


def validate_ip(ip):
    try:
        return ipaddress.ip_address(ip.strip())
    except (ValueError, AttributeError):
        raise ValueError("Invalid IP address")


def get_my_public_ip():
    providers = [
        "https://api.ipify.org",
        "https://checkip.amazonaws.com"
    ]

    for url in providers:
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()

            public_ip = response.text.strip()
            address = validate_ip(public_ip)

            if address.is_global:
                return str(address)

        except requests.RequestException:
            continue

    raise RuntimeError("Unable to retrieve your public IP")


def get_ip_intelligence(ip):

    address = validate_ip(ip)

    if not address.is_global:
        raise ValueError("Only public IP addresses are supported")

    # Provider 1: ipwho.is
    try:
        response = requests.get(
            f"https://ipwho.is/{address}",
            timeout=10
        )

        response.raise_for_status()
        data = response.json()

        if data.get("success"):

            connection = data.get("connection") or {}

            return {
                "ip": str(address),
                "country": data.get("country"),
                "country_code": data.get("country_code"),
                "region": data.get("region"),
                "city": data.get("city"),
                "latitude": data.get("latitude"),
                "longitude": data.get("longitude"),
                "isp": connection.get("isp"),
                "asn": connection.get("asn"),
                "org": connection.get("org"),
                "provider": "ipwho.is"
            }

    except requests.RequestException:
        pass

    # Provider 2: ipapi.co fallback
    try:
        response = requests.get(
            f"https://ipapi.co/{address}/json/",
            timeout=10
        )

        response.raise_for_status()
        data = response.json()

        if not data.get("error"):

            return {
                "ip": str(address),
                "country": data.get("country_name"),
                "country_code": data.get("country_code"),
                "region": data.get("region"),
                "city": data.get("city"),
                "latitude": data.get("latitude"),
                "longitude": data.get("longitude"),
                "isp": data.get("org"),
                "asn": data.get("asn"),
                "org": data.get("org"),
                "provider": "ipapi.co"
            }

    except requests.RequestException:
        pass

    raise RuntimeError(
        "All IP intelligence providers failed. "
        "Check your internet connection or API rate limits."
    )

def get_ip_sb_intelligence(ip):

    address = validate_ip(ip)

    if not address.is_global:
        raise ValueError("Public IP required")

    response = requests.get(
        f"https://api.ip.sb/geoip/{address}",
        headers={
            "User-Agent": "IPTraceX/1.0"
        },
        timeout=15
    )

    response.raise_for_status()

    data = response.json()

    return {
        "ip": data.get("ip"),
        "country": data.get("country"),
        "country_code": data.get("country_code"),
        "region": data.get("region"),
        "city": data.get("city"),
        "latitude": data.get("latitude"),
        "longitude": data.get("longitude"),
        "isp": data.get("isp"),
        "asn": data.get("asn"),
        "org": data.get("asn_organization"),
        "provider": "IP.SB"
    }

import requests
import ipaddress

def get_my_public_ip():
    providers = [
        "https://api.ipify.org",
        "https://checkip.amazonaws.com"
    ]

    for url in providers:
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()

            ip = response.text.strip()
            address = ipaddress.ip_address(ip)

            if address.is_global:
                return ip

        except requests.RequestException:
            continue
        except ValueError:
            continue

    raise RuntimeError("Unable to detect public IP")

