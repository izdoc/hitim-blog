# 01 — OSI & TCP/IP: Dữ liệu đi qua mạng như thế nào?

## Mục tiêu
Phân biệt Layer 1–7 OSI, 4 lớp TCP/IP, Protocol Data Unit (PDU) và đọc các trường header khi điều tra sự cố.

## OSI 7 layers
| Layer | Tên | Vai trò | Ví dụ |
|---|---|---|---|
| 7 | Application | Chức năng ứng dụng | HTTP, DNS, SMTP, SSH |
| 6 | Presentation | Biểu diễn/encoding dữ liệu | UTF-8, serialization; TLS không gói gọn vào một lớp OSI |
| 5 | Session | Quản lý phiên | Thiết lập/duy trì phiên logic |
| 4 | Transport | End-to-end transport; ports | TCP, UDP |
| 3 | Network | Logical addressing, routing | IPv4, IPv6, ICMP |
| 2 | Data Link | Frame, MAC, local forwarding | Ethernet, Wi-Fi |
| 1 | Physical | Bits/signals | Copper, fiber, RF |

Mô hình OSI là mô hình tham chiếu: một giao thức thực tế có thể khó ánh xạ chính xác vào một tầng duy nhất.

## TCP/IP 4 lớp
- **Application:** gom chức năng OSI 5–7.
- **Transport:** TCP/UDP, source/destination port.
- **Internet:** IP address, routing, ICMP.
- **Network Access/Link:** Ethernet/Wi-Fi framing và transmission trên media.

## Encapsulation
Application Data → TCP Segment / UDP Datagram → IP Packet → Ethernet/Wi-Fi Frame → Bits. Ở mỗi hop, router thường thay L2 frame nhưng giữ Destination IP (trừ NAT hoặc một số cơ chế khác).

### Packet header ví dụ
    Ethernet destination MAC: MAC của next hop
    IP source: 10.0.0.8
    IP destination: 203.0.113.10
    TCP source port: 51514
    TCP destination port: 443
    TCP flags: SYN

- **Destination port 443** cho biết service đích thường là HTTPS; đó không phải bằng chứng chắc chắn về application protocol.
- **SYN** là bước khởi tạo TCP connection.
- **Source port 51514** thường là ephemeral port, không phải service đích.
- **MAC** định danh next-hop ở local link; IP hướng đến destination ở L3.

## TCP Three-way Handshake
1. Client → Server: **SYN**, seq=x.
2. Server → Client: **SYN-ACK**, seq=y, ack=x+1.
3. Client → Server: **ACK**, ack=y+1.

TCP cung cấp ordered reliable **byte stream**, chứ không giữ ranh giới message của ứng dụng. ACK, retransmission, flow control và congestion control cải thiện reliability nhưng không đảm bảo thành công khi đường truyền hỏng. TCP được chuẩn hóa bởi RFC 9293.

## TCP vs UDP
| | TCP | UDP |
|---|---|---|
| Connection | Connection-oriented | Connectionless |
| Delivery order | Có | Không bảo đảm |
| Reliability | ACK/retransmit | Ứng dụng tự xử lý nếu cần |
| Header | Ít nhất 20 bytes | 8 bytes |
| Use case | File transfer, SSH, HTTPS/1.1, HTTP/2 | DNS query thông dụng, VoIP/RTP, gaming, QUIC |

Low latency không có nghĩa UDP luôn nhanh hơn trong mọi tình huống. QUIC dùng UDP và tự xây reliability/security tại lớp trên. HTTP/3 chạy qua QUIC.

## Thực hành đọc header
Trên Wireshark (display filter): `tcp.flags.syn == 1`, `tcp.port == 443`, `ip.addr == 10.0.0.8`. Không nhầm capture filter với display filter.

**Tự kiểm tra:** TCP segmentation và port-based delivery thuộc OSI L4; Ethernet/Wi-Fi framing thuộc TCP/IP Network Access.
