import os
import ipaddress
import requests


def check_ip_reputation(ip):

    address = ipaddress.ip_address(ip)

    if not address.is_global:
        raise ValueError("Public IP required")

    api_key = os.getenv("ABUSEIPDB_API_KEY")

    if not api_key:
        return {
            "status": "not_configured",
            "message": "AbuseIPDB API key not configured"
        }

    response = requests.get(
        "https://api.abuseipdb.com/api/v2/check",

        headers={
            "Key": api_key,
            "Accept": "application/json"
        },

        params={
            "ipAddress": str(address),
            "maxAgeInDays": 90
        },

        timeout=15
    )

    response.raise_for_status()

    data = response.json()["data"]

    score = data.get("abuseConfidenceScore", 0)

    if score >= 75:
        status = "high_risk"
    elif score >= 25:
        status = "suspicious"
    else:
        status = "low_risk"

    return {
        "status": status,
        "score": score,
        "reports": data.get("totalReports"),
        "last_reported": data.get("lastReportedAt")
    }
