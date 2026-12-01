# 05 — Firewall, ACL, DMZ, Forward Proxy & Load Balancer

## Firewall boundary
Firewall cho phép/chặn Traffic theo source/destination IP, ports, protocol, direction, state; NGFW có thể thêm application awareness. ACL thường kiểm soát packet flows ở router/switch/firewall.

**First-match-wins** trong rule list nếu vendor/policy áp dụng cách xử lý này. Ví dụ:
| Order | Rule | Action |
|---|---|---|
| 1 | TCP destination 443 | ALLOW |
| 2 | TCP destination 80 | ALLOW |
| 3 | UDP/TCP destination 53 | ALLOW |
| 4 | ANY | DENY |

Inbound TCP 22 không match ba allow → **DENY ANY**. Rule evaluation behavior có thể khác theo vendor; xác nhận vendor documentation. Statefulness cho phép response packets theo established session mà không cần mở inbound toàn bộ ephemeral ports.

**Best practices:** default deny; least privilege; explicit sources/destinations; change ticket; owner; expiry review; log denies và critical allows; kiểm thử trước và sau thay đổi.

## DMZ
DMZ là vùng cách ly để đặt **public-facing servers** như Web Server, reverse proxy, mail relay, public DNS. Không đặt database nhạy cảm trực tiếp trên Internet/DMZ khi không cần thiết.

    Internet → Edge Firewall → DMZ (Reverse Proxy/Web)
                               ↓ explicit allow only
                         Internal API → Database

Cho phép Internet → DMZ TCP 443; từ DMZ → Internal API chỉ các cổng và nguồn cần thiết; Internal API → Database cụ thể. **Không coi DMZ là trusted**.

## Forward Proxy vs Reverse Proxy
- **Forward Proxy** thay Client gọi Internet. Website thường thấy **proxy egress IP**, không thấy private client IP ở network source (một số headers như X-Forwarded-For có thể tiết lộ client IP).
- **Reverse Proxy** đứng trước backend server, nhận request từ client, thực hiện routing, caching, TLS termination hoặc security policies.
- Proxy ≠ VPN; TLS interception proxy cần governance/pháp lý và kiểm soát bảo mật phù hợp.

## Load Balancer
Thiết bị/phần mềm phân phối Incoming Requests giữa nhiều Web Servers. Algorithms: Round Robin, Least Connections, Weighted RR, Hash. **Health Checks** để tránh server lỗi. LB có thể là L4 hoặc L7; HA cần cả redundancy cho LB itself, state/session strategy và phù hợp application architecture.

## VLAN vs DMZ vs Firewall
VLAN tạo Broadcast Domain ở L2; routing giữa VLAN có thể cho phép traffic. DMZ là Security Zone/kiến trúc trust boundary; Firewall/ACL thi hành policy. Kết hợp mới hiệu quả.

## Mẫu rule matrix
| Source | Destination | Service | Action | Rationale |
|---|---|---|---|---|
| Internet | DMZ Reverse Proxy | TCP 443 | Allow | Public HTTPS |
| Internet | Internal Database | Any | Deny | Protect data |
| DMZ Proxy | API segment | TCP 8443 | Allow | App ingress (example) |
| API segment | DB | TCP 1433 | Allow | SQL Server, source restricted |
| Guest VLAN | Admin VLAN | Any | Deny | Segmentation |

Số port 8443 ở ví dụ là configurable, không phải mandatory standard.
