# 09 — Network Visibility & Troubleshooting với CLI

## Tool map
| Tool | Nhiệm vụ | Ví dụ |
|---|---|---|
| ping | ICMP Echo reachability | `ping -c 4 192.168.1.1` |
| traceroute / tracert | Hop-by-hop network path | `traceroute 8.8.8.8` |
| nslookup / dig | DNS records | `dig example.com A` |
| arp / ip neigh | IP-to-MAC neighbors | `ip neigh show` |
| ip / ipconfig | Interface/IP/mask | `ip -br addr` |
| ss | local sockets/listeners | `ss -tulpen` |
| curl | HTTP(S)/TLS/app reachability | `curl -I https://example.com` |
| Nmap | Port scan / service detection | `nmap -sV -p 22,80,443 192.0.2.10` |
| tcpdump | Command-line packet capture | `sudo tcpdump -i eth0 -nn 'tcp port 443'` |
| Wireshark | Packet protocol inspection | Display filter `dns` |

Chỉ scan/capture phạm vi hệ thống được ủy quyền. Không phải máy nào cũng có `eth0`; dùng `ip -br link` để chọn interface.

## Nmap semantics
- `open`: phản hồi cho thấy service đang listen/accept.
- `closed`: target có thể reach nhưng port không listen.
- `filtered`: Nmap chưa thể xác định do packet filtering/no response.
- `-sV`: service/version probing; `-p-`: toàn bộ 65535 TCP ports (theo scan type).
- Không khẳng định service thật dựa duy nhất trên port number; `-sV` cũng là fingerprint, có thể sai.

    nmap -sV -p 22,80,443 192.0.2.10
    nmap -p- 192.0.2.10

## Wireshark practical display filters
    ip.addr == 192.168.1.10
    tcp.flags.syn == 1 && tcp.flags.ack == 0
    tcp.port == 443
    dns
    arp
    icmp
    tcp.analysis.retransmission

Cần capture trên interface có traffic; switched network không tự gửi mọi unicast frames đến máy sniffing. SPAN/TAP dùng cho passive sensor. Wireshark có thể xem TLS metadata, nhưng không tự giải mã application plaintext của TLS mạnh khi thiếu session secrets.

## Diagnostic decision tree
1. Interface UP? IP + mask đúng? `ip addr`/`ipconfig`.
2. Local network? `ping gateway`; ARP/neighbor entries?
3. Gateway & routing? `ip route get 8.8.8.8`, `traceroute`.
4. DNS? `dig` hoặc `nslookup`.
5. Port? `ss` tại server / `nmap` authorized.
6. TLS/certificate? `curl -vI https://host` ; cảnh báo cert có nguyên nhân gì, không tắt verification.
7. Logs? firewall denies, proxy logs, LB health, server access/error, timeout trends.

## Troubleshooting recipes
- IP ping OK, hostname fails → DNS/resolver.
- DHCP client không lấy IP → DHCP scope/relay/VLAN/firewall.
- TCP 22 bị deny cuối rule list → firewall rule.
- HTTPS 443 open nhưng browser error → TLS/cert/virtual host/app issue có thể.
- ARP cache gateway MAC đột ngột đổi → kiểm tra legitimate failover vs ARP spoofing.

## RHEL/Linux commands
    ip route
    ip neigh
    ss -lntp
    sudo firewall-cmd --list-all
    sudo journalctl -u NetworkManager --since "1 hour ago"

Tất cả output/lệnh chỉ là ví dụ; cú pháp và quyền truy cập tùy distro.
