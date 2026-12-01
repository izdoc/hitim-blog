# 04 — DNS, DHCP, Ports, SSH, HTTPS, ICMP & Transport Services

## DNS: Domain → IP
DNS Resolver trả lời **A record = IPv4**, **AAAA = IPv6**. Ngoài ra MX=mail routing, NS=authoritative nameserver, TXT=text assertions, CNAME=alias, PTR=reverse DNS.

Resolution có thể dùng local cache → recursive resolver → root/TLD/authoritative chain. DNS phổ biến dùng UDP 53, cũng dùng TCP 53; DNS over TLS (DoT) dùng TCP 853; DNS over HTTPS (DoH) chạy qua HTTPS. Không mặc định mọi DNS query luôn plaintext.

"Ping IP được, ping hostname không được" → ưu tiên kiểm tra DNS resolution: resolver settings, records, suffix, cache, split-horizon, firewall 53.

    nslookup -type=A example.com
    dig example.com A
    resolvectl status

## DHCP: cấp phát địa chỉ tự động
DORA:
1. Discover: client tìm server.
2. Offer: server đề xuất lease.
3. Request: client chọn offer.
4. ACK (Acknowledge): server xác nhận lease.

DHCPv4 thường UDP 67 server / 68 client; cung cấp IP, mask, gateway, DNS, lease time. Nếu client không có IP, kiểm tra DHCP service, scope exhaustion, VLAN, DHCP relay, firewall, rogue DHCP. Địa chỉ `169.254.0.0/16` trên một số hệ thống là IPv4 link-local sau khi không nhận được cấu hình thích hợp, không phải bằng chứng duy nhất của DHCP failure.

    ipconfig /all
    ipconfig /renew
    nmcli device show

## Transport & services
TCP = connection-oriented, ordered reliable stream. UDP = connectionless, best-effort, low overhead. VoIP thường dùng RTP over UDP; DNS queries thường UDP. TCP 3-way handshake = SYN → SYN-ACK → ACK.

| Service | Well-known default |
|---|---|
| FTP control | TCP 21 |
| SSH/SFTP | TCP 22 |
| Telnet | TCP 23 (plaintext, tránh dùng) |
| DNS | UDP/TCP 53 |
| DHCPv4 server/client | UDP 67/68 |
| HTTP | TCP 80 |
| POP3 | TCP 110 |
| IMAP | TCP 143 |
| SNMP queries | UDP 161 |
| HTTPS | TCP 443 (HTTP/3 có thể UDP 443) |
| RDP | TCP/UDP 3389 |

SSH = secure remote shell; port 22 mặc định, có thể custom port. HTTPS = HTTP protected by TLS, có encryption, server authentication, integrity. Port 443 gợi ý HTTPS nhưng không chứng minh dịch vụ thực sự là HTTPS.

## ICMP và reachability
`ping` gửi ICMP Echo Request, chờ Echo Reply; RTT và packet loss. `traceroute`/Windows `tracert` hiển thị hops qua TTL/Hop Limit expiry; không nhận reply có thể do ICMP filtering chứ chưa chắc host offline.

    ping -c 4 8.8.8.8
    traceroute 8.8.8.8
    curl -I https://example.com
    ss -tulpen

## Chẩn đoán theo lớp
- Link down → NIC/cable/Wi-Fi (L1/L2).
- Không có IP → DHCP, VLAN, relay.
- Ping gateway ok, public IP fail → route/NAT/firewall.
- Ping public IP ok, name fail → DNS.
- DNS ok, TCP 443 fail → firewall/service/listener/TLS khác nhau.
