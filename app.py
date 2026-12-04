from flask import Flask, render_template, request, jsonify
import requests
import ipaddress

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/lookup", methods=["POST"])
def lookup():

    data = request.get_json(silent=True) or {}
    ip = data.get("ip", "").strip()

    try:
        address = ipaddress.ip_address(ip)

        if not address.is_global:                                                                                                                                                                                                          
            return jsonify({                                                                                                                                                                                                               
                "success": False,                                                                                                                                                                                                          
                "error": "Enter a public IP address."                                                                                                                                                                                      
            }), 400                                                                                                                                                                                                                        
                                                                                                                                                                                                                                           
        response = requests.get(                                                                                                                                                                                                           
            f"https://ipwho.is/{ip}",                                                                                                                                                                                                      
            timeout=10                                                                                                                                                                                                                     
        )                                                                                                                                                                                                                                  
                                                                                                                                                                                                                                           
        result = response.json()                                                                                                                                                                                                           
                                                                                                                                                                                                                                           
        if not result.get("success"):                                                                                                                                                                                                      
            return jsonify({                                                                                                                                                                                                               
                "success": False,                                                                                                                                                                                                          
                "error": "IP lookup failed."                                                                                                                                                                                               
            }), 400                                                                                                                                                                                                                        
                                                                                                                                                                                                                                           
        connection = result.get("connection") or {}                                                                                                                                                                                        
        timezone = result.get("timezone") or {}                                                                                                                                                                                            

        return jsonify({
            "success": True,
            "ip": result.get("ip"),
            "country": result.get("country"),
            "region": result.get("region"),
            "city": result.get("city"),
            "isp": connection.get("isp"),
            "asn": connection.get("asn"),
            "latitude": result.get("latitude"),
            "longitude": result.get("longitude"),
            "timezone": timezone.get("id")
        })

    except ValueError:
        return jsonify({
            "success": False,
            "error": "Invalid IP address."
        }), 400

    except requests.RequestException:
        return jsonify({
            "success": False,
            "error": "IP intelligence service unavailable."
        }), 502


if __name__ == "__main__":
    app.run(debug=True)

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash
)

from config import Config

from modules.database import (
    initialize_database,
    save_history,
    get_history
)

from modules.auth import (
    register_user,
    authenticate_user,
    login_required
)

from modules.ip_intelligence import (
    get_ip_intelligence,
    get_my_public_ip
)


from modules.geolocation import (
    get_geolocation
)

from modules.network_scanner import (
    scan_network
)

from modules.dns_lookup import dns_lookup

from modules.whois_lookup import rdap_lookup

from modules.threat_intelligence import (
    check_ip_reputation
)


app = Flask(__name__)
app.config.from_object(Config)

initialize_database()


@app.after_request
def security_headers(response):

    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"

    return response


@app.route("/")
def home():

    if "user_id" in session:
        return redirect(url_for("dashboard"))

    return redirect(url_for("login"))


@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        try:

            register_user(
                request.form.get("username", "").strip(),
                request.form.get("password", "")
            )

            flash("Account created. Please log in.")
            return redirect(url_for("login"))

        except ValueError as error:
            flash(str(error))

    return render_template("login.html", register=True)


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        user_id = authenticate_user(
            request.form.get("username", "").strip(),
            request.form.get("password", "")
        )

        if user_id:

            session.clear()
            session["user_id"] = user_id

            return redirect(url_for("dashboard"))

        flash("Invalid username or password")

    return render_template("login.html", register=False)


@app.route("/logout", methods=["POST"])
@login_required
def logout():

    session.clear()

    return redirect(url_for("login"))


@app.route("/dashboard")
@login_required
def dashboard():

    history = get_history()

    try:
        public_ip = get_my_public_ip()
        public_ip_status = "Connected"
    except Exception:
        public_ip = "Unavailable"
        public_ip_status = "Could not detect public IP"

    return render_template(
        "dashboard.html",
        history=history,
        public_ip=public_ip,
        public_ip_status=public_ip_status
    )


@app.route("/lookup", methods=["POST"])
@login_required
def lookup():

    ip = request.form.get("ip", "").strip()

    try:

        intelligence = get_ip_intelligence(ip)

        geo = get_geolocation(intelligence)

        rdap = rdap_lookup(ip)

        threat = check_ip_reputation(ip)

        intelligence["rdap"] = rdap
        intelligence["threat"] = threat
        intelligence["geo"] = geo

        save_history({
            "ip": ip,
            "country": intelligence.get("country"),
            "isp": intelligence.get("isp"),
            "threat_status": threat.get("status")
        })

        return render_template(
            "dashboard.html",
            result=intelligence,
            history=get_history()
        )

    except Exception as error:

        flash(str(error))

        return redirect(url_for("dashboard"))


@app.route("/dns", methods=["POST"])
@login_required
def dns():

    domain = request.form.get("domain", "").strip()

    try:

        records = dns_lookup(domain)

        return render_template(
            "dashboard.html",
            dns_result=records,
            history=get_history()
        )

    except Exception as error:

        flash(str(error))

        return redirect(url_for("dashboard"))


@app.route("/scan", methods=["POST"])
@login_required
def scan():

    network = request.form.get("network", "").strip()

    try:

        devices = scan_network(network)

        return render_template(
            "dashboard.html",
            devices=devices,
            history=get_history()
        )

    except Exception as error:

        flash(str(error))

        return redirect(url_for("dashboard"))


if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
