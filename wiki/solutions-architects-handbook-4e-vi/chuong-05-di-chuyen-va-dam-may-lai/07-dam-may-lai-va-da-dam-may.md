# Kiến trúc đám mây lai và đa đám mây

[Mục lục chương](README.md) · Trang PDF 264–268

## Xây dựng kiến trúc đám mây lai

Nhiều doanh nghiệp cần chuyển dần, kết nối phần chạy tại chỗ với phần trên đám mây. Mô hình lai cho phép mở rộng sang đám mây trong khi tài nguyên mới vẫn giao tiếp với hệ thống nội bộ. Những lý do thường gặp gồm giữ hệ thống cũ đang chạy trong khi refactor và triển khai blue-green, duy trì mainframe chưa có môi trường tương thích, đáp ứng tuân thủ, giữ cơ sở dữ liệu tại chỗ khi chuyển máy ứng dụng trước, kiểm soát chi tiết một phần hoặc lấy dữ liệu tại chỗ lên phân tích.

Dịch vụ lai có thể tích hợp mạng, bảo mật, quyền truy cập, tự động hóa di chuyển và hỗ trợ điều khiển từ công cụ quản lý hiện có. Hình dùng AWS Direct Connect để minh họa kết nối tốc độ cao và độ trễ thấp.

![Hình 5.8 — Kết nối lai tại chỗ và AWS](assets/hinh-5.8.jpg)

*Hình 5.8 — Kết nối qua AWS Direct Connect. [Bản dịch nhãn](CHU-TRONG-HINH.md#hình-58).*

Router khách hàng hoặc đối tác kết nối vào mạng AWS tại điểm Direct Connect qua kết nối dedicated hoặc hosted. Giao diện ảo riêng (private VIF) nối đến VPC qua virtual private gateway (VGW) trong cấu hình này. Đường từ trung tâm dữ liệu đến điểm kết nối có thể do nhà mạng cung cấp. Ví dụ sách nêu AT&T, Verizon, T-Mobile và Comcast tại Mỹ. VPC là mạng đám mây riêng ảo, VLAN là mạng cục bộ ảo, WAN là mạng diện rộng.

Theo mốc tháng 10/2026 trong sách, cổng dedicated có mức 1, 10, 100 và 400 Gbps, hosted có thể từ 50 Mbps đến 25 Gbps tùy đối tác. Đây là tốc độ kết nối, thông lượng thực tế của ứng dụng cần đo riêng. Direct Connect mặc định không mã hóa lưu lượng. Khi cần mã hóa, sách nêu VPN IPsec trên kết nối hoặc MACsec trên đường vật lý được hỗ trợ. [Tùy chọn kết nối AWS](https://docs.aws.amazon.com/directconnect/latest/UserGuide/connection_options.html) · [Mã hóa khi truyền](https://docs.aws.amazon.com/directconnect/latest/UserGuide/encryption-in-transit.html)

| Lợi ích | Rủi ro cần cân nhắc |
|---|---|
| Giữ workload thiết yếu trong hạ tầng kiểm soát được, dùng tài nguyên công cộng nơi phù hợp | Quản lý nhiều môi trường và kết nối phức tạp hơn |
| Thêm năng lực theo nhu cầu và tải đỉnh | Tài nguyên nhàn rỗi hoặc shadow IT có thể đẩy chi phí lên |
| Phân tán tài nguyên, tăng khả năng phục hồi và liên tục kinh doanh | Thêm bề mặt phơi lộ và khó quản lý tuân thủ khi dữ liệu phân tán |
| Thử dịch vụ mới trong khi phần lõi vận hành tại chỗ | Cần điều phối, quản trị và giám sát xuyên môi trường |

Cân nhắc sự phù hợp với nhu cầu, năng lực và mục tiêu tổ chức.

## Tiếp cận đa đám mây

Đa đám mây dùng từ hai nhà cung cấp công cộng trở lên, ví dụ AWS, Google Cloud, Azure và Oracle Cloud. Phân bố workload theo vùng cung cấp, năng lực và chi phí. Có thể kết hợp với hạ tầng tại chỗ.

Ưu điểm là chọn dịch vụ theo thế mạnh, tăng lựa chọn và khả năng đàm phán, có phương án thay nhà cung cấp khi SLA không đáp ứng. Có thể thiết kế DR sang nhà cung cấp khác ở cùng khu vực nếu kiến trúc và phụ thuộc cho phép. Khả năng chuyển hoặc phục hồi cần được thiết kế, kiểm thử trước.

Thách thức đầu tiên là kỹ năng. Cần người hiểu đa đám mây và chuyên gia từng nền tảng, hoặc tư vấn/tích hợp bên ngoài. Thách thức thứ hai là dữ liệu, bảo mật, tính sẵn sàng và hiệu năng xuyên đám mây. Tổ chức vẫn chịu trách nhiệm về quản lý nhất quán, dữ liệu di chuyển và mức hiệu năng khi kết nối các nền tảng.

[Tiếp theo — CloudOps và đọc thêm](08-cloudops-va-tong-ket.md)
