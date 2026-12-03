# Nobara Security Suite

A modular, locally hosted cybersecurity & network telemetry workbench built for **Nobara Linux**, unified under a token-authenticated **Master Hub** with a custom **Black & Royal Purple** desktop UI.

## Architecture & Security Design
- **Central Master Hub (`:8080`)**: Multi-threaded Python control plane featuring `X-Hub-Token` CSRF protection, strict `Origin` validation, live TCP port telemetry, and frameless desktop window launching (`suite-window`).
- **Loopback Isolation**: All web dashboards bind strictly to `127.0.0.1` (`localhost`) so local management interfaces are never exposed to external networks.
- **Zero-Bloat Modularity**: Each service runs independently on its own local port (`8000–8005`) and can be started, opened, or terminated individually or globally from the Hub.

---

## Included Tools

| Tool | Port | Stack | Purpose |
| :--- | :---: | :--- | :--- |
| **NetSniffer** | `:8000` | Python, Scapy, Redis, Django | Real-time packet sniffer, protocol analyzer, and live traffic telemetry dashboard. |
| **VaultGen** | `:8001` | Python, Django, Web Crypto | Master-password encrypted credential vault & RFC 6238 TOTP 2FA generator. |
| **NetLab** | `:8002` | Python, Django, Sockets/TLS | Interactive DNS resolver, TCP/UDP socket tester, TLS cert inspector & TTL hop tracer. |
| **DecoyNet** | `:8003` | Python, Django, Raw Sockets | Multi-port deception honeypot trapping SSH (`:2222`), Telnet (`:2323`) & HTTP (`:8088`). |
| **PortRecon** | `:8004` | Python, Concurrent Futures | Fast local subnet & IoT device auditor with ARP MAC mapping and open service port scanning. |
| **LogPulse** | `:8005` | Python, `journalctl` | Real-time Linux host, `sudo`, and authentication log sentinel with severity classification. |

---

## Quick Start (Nobara / Fedora Linux)

```bash
# 1. Start background services (Redis/Valkey, NetSniffer, VaultGen)
./start-suite.sh

# 2. Launch the Master Hub (:8080)
python3 hub/hub.py
```

Open `http://127.0.0.1:8080` (or launch via your desktop app shortcut) to control all six tools from one unified interface.
