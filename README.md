# IPTraceX

IPTraceX is a Python-based IP Intelligence
and Network Security Dashboard.

## Features

- Public IP Intelligence
- ISP and ASN Information
- Approximate IP Geolocation
- Leaflet Interactive Map
- Authorized LAN Discovery
- Nmap Integration
- DNS Lookup
- RDAP Lookup
- IP Threat Intelligence
- AbuseIPDB Integration
- SQLite History
- User Authentication
- Flask Dashboard

## Technologies

- Python
- Flask
- SQLite
- Nmap
- Leaflet
- OpenStreetMap
- AbuseIPDB
- DNS
- RDAP

## Installation

Clone your repository:

    git clone YOUR_REPOSITORY_URL

Enter project:

    cd IPTraceX

Create virtual environment:

    python3 -m venv venv

Activate:

    source venv/bin/activate

Install requirements:

    pip install -r requirements.txt

Install Nmap:

    sudo apt install nmap

Run:

    python app.py

Open:

    http://127.0.0.1:5000

## Security

Only scan networks you own or have
explicit authorization to test.

IP geolocation is approximate.

Never publish API keys or passwords.

