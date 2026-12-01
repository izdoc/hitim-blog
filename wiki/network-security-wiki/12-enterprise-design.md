# 12 — Advanced Network Security Architecture

## 1. Defense in Depth
Không một lớp bảo vệ nào đủ: Endpoint → identity/MFA → Network Segmentation → Firewall/NDR → TLS → App Authorization → Data Encryption/Backup → Detection/IR.

### Reference topology (minh họa)
    Internet / Partners
           |
      CDN / DDoS Protection
           |
       Edge Firewall
           |
     DMZ: WAF / Reverse Proxy / Public LB
           |
      API Zone (private)
           |
      Data Zone (private)
           |
       Backup Zone (isolated)

    Admin Users → Identity Provider + MFA → VPN/ZTNA → Bastion → Management Zone
    Guest VLAN —X→ Internal applications

## 2. Trust boundaries & segmentation
Define zones by data sensitivity and functions: Guest, User, Developer, UAT, Production, DMZ, Database, Management, Backup/Recovery. **East-West Traffic** giữa workloads cũng quan trọng như **North-South Traffic** Internet↔data centre.

Chỉ route/cấp firewall rules theo business flows; block Guest→Production và DMZ→DB nếu không có yêu cầu. Đánh giá hiệu quả bằng reachability test (authorized), flow logs, firewall deny evidence và periodic rule review.

## 3. Zero Trust Architecture (ZTA)
Theo NIST SP 800-207: không cấp implicit trust chỉ vì physical network location. Sử dụng continuous verification của identity, device posture, session policy và resource-level access. Định nghĩa **Policy Decision Point (PDP)**, **Policy Enforcement Point (PEP)** trong logical architecture.

Ví dụ: Developer chỉ được truy cập UAT API từ managed device, qua IdP/MFA và Bastion, thời gian được phê duyệt; Prod DB không mở trực tiếp cho user VLAN.

## 4. North-South & East-West firewalls
- Edge firewall phân tách Internet/internal networks.
- Internal segmentation firewall hạn chế lateral movement.
- Host-based firewall + Kubernetes NetworkPolicy khi dùng orchestrator; không coi cluster default as deny unless configured.
- Egress filtering giới hạn outbound destinations cần cho app.

**Rule quality:** source/destination exact, protocol/port, justification, ticket, owner, expiry, logging. Avoid Any→Any. Cẩn thận stateless vs stateful semantics, NAT order, vendor-specific matching order.

## 5. Availability engineering
HA không chỉ là hai Servers: multiple LBs, redundant paths, DNS failover tradeoffs, health checks, capacity, SLO, recovery runbooks, backups và restore tests. DDoS mitigation upstream phải cân nhắc saturating ISP circuit.

## 6. Transport security / TLS
TLS termination tại Edge/WAF có thể mở plaintext trên đoạn nội bộ nếu không re-encrypt. Threat model xác định TLS re-encryption/mTLS (mutual TLS) cho API→services, certificates lifecycle, private keys, chain trust và monitoring expiration.

## 7. Remote access / Admin plane
Phân đoạn **Management VLAN** và app traffic. SSH qua bastion, key-based auth, disable legacy Telnet/WEP, PAM/JIT privileged access, MFA, session logging. VPN split tunnel chỉ khi policy/risks phù hợp; ZTNA có thể giảm broad network access.

## 8. DNS/DHCP security
Restrict DHCP server/relay trusted interfaces; enable DHCP snooping where supported. DNS logs, restrictive recursion, avoid exposed resolver, monitor abnormal domain query spikes. DAI hỗ trợ giảm ARP spoofing khi kết hợp trusted DHCP bindings.

## 9. Observability & SOC
Firewall/VPN/WAF/LB/OS logs → central SIEM → detection → incident triage → containment. Correlate source IP before/after NAT, timestamps, user/device identity và application request ID. Reduce false positives bằng valid baseline.

## 10. Architecture Decision Records (ADR)
Mỗi quyết định quan trọng ghi: **Context**, **Decision**, **Alternatives**, **Security Impact**, **Performance/Availability Trade-offs**, **Rollback**, **Owner**, **Review Date**.

Ví dụ quyết định: dùng WPA3-Enterprise EAP-TLS thay WPA2-PSK cho employee SSID; guest dùng VLAN riêng; managed device certificates. Risk: client incompatibility; mitigation: inventory + staged rollout.

## 11. Capstone
Thiết kế môi trường công ty có 200 users, 20 APIs, SQL Server DB, VPN remote workers, public web app, 2 regions. Deliverables: IP/VLAN plan, data flow diagram, 15 firewall rules, trust boundary table, monitoring signals, RTO/RPO, failure modes, rollout/rollback. Review theo CIA, least privilege, network segmentation.
