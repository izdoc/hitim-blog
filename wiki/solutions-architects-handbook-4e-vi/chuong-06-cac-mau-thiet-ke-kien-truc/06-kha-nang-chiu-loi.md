# Ngắt mạch, phân khoang và IP di động

[Chương 6](README.md) · Trang PDF 302–305

## Tìm hiểu mẫu ngắt mạch (Circuit Breaker)

Trong hệ thống phân tán, một dịch vụ thường gọi dịch vụ phía sau. Lời gọi có thể thất bại ngay hoặc treo mãi mà chưa có phản hồi. Thử lại vài lần là cách xử lý quen thuộc, nhưng dịch vụ từ xa có thể cần nhiều phút hoặc nhiều giờ để phục hồi. Liên tục gọi lại khiến người dùng chờ lâu hơn rồi vẫn nhận lỗi. Trong lúc đó, các lần thử lại chiếm luồng xử lý và có thể gây lỗi dây chuyền.

Bộ ngắt mạch theo dõi sức khỏe của dịch vụ phụ thuộc. Khi nhận thấy dịch vụ đang gặp vấn đề, nó cho yêu cầu kết thúc sớm hoặc chuyển sang phương án dự phòng. Ví dụ, trang chủ của một nền tảng xem phim gọi dịch vụ gợi ý. Nếu dịch vụ này liên tục báo lỗi hoặc quá hạn, trang chủ vẫn có thể hiển thị một danh sách phim đơn giản.

Có thể theo dõi các yêu cầu thành công và thất bại trong một khoảng thời gian gần nhất, rồi vận hành mạch theo ba trạng thái.

1. **Đóng.** Lời gọi đi qua bình thường. Nếu tỷ lệ yêu cầu lỗi trong khoảng quan sát vượt ngưỡng, hoặc tổng số ngoại lệ vượt ngưỡng tuyệt đối, bộ ngắt mạch mở.
2. **Mở.** Trong thời gian chờ đã định, hệ thống báo lỗi ngay cho lời gọi thay vì tiếp tục gửi đến dịch vụ đang hỏng.
3. **Hé mở để thăm dò.** Khi hết thời gian chờ, cho một tỷ lệ nhỏ yêu cầu đi qua. Khi đủ số yêu cầu thành công trong khoảng quan sát, hoặc không còn thấy lỗi theo tiêu chí đã chọn, đóng mạch để phục vụ bình thường.

Khi triển khai, cần quyết định máy trạng thái theo dõi và chia sẻ các bộ đếm như thế nào. Có thể lưu trạng thái trong DynamoDB, Redis, Memcached hoặc kho khác có độ trễ thấp.

## Triển khai mẫu phân khoang (Bulkhead)

Vách kín nước trên tàu chia thân tàu thành các khoang. Nếu vỏ tàu thủng ở một vị trí, vách ngăn hạn chế nước lan ra toàn tàu. Trong kiến trúc phần mềm, ta cũng chia tài nguyên hoặc dịch vụ thành từng nhóm để một sự cố chỉ ảnh hưởng đến một phần hệ thống.

![Hình 6.10 – Tách dịch vụ dùng chung thành các nhóm tài nguyên riêng](hinh/6-10.jpg)

**Đọc hình.** Bên trái, dịch vụ 1 và dịch vụ 2 cùng gọi dịch vụ 3. Bên phải, dịch vụ 1 dùng nhóm tài nguyên số 1 của dịch vụ 3, còn dịch vụ 2 dùng nhóm số 2.

Trong Hình 6.10, dịch vụ 1 và 2 cùng cần dịch vụ 3. Tách dịch vụ 3 thành hai nhóm tài nguyên giúp một nhóm vẫn phục vụ được bên gọi của mình khi nhóm kia hỏng. Mức ảnh hưởng phụ thuộc vào bên nào sử dụng nhóm gặp lỗi. Khi thiết kế dịch vụ dùng chung, cần cân nhắc bốn điểm.

- Giữ cho phần còn lại của ứng dụng tiếp tục chạy khi một dịch vụ hỏng.
- Cân nhắc phần tài nguyên có thể bị dùng kém hiệu quả do đã chia riêng. Khi một khoang hoạt động chậm, các khoang khác vẫn cần giữ được hiệu năng.
- Chọn kích thước nhóm vừa đủ để quản lý và phục vụ tải dự kiến.
- Giám sát từng nhóm theo cam kết mức dịch vụ (SLA). Kiểm thử toàn ứng dụng trong tình huống một nhóm ngừng hoạt động để biết các phần còn lại phối hợp ra sao.

Ranh giới phân khoang cần xuất phát từ yêu cầu nghiệp vụ hoặc kỹ thuật. Chẳng hạn có thể dành tài nguyên riêng cho nhóm khách hàng hoặc dịch vụ gọi có mức ưu tiên cao để tải thông thường không kéo theo lỗi dây chuyền.

## Tạo mẫu IP di động (Floating IP)

Một số ứng dụng cũ ghi cố định địa chỉ IP, tên DNS hoặc tham chiếu giao diện mạng ngay trong mã hoặc cấu hình. Thay máy chủ để nâng cấp có thể kéo theo sửa ứng dụng, kiểm thử lại và ngừng dịch vụ.

Một cách xử lý là tạo máy chủ thay thế nhưng giữ IP và tên DNS. Ta chuyển giao diện mạng từ máy gặp vấn đề sang máy mới. Giao diện mạng thường được thực hiện bằng card mạng (NIC), có thể là phần cứng hoặc giao diện ảo. Sau khi chuyển, máy mới tiếp nhận danh tính mạng cũ nên ứng dụng tiếp tục dùng cùng địa chỉ. Nếu cần quay lui, chuyển giao diện về máy ban đầu.

![Hình 6.11 – Chuyển địa chỉ IP hoặc giao diện mạng giữa hai máy](hinh/6-11.jpg)

**Đọc hình.** Cả hai phương án đều giữ điểm truy cập qua Route 53. Bên trái, thành phần được gán lại là địa chỉ Elastic IP. Bên phải, thành phần được chuyển là giao diện mạng Elastic Network Interface.

Trên AWS, nếu chỉ cần giữ IP công cộng, có thể gán lại Elastic IP cho máy thay thế. Nếu cần chuyển cả địa chỉ công cộng và riêng, có thể dùng Elastic Network Interface như trong hình.

Đây là cách hỗ trợ tương thích khi di chuyển hoặc hiện đại hóa ứng dụng cũ. Với ứng dụng mới trên đám mây, nên ưu tiên cân bằng tải, định tuyến DNS, kiểm tra sức khỏe, khám phá dịch vụ, triển khai trên nhiều vùng sẵn sàng và chuyển đổi dự phòng tự động. Các ví dụ đến đây chủ yếu dùng máy ảo. Với vi dịch vụ, container là một cách khác để triển khai và tận dụng hạ tầng.

[Đọc tiếp: Triển khai bằng container](07-container.md)
