def get_geolocation(ip_data):

    latitude = ip_data.get("latitude")
    longitude = ip_data.get("longitude")

    if latitude is None or longitude is None:
        return None

    return {
        "latitude": latitude,
        "longitude": longitude,
        "city": ip_data.get("city"),
        "region": ip_data.get("region"),
        "country": ip_data.get("country")
    }

