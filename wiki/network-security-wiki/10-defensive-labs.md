# 10 — Hands-on Labs (chỉ mạng lab được phép)

Mục tiêu: mỗi lab có Setup, Steps, Expected Result, Reflection. Dùng hai VM Linux và một VM Windows nếu có; Host-only/NAT network do bạn kiểm soát. Không scan network công ty/public IP khi chưa được chấp thuận.

## Lab 1 — OSI, interface và default gateway
**Setup:** Linux VM có IP. **Steps:** `ip -br addr` → `ip route` → `ip route get 8.8.8.8` → `ip neigh`. **Expected:** biết source IP/interface, next-hop gateway và MAC next-hop (sau khi tạo traffic). **Reflection:** IP destination khác destination MAC ở chỗ nào?

## Lab 2 — CIDR/subnet
**Setup:** không cần network. **Steps:** Tính `192.168.10.0/24` và `192.168.1.0/26` (network, usable, broadcast). **Expected:** /24 = 254 usable; /26 = 62 usable; `192.168.11.5` không thuộc `192.168.10.0/24`. **Reflection:** tại sao /31 là trường hợp đặc biệt?

## Lab 3 — DNS & DHCP
**Steps:** `nslookup example.com`, `nslookup -type=AAAA example.com`, `ipconfig /all` trên Windows; Linux `resolvectl status`. **Expected:** hiểu A/AAAA, resolver, lease/gateway/DNS fields; biết tách DNS failure khỏi IP reachability. **Reflection:** DORA step 4 là gì?

## Lab 4 — TCP handshake & Wireshark
**Setup:** truy cập local HTTPS endpoint trong máy lab; Wireshark trên client. **Steps:** filter `tcp.flags.syn == 1`; quan sát SYN/SYN-ACK/ACK (nếu capture từ trước khi thiết lập connection). **Expected:** chỉ ra source/destination ports, flags và ordering. **Reflection:** TLS handshake khác TCP handshake như thế nào?

## Lab 5 — Firewall default deny
**Setup:** isolated Linux VM có console access. **Steps:** kiểm tra rules hiện tại `sudo firewall-cmd --list-all` (RHEL) hoặc `sudo ufw status verbose` (Ubuntu). **Exercise giấy:** ALLOW 443, ALLOW 80, ALLOW DNS 53, DENY ANY → TCP 22 bị drop. **Expected:** hiểu first-match semantics trong policy mẫu. **Safety:** không áp dụng rules blocking remote SSH khi không có out-of-band recovery.

## Lab 6 — Nmap limited scan
**Setup:** máy lab `192.168.56.10` được sở hữu. **Steps:** `nmap -sV -p 22,80,443 192.168.56.10`. **Expected:** biết `open`, `closed`, `filtered` và cách so sánh với `ss -lntp` trên server. **Reflection:** service identification có thể sai do đâu?

## Lab 7 — VLAN segmentation tabletop
**Setup:** vẽ một switch, PC-A/B VLAN10; PC-C/D VLAN20. **Steps:** dự đoán flows A↔B, A↔C, broadcast VLAN10; sau đó thêm router-on-a-stick và policy deny VLAN20→VLAN10. **Expected:** hiểu separation L2 vs routed inter-VLAN access. **Reflection:** VLAN alone có ngăn mọi lateral movement không?

## Lab 8 — DMZ, VPN và Incident Drill
**Setup:** giấy/diagrams; Internet → WAF/LB → DMZ proxy → API → database, remote users via VPN. **Steps:** tạo allow matrix nguồn/đích/port; chọn log/monitor; giả lập DDoS (tabletop, KHÔNG tạo flood traffic), certificate expiry, database inadvertently exposed. **Expected:** risk register + mitigation + rollback plan. **Reflection:** control nào bảo vệ Confidentiality, Integrity, Availability?

## Báo cáo lab
| Trường | Yêu cầu |
|---|---|
| Scope | Owner, VM/IP list, authorization |
| Hypothesis | Cần chứng minh điều gì |
| Evidence | Command/output được redacted, timestamp |
| Result | Expected vs Observed |
| Risks | Dữ liệu nhạy cảm, downtime |
| Cleanup | Hoàn tác cấu hình, tắt VM |
