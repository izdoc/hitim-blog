# Network Security Wiki — From Zero to Advanced

> Giáo trình tiếng Việt có giữ thuật ngữ English; trọng tâm Network Security Foundations → Defensive Engineering → Operations. Mốc biên soạn 21/11/2026.

## Học thế nào?
1. Đọc lần lượt 01–04 để hiểu packet, địa chỉ, routing, DNS/DHCP.
2. Đọc 05–09 để thiết kế mạng bảo mật, quản lý truy cập, mã hóa và phòng vệ.
3. Thực hành 10 trên lab do bạn sở hữu hoặc được cấp phép; đối chiếu câu hỏi tại 11.
4. Nâng lên cấp thiết kế kiến trúc bằng 12 và kiểm soát rủi ro bằng 13.

**Phân biệt:** tài liệu đào tạo, sơ đồ và output ví dụ không đồng nghĩa đã được triển khai/test trên môi trường thực.

## Mục lục
| Cấp | Bài | Nội dung |
|---|---|---|
| Foundation | [01](01-models-and-packets.md) | OSI/TCP-IP, frame, packet, segment, headers |
| Foundation | [02](02-addressing-subnetting.md) | MAC, IPv4, subnet, CIDR, private IP, loopback, broadcast |
| Foundation | [03](03-switching-routing.md) | Hub, Switch, VLAN, Router, LPM, Gateway, ARP, NAT |
| Foundation | [04](04-core-services.md) | DNS, DHCP/DORA, HTTP(S), SSH, TCP/UDP, ports, ICMP |
| Intermediate | [05](05-perimeter-architecture.md) | Firewall, ACL, DMZ, proxy, load balancer, segmentation |
| Intermediate | [06](06-wireless-and-vpn.md) | WEP/WPA2/WPA3, 802.1X, VPN |
| Intermediate | [07](07-cryptography-identity.md) | CIA, TLS, PKI, Digital Certificates, MFA, least privilege |
| Intermediate | [08](08-threats-and-detection.md) | ARP spoofing/MITM, DDoS, IDS/IPS, threat model |
| Practitioner | [09](09-visibility-troubleshooting.md) | ping, traceroute, Nmap, Wireshark, tcpdump, triage |
| Hands-on | [10](10-defensive-labs.md) | 8 labs an toàn Windows/Linux |
| Review | [11](11-questions-and-answers.md) | Câu hỏi chủ đề đã hỏi, đáp án/giải thích |
| Advanced | [12](12-enterprise-design.md) | Zero Trust, microsegmentation, remote access, HA, monitoring |
| Advanced | [13](13-operations-and-hardening.md) | Baseline, rule review, incident response, KPI |
| Tra cứu | [14](14-cheatsheet-and-glossary.md) | Port list, CLI, kiến thức dễ nhầm |
| Nguồn | [REFERENCES](REFERENCES.md) | IETF RFC, NIST, CISA, OWASP, Wi-Fi Alliance |

## Mục tiêu đầu ra
- **Junior:** giải thích OSI/TCP-IP, port, TCP handshake, DNS/DHCP, subnet, basic triage.
- **Engineer:** thiết kế VLAN/ACL/DMZ, quản lý firewall rules, kiểm tra TLS, phân tích packet và alerts.
- **Architect/Lead:** xây security zones, Zero Trust access, đo hiệu quả segmentation, threat model và vận hành có audit.

## Cross-reference
Kiến thức nền rộng hơn: [Network Fundamentals Wiki](../network-fundamentals-wiki/README.md).

**Nguyên tắc lab:** chỉ thực thi scan/sniff trên hệ thống, VM và segment được phép; tránh thu thập credential hoặc dữ liệu cá nhân của người khác.
