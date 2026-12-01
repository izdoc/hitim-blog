# Trách nhiệm của kiến trúc sư và phân tích yêu cầu

[Nội dung chương](README.md) · Trang PDF gốc 67–73

## Tìm hiểu trách nhiệm của kiến trúc sư giải pháp

Sau các vai trò, chúng ta đi vào trách nhiệm chi tiết. Kiến trúc sư giải pháp là người dẫn dắt kỹ thuật, thường trực tiếp làm việc với khách hàng và đảm nhiệm nhiều trách nhiệm. Trách nhiệm chính là chuyển tầm nhìn kinh doanh của tổ chức thành giải pháp kỹ thuật, làm cầu nối giữa các bên liên quan về nghiệp vụ và kỹ thuật. Họ kết hợp chuyên môn công nghệ rộng với kinh nghiệm kinh doanh để đảm bảo triển khai giải pháp thành công.

> **Ghi chú trong sách.** Trách nhiệm có thể khác đôi chút tùy tính chất tổ chức. Tại công ty tư vấn, kiến trúc sư thường được phân công cho một dự án, khách hàng cụ thể. Tại công ty sản phẩm, họ có thể làm việc với nhiều khách hàng để hướng dẫn về sản phẩm và rà soát thiết kế giải pháp của khách hàng.

Kiến trúc sư đảm nhiệm trách nhiệm khác nhau ở các giai đoạn phát triển ứng dụng, kể cả trước khi dự án khởi động. Trong giai đoạn hình thành dự án, họ làm việc với các bên liên quan phía nghiệp vụ để chuẩn bị, đánh giá **RFP — Request for Proposal**, hồ sơ yêu cầu đề xuất.

Sau khi dự án khởi động, họ phân tích yêu cầu để đánh giá tính khả thi về kỹ thuật, xác định NFR như khả năng mở rộng, tính sẵn sàng cao, hiệu năng và bảo mật. Họ hiểu các ràng buộc dự án, lựa chọn công nghệ thông qua POC.

Khi bắt đầu phát triển, họ hướng dẫn nhóm và điều chỉnh để đáp ứng nhu cầu kỹ thuật lẫn nghiệp vụ. Sau khi ứng dụng ra mắt, họ đảm bảo ứng dụng đạt NFR đã xác định và định hình vòng cải tiến tiếp theo dựa trên phản hồi người dùng.

Phần này trình bày vai trò trong các giai đoạn phát triển sản phẩm. Hình 1.3 thể hiện các trách nhiệm chính.

![Hình 1.3 — Mô hình trách nhiệm của kiến trúc sư giải pháp](assets/hinh-1.3.png)

*Hình 1.3 — Mô hình trách nhiệm của kiến trúc sư giải pháp. Hình gốc từ sách. [Bản dịch chữ trong hình](CHU-TRONG-HINH.md).*

Các phần tiếp theo giải thích từng khía cạnh trách nhiệm.

## Phân tích yêu cầu chức năng, FR

Xác định yêu cầu nghiệp vụ ngay đầu dự án là nền tảng cho thiết kế giải pháp. Yêu cầu ban đầu thường mới ở dạng cơ bản, cần nhiều bên cùng tham gia từ sớm, bao gồm người có chuyên môn kỹ thuật, để nhận diện và hiểu chính xác. Các bên nghiệp vụ đặt ra yêu cầu đầu tiên, nhưng khi dự án phát triển về công nghệ, thường cần điều chỉnh nhiều lần. Kiến trúc sư giải pháp giữ vai trò quan trọng trong cả thiết kế ứng dụng và định hình kết quả kinh doanh tổng thể.

Họ kết hợp chuyên môn kỹ thuật với hiểu biết sâu về kinh doanh để công nghệ phù hợp mục tiêu. Họ làm sát quản lý sản phẩm, các bên liên quan, kết nối yêu cầu chức năng với giải pháp kỹ thuật và trở thành người tư vấn đáng tin cậy. Họ giúp hình dung sản phẩm cuối cùng, cách triển khai và hướng dự án đáp ứng đặc tả kỹ thuật, mục tiêu kinh doanh chiến lược, kỳ vọng người dùng.

**FR — Functional Requirements**, yêu cầu chức năng, xác định hệ thống cần làm gì, mô tả hành vi, chức năng và tính năng ứng dụng phải hỗ trợ. Chúng liên quan trực tiếp đến tương tác người dùng và những tác vụ ứng dụng thực hiện. **NFR**, yêu cầu phi chức năng, xác định cách hệ thống thực hiện chức năng và các thuộc tính chất lượng như hiệu năng, tính dễ sử dụng, độ tin cậy, bảo mật. Chúng mô tả điều kiện vận hành và ràng buộc ảnh hưởng trải nghiệm người dùng. Tiếp theo là cách kiến trúc sư làm rõ các NFR.

## Xác định yêu cầu phi chức năng, NFR

Người dùng và khách hàng có thể chưa trực tiếp nhìn thấy NFR, nhưng thiếu NFR có thể làm xấu trải nghiệm tổng thể và gây trở ngại cho kinh doanh. NFR bao gồm hiệu năng, độ trễ, khả năng mở rộng, tính sẵn sàng cao và khôi phục sau thảm họa. Hình 1.4 thể hiện các NFR phổ biến.

![Hình 1.4 — Các yêu cầu phi chức năng trong thiết kế giải pháp](assets/hinh-1.4.png)

*Hình 1.4 — Các yêu cầu phi chức năng trong thiết kế giải pháp. Hình gốc từ sách. [Bản dịch chữ trong hình](CHU-TRONG-HINH.md).*

Với NFR, kiến trúc sư cần tự đặt các câu hỏi sau.

| Nhóm yêu cầu | Những câu hỏi cần làm rõ |
|---|---|
| Hiệu năng | Người dùng phải chờ bao lâu để ứng dụng tải xong? Xử lý độ trễ mạng như thế nào? |
| Bảo mật và tuân thủ | Bảo vệ ứng dụng trước truy cập trái phép bằng cách nào? Phòng chống tấn công độc hại bằng cách nào? Tuân thủ luật địa phương và yêu cầu kiểm toán ra sao? |
| Khả năng khôi phục | Khôi phục ứng dụng sau khi ngừng dịch vụ bằng cách nào? Rút ngắn thời gian khôi phục thế nào? Khôi phục dữ liệu bị mất bằng cách nào? |
| Khả năng bảo trì | Đảm bảo giám sát và cảnh báo ứng dụng ra sao? Đảm bảo hỗ trợ ứng dụng bằng cách nào? |
| Độ tin cậy | Đảm bảo ứng dụng hoạt động ổn định, nhất quán bằng cách nào? Kiểm tra và sửa lỗi trục trặc ra sao? |
| Tính sẵn sàng | Đảm bảo tính sẵn sàng cao của ứng dụng bằng cách nào? Làm thế nào để ứng dụng chịu được lỗi? |
| Khả năng mở rộng | Đáp ứng nhu cầu tài nguyên tăng lên ra sao? Mở rộng thế nào khi mức sử dụng tăng đột biến? |
| Tính dễ sử dụng | Làm cách nào để ứng dụng dễ dùng hơn? Tạo trải nghiệm người dùng liền mạch ra sao? |

> **Ghi chú trong sách.** Một số NFR chỉ phù hợp với dự án cụ thể tùy tính chất, chẳng hạn độ rõ của âm thanh trong giải pháp tổng đài.

Chương 3, *Các nguyên tắc thiết kế kiến trúc giải pháp*, sẽ trình bày thêm về những thuộc tính này.

Kiến trúc sư tham gia từ rất sớm nên cần thiết kế giải pháp bằng cách đánh giá yêu cầu từ nhiều bên trong tổ chức. Họ đảm bảo thiết kế nhất quán giữa các thành phần hệ thống và các yêu cầu. Họ xác định NFR xuyên suốt thành phần, nhóm để đạt mức độ dễ sử dụng mong muốn trên toàn giải pháp.

NFR là phần thiết yếu của thiết kế, nhưng dễ bị bỏ qua khi nhóm quá tập trung yêu cầu nghiệp vụ, từ đó ảnh hưởng trải nghiệm người dùng. Trách nhiệm chính của kiến trúc sư giỏi là truyền đạt tầm quan trọng của NFR và đảm bảo chúng được thực hiện khi cung cấp giải pháp.

[Tiếp theo — Các bên liên quan, ràng buộc và triển khai](06-cac-ben-lien-quan-va-trien-khai.md)
