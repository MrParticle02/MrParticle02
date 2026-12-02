# MrParticle02 — Security & Networking Suite

A collection of four local Python, Django, and Scapy applications built for network telemetry, applied cryptography, protocol education, and active defense on Linux.

## Applications

1. **[NetSniffer](./netsniffer)** — Real-time local network packet sniffer and traffic analyzer powered by Scapy, Redis, and Django.
2. **[VaultGen](./vaultgen)** — Master-password encrypted password and TOTP 2FA vault using PBKDF2 key derivation and `cryptography.fernet`.
3. **[NetLab](./netlab)** — Interactive networking workbench featuring live DNS/TCP/TLS handshakes, TTL router hop tracing, a TCP vs. UDP raw socket sandbox, and an IPv4 CIDR/LAN mapper.
4. **[DecoyNet](./decoynet)** — Multi-port low-interaction TCP honeypot (emulating SSH, Telnet, and HTTP Admin services) with automated threat fingerprinting, hex/ASCII forensics, and `firewalld` block rule generation.
