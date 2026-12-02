# Các yếu tố cần xem xét về hiệu năng của ứng dụng di động

[Mục lục chương](README.md) · Trang PDF 458–460, đến trước mục “Performance considerations for generative AI and agentic AI applications”.

Ứng dụng di động chiếm tỷ trọng lớn trong lưu lượng trên nhiều nền tảng số. Vì vậy, hãy đánh giá hiệu năng trên các loại thiết bị và điều kiện mạng đại diện cho môi trường sử dụng thực tế. Những cách làm dưới đây tập trung vào thời gian tải, mức sử dụng tài nguyên, khả năng phản hồi, xử lý dữ liệu và kiểm thử.

- **Thời gian tải (load time).** Thời gian tải ảnh hưởng đến việc người dùng tiếp tục tương tác hay rời ứng dụng. Người dùng thường dùng ứng dụng khi đang di chuyển và cần phản hồi ngay. Để tải nhanh hơn, hãy tối ưu kích thước ảnh, áp dụng **lazy loading** (chỉ tải thành phần khi cần) và ưu tiên tải nội dung xuất hiện ngay khi mở màn hình.
- **Mức sử dụng tài nguyên (resource use).** CPU, bộ nhớ và pin trên thiết bị di động đều có giới hạn. Để ứng dụng chạy mượt và dùng ít tài nguyên, hãy chọn thuật toán hiệu quả, quản lý việc cấp phát bộ nhớ để hạn chế **memory leak** (rò rỉ bộ nhớ) và tối ưu truy vấn để chỉ lấy dữ liệu cần thiết.
- **Giao diện phản hồi nhanh (responsive UI).** Giao diện cần trực quan và phản hồi ngay khi người dùng thao tác. Hãy chạy các công việc nặng như truy xuất dữ liệu và xử lý ảnh ở nền để người dùng vẫn có thể tương tác với giao diện. **Asynchronous programming** (lập trình bất đồng bộ) và **multithreading** (đa luồng) giúp giao diện duy trì khả năng phản hồi.
- **Hiệu quả sử dụng mạng (network efficiency).** Kết nối di động có thể chậm hoặc không ổn định, nên ứng dụng cần quản lý tốt các request qua mạng. Hãy dùng **caching** cho dữ liệu ít thay đổi, tối ưu **API call** và hiển thị thông báo phù hợp khi xảy ra lỗi mạng. Những cách này giúp cải thiện cả hiệu năng lẫn trải nghiệm người dùng.
- **Mức tiêu thụ pin (battery use).** Ứng dụng làm hao pin nhanh dễ khiến người dùng bỏ dùng. Hãy tối ưu các tiến trình, quản lý **background task** (tác vụ chạy nền) để giảm tiêu thụ điện, và chỉ dùng GPS, Bluetooth hoặc các chức năng tốn điện khác khi cần. Tắt chúng khi không còn sử dụng.
- **Khả năng tương thích đa nền tảng (cross-platform compatibility).** Ứng dụng cần giữ hiệu năng tốt trên nhiều thiết bị, hệ điều hành và kích thước màn hình. Dùng **cross-platform development framework** (framework phát triển đa nền tảng) và kiểm thử kỹ trên nhiều thiết bị giúp duy trì trải nghiệm tốt và nhất quán.
- **Thiết kế trải nghiệm người dùng (UX design).** Trải nghiệm cần liền mạch và dễ hiểu. Hãy thiết kế giao diện dễ sử dụng, điều hướng đơn giản và luồng thao tác hợp lý để người dùng hoàn thành việc họ muốn với ít công sức nhất.
- **Quản lý dữ liệu (data management).** Dùng **local storage** cho dữ liệu được truy cập thường xuyên và bảo đảm dữ liệu trên thiết bị đồng bộ trơn tru với dữ liệu từ xa. Nhờ đó, người dùng có thông tin cập nhật mà ứng dụng vẫn giữ được hiệu năng.
- **Kiểm thử và bảo đảm chất lượng (testing and quality assurance).** Áp dụng quy trình kiểm thử chặt chẽ, gồm **performance testing** trên nhiều thiết bị và trong nhiều điều kiện, để ứng dụng vẫn hoạt động tốt khi chịu tải. **Automated testing** và **continuous integration (CI)** giúp phát hiện và sửa lỗi sớm trong quá trình phát triển.

Ứng dụng di động có hiệu năng tốt kết hợp thiết kế lấy người dùng làm trung tâm với cách triển khai kỹ thuật chặt chẽ. Hãy kiểm thử giao diện, thời gian tải, mức sử dụng tài nguyên, đồng bộ dữ liệu và hành vi của ứng dụng trên mạng, với các thiết bị và điều kiện đại diện cho thực tế. Phần tiếp theo áp dụng những nguyên tắc hiệu năng này cho các ứng dụng Generative AI và Agentic AI.

---

[Phần trước — Cải thiện hiệu năng mạng](05-hieu-nang-mang.md) · [Mục lục chương](README.md)

[Phần tiếp theo — Hiệu năng Generative AI và Agentic AI](07-hieu-nang-generative-va-agentic-ai.md), trang PDF 460.
