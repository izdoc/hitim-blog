# 02 — MAC, IPv4, CIDR, Subnetting và địa chỉ đặc biệt

## MAC vs IP vs port
- **MAC Address:** thường 48 bits, Layer 2; NIC có thể có Burned-In Address (BIA), nhưng spoofing/randomization có thể thay đổi địa chỉ sử dụng.
- **IP Address:** Layer 3, định tuyến giữa networks.
- **Port Number:** Layer 4, định danh transport endpoint.
- **Subnet Mask/CIDR:** xác định network bits để kiểm tra same subnet.

## IPv4/CIDR
IPv4 = 32 bits. `/24` nghĩa 24 bits network, 8 bits host, mask `255.255.255.0`.
Một subnet IPv4 truyền thống có:
- Total addresses = `2^(32 - prefix)`.
- Usable hosts = `2^(32 - prefix) - 2` (ngoại lệ cho /31 point-to-point và /32 host route).

| CIDR | Subnet Mask | Usable IPv4 (thông thường) |
|---|---|---:|
| /8 | 255.0.0.0 | 16,777,214 |
| /16 | 255.255.0.0 | 65,534 |
| /24 | 255.255.255.0 | 254 |
| /25 | 255.255.255.128 | 126 |
| /26 | 255.255.255.192 | 62 |
| /27 | 255.255.255.224 | 30 |
| /28 | 255.255.255.240 | 14 |
| /30 | 255.255.255.252 | 2 |

### Worked example /26
`192.168.1.0/26`: host bits = 6, 64 addresses.
Network `192.168.1.0`; first usable `.1`; last usable `.62`; broadcast `.63`; tiếp theo `192.168.1.64/26`.

### Membership
`192.168.10.0/24` bao gồm host `192.168.10.5`, `.40`, `.200`, nhưng **không** bao gồm `192.168.11.5`. Cách kiểm tra chuẩn: `(IP & mask) == network`.

## RFC 1918 private ranges
- `10.0.0.0/8`.
- `172.16.0.0/12`.
- `192.168.0.0/16`.

Chúng không được public Internet định tuyến trực tiếp. `8.8.8.8` và `1.1.1.1` thuộc không gian public. `203.0.113.0/24` là **TEST-NET-3** dành riêng tài liệu, không phải RFC 1918 và không dùng làm public production IP.

## Special addresses
- `127.0.0.1`: IPv4 localhost; cả `127.0.0.0/8` dành cho loopback.
- `::1`: IPv6 loopback.
- `0.0.0.0`: unspecified; bind `0.0.0.0` thường listen mọi IPv4 interface.
- `255.255.255.255`: IPv4 limited broadcast.
- Ethernet broadcast `ff:ff:ff:ff:ff:ff`: một frame tới mọi host trong broadcast domain.
- **Unicast:** one-to-one; **Multicast:** one-to-group; **Broadcast:** one-to-all cùng domain.

## Điều dễ nhầm
- IPv4 broadcast và Ethernet broadcast không cùng thứ.
- Public IP không đồng nghĩa "luôn có thể reach"; firewall, routing, NAT policy có thể chặn.
- Không dựa vào /8, /16, /24 theo classful assumptions; dùng CIDR và longest-prefix match.

## Lab nhỏ
Linux: `ip -br addr`, `ip route`; Windows: `ipconfig /all`, `route print`. Tự tính subnet chứa `10.1.5.77/24` và broadcast. Nguồn: RFC 1918, RFC 5737.
