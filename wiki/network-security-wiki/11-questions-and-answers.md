# 11 — Question Bank: bao phủ toàn bộ câu hỏi Network Security trong chủ đề

> Câu hỏi ngắn bằng English; giải thích bằng tiếng Việt. Giữ từ khóa technical. Không coi câu trả lời trắc nghiệm là thay thế threat modeling.

## Layer / address / subnet
| # | Exam-style question / keyword | Correct answer | Vì sao |
|---|---|---|---|
| 01 | TCP segmentation and port-based delivery layer | Layer 4 Transport | TCP/UDP dùng port ở L4 |
| 02 | Ethernet and Wi-Fi framing in TCP/IP | Network Access | Link/framing |
| 03 | Device forwards packets between networks | Router | Layer 3 & IP routing |
| 04 | Frame forwarding using MAC table | Switch | Layer 2 |
| 05 | MAC address burned into NIC | MAC Address | BIA; software MAC có thể đổi |
| 06 | Broadcast frame to all local hosts | Broadcast Address | FF:FF:FF:FF:FF:FF |
| 07 | /24 dotted decimal mask | 255.255.255.0 | 24 network bits |
| 08 | 255.255.255.192 CIDR | /26 | 8+8+8+2=26 |
| 09 | /26 usable hosts | 62 | 2^6 − 2 |
| 10 | Not member of 192.168.10.0/24 | 192.168.11.5 | Wrong third octet |
| 11 | RFC 1918 private range | 10.0.0.0/8 | Also 172.16/12, 192.168/16 |
| 12 | IPv4 localhost | 127.0.0.1 | Loopback |
| 13 | Off-subnet packet first Ethernet next hop | Default Gateway | Destination MAC = gateway |
| 14 | 10.1.5.77 longest match | R4 10.1.5.0/24 | /24 beats /16,/8,/0 |
| 15 | IP-to-MAC mapping on local segment | ARP | IPv4 ARP; IPv6 NDP |
| 16 | Switch MAC bb:bb → port mapping | Port 2 | Known unicast |
| 17 | PC-A/PC-B both VLAN10, other PCs VLAN20 | PC-A and PC-B | Same VLAN L2 |
| 18 | Switch separates broadcast domains | VLAN | Network segmentation |
| 19 | VLAN primary benefit | Security & broadcast containment | With ACL for cross-VLAN access |

## Transport / protocols / services
| # | Question | Correct answer | Vì sao |
|---|---|---|---|
| 20 | Default unencrypted DNS port | 53 | UDP/TCP 53 |
| 21 | Reliable, ordered, connection-oriented transfer | TCP | Ordered byte stream |
| 22 | Connectionless streaming, DNS | UDP | Low overhead |
| 23 | Low-latency VoIP tolerates some loss | UDP | Real-time delivery |
| 24 | Secure encrypted remote shell default port | TCP 22 | SSH |
| 25 | HTTPS well-known TCP port | TCP 443 | HTTPS/TLS |
| 26 | Which port to allow encrypted web | 443 | TCP 443, UDP 443 for HTTP/3 |
| 27 | HTTP secured with TLS | HTTPS | TLS protects HTTP |
| 28 | Which protocol supplies encryption to HTTP | TLS | Handshake and records |
| 29 | TLS server proves identity with | Digital Certificate | X.509 / PKI |
| 30 | Automatic IP assignment | DHCP | DORA |
| 31 | DORA step 4 | ACK / Acknowledge | Lease confirmed |
| 32 | Ping by IP works, name fails | DNS | Check resolver |
| 33 | Domain to IP | DNS | Name resolution |
| 34 | Hostname to IPv4 DNS record | A record | AAAA is IPv6 |
| 35 | ICMP Echo Request utility | ping | Reachability |
| 36 | Hop-by-hop route utility | traceroute | Windows tracert |
| 37 | TCP three-way handshake packet #2 | SYN-ACK | SYN → SYN-ACK → ACK |
| 38 | Destination port identifying expected web service | Destination port 443 | Likely HTTPS, not proof |
| 39 | Network edge private to public IP | NAT | SNAT/PAT |
| 40 | Server sees source after NAT to 203.0.113.7 | 203.0.113.7 | Translated source |
| 41 | Website sees source behind forward proxy | Proxy server IP | Egress IP of proxy |

## Security architecture / attacks
| # | Question | Correct answer | Vì sao |
|---|---|---|---|
| 42 | Allow/block network boundary traffic | Firewall | Rules & state |
| 43 | Rule 1 HTTPS, 2 HTTP, 3 DNS, 4 deny any; inbound TCP22 | Rule 4 DENY ANY | First matching rule |
| 44 | Public-facing server in DMZ | Web Server | Keep internal DB private |
| 45 | Security zone public servers | DMZ | Trusted zone isolation |
| 46 | Between clients and 3 web servers | Load Balancer | Distributes requests |
| 47 | Inline sensor can actively block | IPS | IDS usually passive |
| 48 | Packet inspection tool | Wireshark | Capture and decode |
| 49 | Find open ports and running services | Nmap | Port/service scanning |
| 50 | Attacker forges gateway ARP replies | ARP Spoofing | Poison cache |
| 51 | On-path between victim and gateway | MITM | Traffic interception |
| 52 | DDoS many compromised hosts | DDoS | Distributed resource exhaustion |
| 53 | Flood renders server unreachable | Availability | CIA Triad A |
| 54 | Attack modifies data in transit | Integrity | CIA Triad I |
| 55 | DB encryption prevents unauthorized reading | Confidentiality | CIA Triad C |
| 56 | Name of C+I+A | CIA | Confidentiality Integrity Availability |
| 57 | Strongest modern Wi-Fi of WEP/WPA/WPA3/Open | WPA3 | Better protections |
| 58 | Broken wireless standard | WEP | Deprecated RC4-based security |
| 59 | Encrypted over-air Wi-Fi vs open | WPA3 network | Link encryption |
| 60 | Green encrypted tunnel across Internet | VPN secure/authenticated connectivity | Not bandwidth booster |
| 61 | TOTP authenticator factor | Something you have | Possession |
| 62 | MITM mitigation for Web Traffic | TLS with valid certificates | Server authentication |
| 63 | Least privilege access | Only required permissions | Minimum grants |

## Tự kiểm tra (không nhìn đáp án)
1. Tại sao `HTTPS = 443` là quy ước chứ không phải bằng chứng tuyệt đối rằng packet thực sự dùng TLS?
2. Tại sao VLAN alone không phải là boundary security hoàn chỉnh?
3. Tại sao sniffed packets từ HTTPS không có nghĩa là attacker xem được plaintext?
4. Phân biệt Default Gateway, NAT gateway, DNS Resolver và DHCP Server.
5. So sánh DoS với DDoS; IDS và IPS; Forward Proxy và Reverse Proxy.
6. Viết policy matrix chỉ cho Internet → Web Proxy TCP443, Web → API TCP8443, API → SQL TCP1433.

**Scoring gợi ý:** 0–40 ôn kiến thức nền, 41–55 thực hành lab, 56–63 + tự luận bắt đầu design/review. Quiz theo topics đã hỏi, không phải bộ đề chứng chỉ chuẩn hóa.
