# Hi, I'm MrParticle02 — Nobara Security Suite

Builder of local-first cybersecurity utilities, network telemetry dashboards, and Linux automation tools. This repository houses the **Nobara Security Suite**, a modular 6-tool cybersecurity and network telemetry workbench for Nobara Linux.

## Core Architecture
- **Master Hub (`:8080`)**: Multi-threaded Python control plane with `X-Hub-Token` CSRF protection and frameless desktop window launching.
- **Loopback Isolation**: Dashboards bind strictly to `127.0.0.1` to keep local management tools private.

## Included Modules
- **NetSniffer** (`:8000`): Live Scapy packet capture and protocol breakdown.
- **VaultGen** (`:8001`): Encrypted credential vault and RFC 6238 TOTP 2FA generator.
- **NetLab** (`:8002`): Interactive DNS resolver, socket tester, and TLS inspector.
- **DecoyNet** (`:8003`): Multi-port deception honeypot (SSH, Telnet, HTTP).
- **PortRecon** (`:8004`): Local subnet and IoT device auditor.
- **LogPulse** (`:8005`): Real-time Linux security log sentinel.

## Quick Start
```bash
pip install -r requirements.txt
./start-suite.sh
python3 hub/hub.py
```

## 🛡️ Featured Project: [Nobara Security Suite](https://github.com/MrParticle02/nobara-security-suite)
A unified, local-first Linux security command center combining real-time Scapy packet inspection & local Ollama AI triage, an encrypted PBKDF2/Fernet credential vault, interactive protocol labs, multi-port honeypots, a LAN/IoT device auditor, and an active `journalctl` log sentinel.

[![Nobara Security Suite Master Hub](https://raw.githubusercontent.com/MrParticle02/nobara-security-suite/main/assets/master-hub.png)](https://github.com/MrParticle02/nobara-security-suite)
