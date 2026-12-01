# 08 — Network Threats: ARP Spoofing, MITM, DoS/DDoS, IDS & IPS

## Attack surface và kill chain
Asset → Exposure → Vulnerability/Misconfiguration → Initial Access → Lateral Movement → Impact. Tách **threat** (mối đe dọa), **vulnerability** (lỗ hổng), **risk** (khả năng × tác động).

## ARP Spoofing / Poisoning → MITM
Attacker trong cùng local broadcast domain có thể gửi forged ARP replies để ánh xạ Gateway IP → Attacker MAC trong ARP cache victim. Nếu traffic sau đó được redirect/forward, attacker đứng **Man-in-the-Middle** (On-path).
- **Confidentiality:** đọc metadata/unprotected traffic.
- **Integrity:** sửa traffic không được bảo vệ.
- **Availability:** có thể drop traffic.
- **Giảm thiểu:** DHCP Snooping + Dynamic ARP Inspection (DAI) khi thiết bị hỗ trợ, port security, segmentation, HTTPS/TLS certificate validation, endpoint hygiene, monitoring ARP anomalies.
- HTTPS/TLS hợp lệ ngăn attacker đọc/chỉnh sửa application plaintext thông thường dù thấy packets.

## DoS vs DDoS
- **DoS:** Availability attack gây gián đoạn dịch vụ.
- **DDoS:** Distributed nguồn lưu lượng/tải, thường nhiều compromised hosts/botnet.
- **Volumetric:** saturate links, ví dụ UDP floods/amplification.
- **Protocol/State exhaustion:** saturate session/state tables.
- **Application-layer:** HTTP request floods, resource-heavy endpoints.
- **Mitigations:** ISP/cloud scrubbing, CDN/Anycast, WAF/L7 rate limiting, autoscaling khi phù hợp, caching, SYN protections, ACLs, baseline traffic metrics, runbook. Rate limiting đơn độc không giải quyết upstream link saturation.

## IDS vs IPS
| | IDS | IPS |
|---|---|---|
| Deployment | Thường passive, SPAN/TAP | Thường inline |
| Detection | Có | Có |
| Action | Alert/log | Alert + actively drop/block |
| Risk | Missed visibility | False positive có thể gây outages |

**Sensor inline có thể block malicious packet trước LAN** → **IPS**. **Mirror port** chỉ sao chép traffic, không phải inline prevention.

## Detection engineering
- Collect: NetFlow/IPFIX, DNS logs, firewall decisions, VPN auth, NDR/IDS alert, proxy/HTTP/TLS metadata, server logs.
- Normalize timestamps, host/interface identity; correlate IP + NAT mapping + user/session.
- Baseline: typical traffic rates, source geographies, protocols, port scan patterns.
- Alert tuning: false positives, severity, owner, suppression expiry, evidence.

## Phân biệt các lựa chọn thường gặp
- **Phishing:** social engineering.
- **SQL Injection:** data/query injection.
- **Privilege Escalation:** chiếm quyền cao hơn.
- **DNS Tunneling:** dùng DNS để truyền dữ liệu khác.
- **Port Knocking:** kích hoạt rule bằng chuỗi truy cập port.
- **Buffer Overflow:** lỗi xử lý bộ nhớ.
- **MITM:** vị trí chen giữa communication; ARP spoofing là một cách thiết lập vị trí đó.

## Threat modeling minh họa
E-commerce: Internet → LB/Reverse Proxy → API → Database. Questions: Ai được gọi API? Có chặn DMZ→DB trực tiếp? Giữ TLS end-to-end? Rate limits cho login? Ai review firewall exceptions? Dữ liệu audit có đủ nối user và request ID? Thiết kế layered defense, không tin một control duy nhất.
