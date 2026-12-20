"""Send individual 0/1 commands to an ESP32 on your network."""
import argparse
from ipaddress import IPv4Address
from threading import Lock

import requests
from flask import Flask, request, send_from_directory

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 128
sending = Lock()


@app.get("/")
def index():
    return send_from_directory(app.root_path, "index.html")


@app.post("/signal")
def signal():
    if request.headers.get("X-Signal") != "1":
        return "Missing signal header.", 403
    body = request.get_json(silent=True)
    value = body.get("value") if isinstance(body, dict) else None
    if type(value) is not int or value not in (0, 1):
        return "Choose 0 or 1.", 400
    if not sending.acquire(blocking=False):
        return "Another signal is pending.", 409
    try:
        with requests.Session() as client:
            client.trust_env = False
            with client.post(app.config["TARGET"], data=str(value),
                             headers={"Content-Type": "text/plain", "X-Signal": "1"},
                             timeout=(2, 3), allow_redirects=False, stream=True) as reply:
                if reply.status_code != 200:
                    return f"ESP32 returned HTTP {reply.status_code}. Check with your friend before retrying.", 502
                return f"ESP32 acknowledged {value}."
    except requests.RequestException:
        return "No confirmation. Check Wi-Fi, the IP and the board before retrying.", 502
    finally:
        sending.release()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--board", help="ESP32 IPv4 address")
    args = parser.parse_args()
    address = args.board or input("Enter your friend's ESP32 IP address: ").strip()
    try:
        board = IPv4Address(address)
    except ValueError:
        parser.error("Enter only the IP address, for example 192.168.1.42")
    app.config["TARGET"] = f"http://{board}/signal"
    print(f"Sending to {board}. Open http://127.0.0.1:8080 on this computer.")
    app.run(host="127.0.0.1", port=8080, debug=False)
