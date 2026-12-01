# 06 — Wireless Security & VPN Tunnels

## Wireless security
| Standard | Trạng thái | Ghi chú |
|---|---|---|
| Open Wi-Fi | Không có link-layer encryption ở cấu hình mở thông thường | HTTPS/TLS vẫn có thể bảo vệ application data |
| WEP | Broken | Không sử dụng; RC4/IV 24-bit và cơ chế integrity yếu |
| WPA/TKIP | Legacy, deprecated | Không sử dụng khi triển khai mới |
| WPA2-AES/CCMP | Có thể an toàn nếu cấu hình chuẩn | Mật khẩu mạnh, firmware, PMF khi khả dụng |
| WPA3-Personal | Ưu tiên mới | SAE, PMF, forward secrecy |
| WPA3-Enterprise | Enterprise authentication | 802.1X/EAP, certificate tùy EAP method |
| WPA3-Enterprise 192-bit | Bảo vệ cao hơn theo mode | Yêu cầu tương thích và policy cụ thể |

**WPA3** là đáp án đúng khi hỏi modern strongest protection trong các lựa chọn WEP/WPA/WPA3/Open. Tuy nhiên WPA3 không làm an toàn một thiết bị đã bị compromise hoặc web app bị lỗi.

## SAE, PMF, 802.1X
- **SAE (Simultaneous Authentication of Equals):** trao đổi xác thực WPA3-Personal, giúp chống offline password guessing tốt hơn WPA2-PSK handshake truyền thống.
- **PMF (Protected Management Frames):** bảo vệ một số management frame; không bảo vệ mọi loại radio-frame.
- **802.1X:** Port-based network access control dùng với EAP/RADIUS; là authentication framework, không phải encryption cipher.
- **Enterprise certificate validation:** cấu hình tin cậy CA server và đúng identity để tránh rogue authentication servers.

## Open Wi-Fi vs WPA3
Một CoffeeWiFi Open không cung cấp mã hóa Wi-Fi link-layer thông thường; một CorpNet WPA3 encrypts over-the-air client traffic. Dù dùng WPA3 vẫn cần HTTPS/TLS end-to-end và quản lý endpoint.

## VPN
**VPN (Virtual Private Network)** tạo authenticated, encrypted tunnel qua untrusted network; không làm tăng raw bandwidth một cách mặc định.
- **Remote access VPN:** laptop → VPN Gateway → internal resources.
- **Site-to-site VPN:** gateway ↔ gateway.
- **IPsec:** network-layer encryption/authenticated communication; IKE để thương lượng Security Associations.
- **TLS VPN:** dùng TLS cho secure remote access.
- **WireGuard:** VPN đơn giản dùng modern cryptography, qua UDP.

**Full Tunnel:** default traffic đi qua VPN; **Split Tunnel:** chỉ những routes xác định đi VPN. Đừng mặc định tất cả laptop traffic được bảo vệ chỉ vì icon VPN đang connected.

## Wi-Fi deployment checklist
1. Thay WEP/WPA-TKIP bằng WPA3 (hoặc WPA2-AES nếu bắt buộc).
2. Separate guest VLAN, deny internal access; guest isolation phù hợp.
3. Strong credential / WPA3-Enterprise EAP-TLS khi có PKI.
4. PMF, disable unnecessary WPS, patch AP firmware.
5. Log RADIUS/VPN authentication, monitor rogue AP và certificate warnings.
6. Review roaming, wireless coverage, availability; kiểm thử compatible devices.

**Tình huống thi:** "Wireless encryption now broken?" → WEP; "Encrypted laptop traffic over Internet?" → VPN tunnel; "Strongest new Wi-Fi?" → WPA3.
