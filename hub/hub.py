import http.server, json, os, secrets, socket, subprocess

HUB_TOKEN = secrets.token_hex(24)
HOME = os.path.expanduser("~")
HOST_OK = {"127.0.0.1:8080", "localhost:8080"}

APPS = [
    {"id": "netsniffer", "name": "NetSniffer", "port": 8000, "desc": "Real-time Scapy & Redis packet sniffer and protocol analyzer.", "cmd": f"{HOME}/.local/bin/launch-netsniffer"},
    {"id": "vaultgen",   "name": "VaultGen",   "port": 8001, "desc": "Master-password encrypted password & TOTP 2FA generator.", "cmd": f"{HOME}/.local/bin/launch-vaultgen"},
    {"id": "netlab",     "name": "NetLab",     "port": 8002, "desc": "Interactive DNS, TCP/UDP socket, TLS & router TTL hop lab.", "cmd": f"{HOME}/.local/bin/launch-netlab"},
    {"id": "decoynet",   "name": "DecoyNet",   "port": 8003, "desc": "Multi-port TCP honeypot trapping SSH (:2222), Telnet (:2323) & HTTP (:8088).", "cmd": f"{HOME}/.local/bin/launch-decoynet"},
    {"id": "portrecon",  "name": "PortRecon",  "port": 8004, "desc": "Local LAN & IoT device auditor with ARP mapping and port checks.", "cmd": f"{HOME}/.local/bin/launch-portrecon"},
    {"id": "logpulse",   "name": "LogPulse",   "port": 8005, "desc": "Real-time Linux journalctl, sudo & authentication security sentinel.", "cmd": f"{HOME}/.local/bin/launch-logpulse"},
]

def port_open(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.25)
        return s.connect_ex(("127.0.0.1", port)) == 0

class HubHandler(http.server.BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        if self.path == "/api/status":
            status = [{**a, "online": port_open(a["port"])} for a in APPS]
            traps = {p: port_open(p) for p in (2222, 2323, 8088)}
            body = json.dumps({"apps": status, "traps": traps}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(body)
        else:
            with open("index.html", "r", encoding="utf-8") as f:
                html = f.read().replace("__HUB_TOKEN__", HUB_TOKEN).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("X-Frame-Options", "DENY")
            self.end_headers()
            self.wfile.write(html)

    def do_POST(self):
        origin = self.headers.get("Origin", "")
        token = self.headers.get("X-Hub-Token", "")
        if not any(origin.endswith(h) for h in HOST_OK) or not secrets.compare_digest(token, HUB_TOKEN):
            self.send_response(403)
            self.end_headers()
            self.wfile.write(b'{"error":"Forbidden"}')
            return

        length = int(self.headers.get("Content-Length", 0))
        data = json.loads(self.rfile.read(length) or b"{}")
        action = data.get("action")
        app_id = data.get("id")

        if action == "start":
            for a in APPS:
                if a["id"] == app_id:
                    subprocess.Popen([a["cmd"]], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
        elif action == "open_win":
            for a in APPS:
                if a["id"] == app_id:
                    url = f"http://127.0.0.1:{a['port']}"
                    subprocess.Popen([f"{HOME}/.local/bin/suite-window", url, a["name"]], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
        elif action == "stop":
            for a in APPS:
                if a["id"] == app_id:
                    subprocess.run(["pkill", "-9", "-f", f"127.0.0.1:{a['port']}"], stderr=subprocess.DEVNULL)
        elif action == "stop_all":
            for p in (8000, 8001, 8002, 8003, 8004, 8005):
                subprocess.run(["pkill", "-9", "-f", f"127.0.0.1:{p}"], stderr=subprocess.DEVNULL)

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(b'{"ok":true}')

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8080), HubHandler)
    srv.serve_forever()
