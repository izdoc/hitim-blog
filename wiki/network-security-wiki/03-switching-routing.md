# 03 — Switching, VLAN, ARP, Router, Routing, Default Gateway và NAT

## Hub vs Switch vs Router
| Device | Primary layer | Forwarding |
|---|---|---|
| Hub/Repeater | L1 | lặp lại tín hiệu, không học MAC |
| Switch | L2 | MAC address table, forward known unicast |
| Router | L3 | destination IP + routing table |

Một Ethernet Switch học **Source MAC** cùng ingress port/VLAN. Khi nhận frame:
1. Known unicast MAC → đúng egress port (nếu khác ingress).
2. Unknown unicast → flood trong VLAN (trừ ingress).
3. Broadcast → flood trong VLAN; multicast theo tính năng snooping/config.

Ví dụ MAC table: Port 1 `aa:aa`, Port 2 `bb:bb`, Port 3 `cc:cc`. Frame dst=`bb:bb` → **Port 2**.

## VLAN segmentation
VLAN là logic Broadcast Domain theo IEEE 802.1Q.
- PC-A + PC-B cùng VLAN 10: giao tiếp trực tiếp ở L2 nếu IP/subnet và policy cho phép.
- PC-C VLAN 20: để trao đổi IP với VLAN 10 cần inter-VLAN routing qua Router/L3 Switch.
- VLAN giúp security separation và broadcast containment, nhưng **không tự đảm bảo security**; áp dụng ACL/firewall cho inter-VLAN flows.
- **Access Port** thường dành cho một data VLAN; **Trunk Port** mang nhiều VLAN bằng 802.1Q tags.

## ARP và NDP
ARP: ánh xạ next-hop IPv4 → MAC trong local segment. ARP Request thường broadcast; Reply thường unicast; kết quả được lưu ARP cache. IPv6 dùng Neighbor Discovery Protocol (NDP) thay ARP.

## Default gateway
Host `192.168.1.100/24` cần gửi IP Packet đến `8.8.8.8` ngoài subnet:
1. Tra route, chọn next-hop `192.168.1.1`.
2. ARP lấy MAC của Gateway.
3. Ethernet frame destination MAC = Gateway MAC; **IP packet destination vẫn 8.8.8.8**.
4. Router tra routing table và forward.

## Longest Prefix Match (LPM)
| Route | Next hop |
|---|---|
| 0.0.0.0/0 | ISP |
| 10.0.0.0/8 | R2 |
| 10.1.0.0/16 | R3 |
| 10.1.5.0/24 | R4 |

Destination `10.1.5.77` match tất cả; longest prefix là **/24 → R4**. Longest Prefix Match không chọn theo thứ tự xuất hiện trong bảng.

## NAT / PAT
- **SNAT:** thay Source IP trên outbound packet; public server nhìn thấy translated IP của NAT device, ví dụ `203.0.113.7` (documentation-only).
- **DNAT:** thay Destination IP, thường port-forward/inbound mapping.
- **PAT (NAT Overload):** ánh xạ nhiều private connections qua một public IP bằng port translation.
- **NAT state/table:** theo dõi các flow để trả packets về đúng host.
- NAT không thay thế firewall, encryption hoặc access control.

## Kiểm tra Linux
    ip -br link
    ip neigh show
    ip route get 8.8.8.8
    ip route show

**Checkpoint:** "Khác subnet thì frame đầu tiên đến đâu?" → MAC của next-hop/default gateway, không gửi thẳng MAC Internet host.
