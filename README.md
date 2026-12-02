# MrParticle02 — Nobara Security & Networking Suite

A modular suite of five local Python, Django, and Scapy applications built for network telemetry, applied cryptography, protocol education, and active defense on Linux.

## Applications

- **[Suite Hub](./hub)** (`:8080`) — Zero-dependency master control dashboard with live TCP port health checks, native desktop window launching, and per-session CSRF/Origin token protection.
- **[NetSniffer](./netsniffer)** (`:8000`) — Real-time local network packet sniffer and traffic analyzer powered by Scapy, Redis, and Django.
- **[VaultGen](./vaultgen)** (`:8001`) — Master-password encrypted password and TOTP 2FA vault using PBKDF2 key derivation and `cryptography.fernet`.
- **[NetLab](./netlab)** (`:8002`) — Interactive networking workbench featuring live DNS/TCP/TLS handshakes, TTL router hop tracing, a TCP vs. UDP raw socket sandbox, and an IPv4 CIDR/LAN mapper.
- **[DecoyNet](./decoynet)** (`:8003`) — Multi-port low-interaction TCP honeypot (emulating SSH `:2222`, Telnet `:2323`, and HTTP Admin `:8088`) with automated threat fingerprinting, hex/ASCII forensics, and `firewalld` block rule generation.
