# 14 — Quick Reference, Port Map & Glossary

## Essential ports
| Protocol/Service | Transport & port | Remember |
|---|---|---|
| FTP control | TCP 21 | File transfer control |
| SSH/SFTP | TCP 22 | Encrypted shell |
| Telnet | TCP 23 | Plaintext, insecure |
| DNS | UDP/TCP 53 | Domain name resolution |
| DHCPv4 | UDP 67/68 | Server/client |
| HTTP | TCP 80 | Unencrypted web |
| POP3 | TCP 110 | Legacy plain port |
| IMAP | TCP 143 | Mail access |
| SNMP | UDP 161 | Monitoring queries |
| HTTPS | TCP 443 | HTTP over TLS |
| HTTP/3 (QUIC) | UDP 443 | Modern web transport |
| DNS-over-TLS | TCP 853 | Encrypted DNS |
| RDP | TCP/UDP 3389 | Windows remote desktop |

## Must-know mapping
| Keyword | Answer |
|---|---|
| Reliable ordered connection-oriented | TCP |
| Connectionless low overhead | UDP |
| ICMP echo | ping |
| Hop path | traceroute/tracert |
| Open ports/services | Nmap |
| Capture packets | Wireshark/tcpdump |
| IP→MAC (IPv4) | ARP |
| Hostname→IP | DNS |
| IPv4 hostname record | A |
| DHCP lease confirmation | ACK |
| TCP handshake second packet | SYN-ACK |
| NAT source translated | SNAT |
| Private IPs share public IP | PAT |
| Frame forwarding by MAC | Switch |
| Packet forwarding by IP | Router |
| Separate L2 broadcast domains | VLAN |
| Public-facing service zone | DMZ |
| Distribute requests to backend servers | Load Balancer |
| Inline malicious packet blocking | IPS |
| Detect with passive sensor | IDS |
| Authentication via authenticator app | Something you have |
| TLS server identity | X.509 Digital Certificate |
| Wi-Fi broken legacy | WEP |
| New Wi-Fi strongest (choices) | WPA3 |
| Network access least privilege | Minimum necessary access |
| CIA data modification | Integrity |
| CIA service outage | Availability |
| CIA unauthorized reading | Confidentiality |

## Network math
- IPv4 = 32 bits; CIDR /24 = mask 255.255.255.0, usable 254.
- /26 = 255.255.255.192, total 64, usable 62.
- Private = 10/8, 172.16/12, 192.168/16.
- Loopback = 127.0.0.1; IPv6 = ::1.
- Broadcast Ethernet = FF:FF:FF:FF:FF:FF.
- Longest Prefix Match: 10.1.5.77 chooses 10.1.5.0/24 over /16,/8,/0.

## Secure troubleshooting sequence
1. Link, IPv4/subnet, local VLAN.
2. Gateway, ARP/NDP, route and NAT.
3. DNS record/resolver.
4. TCP/UDP port + service listener.
5. TLS certificate & app HTTP response.
6. Firewall/IDS/IPS logs, LB health.
7. Root cause, remediation, test, documentation.

## Glossary
- **ACL:** Access Control List.
- **ARP:** Address Resolution Protocol.
- **BIA:** Burned-In Address.
- **CIA:** Confidentiality, Integrity, Availability.
- **CIDR:** Classless Inter-Domain Routing.
- **DAI:** Dynamic ARP Inspection.
- **DMZ:** Demilitarized Zone.
- **DDoS:** Distributed Denial-of-Service.
- **DORA:** Discover, Offer, Request, Acknowledge.
- **FCS:** Frame Check Sequence.
- **HMAC:** Hash-based Message Authentication Code.
- **IDS/IPS:** Intrusion Detection/Prevention System.
- **LPM:** Longest Prefix Match.
- **MFA:** Multi-Factor Authentication.
- **MITM:** Man-in-the-Middle.
- **NAT/PAT:** Network/Port Address Translation.
- **NDP:** Neighbor Discovery Protocol.
- **NDR:** Network Detection and Response.
- **PMF:** Protected Management Frames.
- **PoLP:** Principle of Least Privilege.
- **PKI:** Public Key Infrastructure.
- **RTP:** Real-time Transport Protocol.
- **RTT:** Round Trip Time.
- **SAE:** Simultaneous Authentication of Equals.
- **TLS:** Transport Layer Security.
- **TOTP:** Time-based One-Time Password.
- **VPN:** Virtual Private Network.
- **VLAN:** Virtual Local Area Network.
- **WAF:** Web Application Firewall.
- **ZTA/ZTNA:** Zero Trust Architecture/Network Access.
