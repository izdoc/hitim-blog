# Kiểm thử hiệu năng

[Mục lục chương](README.md) · Trang PDF 469–471, đến trước “Managing performance monitoring”.

**Performance testing** đánh giá ứng dụng hoạt động thế nào dưới workload dự kiến, tập trung vào độ ổn định, tốc độ, khả năng phản hồi và khả năng mở rộng trong nhiều điều kiện. Bên cạnh **functional testing** (kiểm thử chức năng), kiểm thử hiệu năng cho biết ứng dụng phản ứng ra sao với các mức nhu cầu khác nhau. Kết quả chỉ có ý nghĩa khi workload, dữ liệu, môi trường và tiêu chí chấp nhận đại diện cho thực tế.

Hiệu năng kém có thể khiến người dùng bỏ ứng dụng, nhất là vào giờ cao điểm. Kiểm thử giúp xác định giới hạn về năng lực xử lý, độ trễ, độ ổn định và khả năng phục hồi trước khi phát hành.

Ví dụ, một website thương mại điện tử chuẩn bị cho đợt giảm giá Black Friday cần kiểm thử tải dự kiến và tải đỉnh, khả năng hoàn tất giao dịch và cách hệ thống phản ứng khi gặp lỗi trước ngày diễn ra sự kiện.

## Các loại kiểm thử hiệu năng

- **Load testing (kiểm thử tải).** Đo cách hệ thống hoạt động dưới mức tải dự kiến trong thực tế, như thử một cây cầu bằng cách tăng dần tải đến số xe tối đa dự kiến. Nếu website thương mại điện tử dự kiến đón 10.000 khách trong đợt giảm giá dịp lễ, có thể mô phỏng lượng người dùng đó để kiểm tra hệ thống. Hãy mô phỏng thao tác đại diện, đo throughput, thời gian phản hồi, tỷ lệ lỗi và tài nguyên sử dụng ở mức tải dự kiến và tải đỉnh đã lên kế hoạch, rồi so sánh với mục tiêu.
- **Stress testing (kiểm thử quá tải).** Tương tự việc thử một thang máy vượt quá sức chứa để xem nó tiếp tục chạy hay dừng. Hãy đẩy hệ thống vượt tải đỉnh dự kiến để tìm giới hạn năng lực và xem cách hệ thống phản ứng khi quá tải. Kiểm tra cách xử lý lỗi, độ ổn định, tính toàn vẹn dữ liệu và khả năng khôi phục sau khi tải giảm, để sự cố ở tình huống xấu không gây hậu quả nghiêm trọng. Ví dụ, kiểm tra ứng dụng ngân hàng khi một triệu người cố đăng nhập cùng lúc, vượt xa tải thông thường.
- **Endurance testing (kiểm thử tải kéo dài).** Xác định hệ thống có duy trì hiệu năng khi giữ mức tải dự kiến trong thời gian dài hay không. Ví dụ, kiểm tra một dịch vụ streaming có thể phát phim và chương trình liên tục suốt cuối tuần mà vẫn giữ được chất lượng và tốc độ.
- **Spike testing (kiểm thử tải tăng đột biến).** Quan sát phản ứng trước lượng truy cập tăng bất ngờ, giống như lưới điện khi mọi người cùng bật điều hòa trong đợt nắng nóng. Ví dụ, kiểm tra website tin tức khi nhiều người cùng truy cập để xem kết quả hoặc tin mới trong kỳ Olympic.
- **Volume testing (kiểm thử khối lượng dữ liệu).** Tập trung vào dữ liệu, giống như kiểm tra một thư viện có thể sắp xếp và cho mượn hàng triệu cuốn sách ra sao. Với ứng dụng dùng database, có thể thử ở quy mô hàng tỷ bản ghi. Một dịch vụ email toàn cầu có thể đo khả năng phản hồi khi tìm kiếm trong kho thư rất lớn. Hãy nạp dữ liệu thực tế ở quy mô hiện tại, quy mô dự báo và quy mô cao hơn. Ở mỗi quy mô, chạy cùng các thao tác đọc, ghi và tìm kiếm đại diện. Đo độ trễ truy vấn, throughput, lỗi, dung lượng lưu trữ và thời gian bảo trì, đồng thời kiểm tra dữ liệu vẫn chính xác.

Các công cụ gồm **Apache JMeter**, **OpenText LoadRunner** và **WebLOAD**. Chúng có thể tạo tải. Giá trị của kết quả phụ thuộc vào mô hình kiểm thử, dữ liệu, môi trường và tiêu chí chấp nhận.

Phạm vi nên gồm kiểm thử API, hành trình người dùng trên trình duyệt, mạng di động, tải database, độ sâu hàng đợi (**queue depth**) và **model inference** nếu tính năng AI nằm trên đường xử lý. Với Generative AI và Agentic AI, hãy đo cả độ trễ trung bình và **tail latency**. Chỉ một số ít tool call chậm hoặc phản hồi model quá dài cũng có thể làm trải nghiệm xấu đi.

Kiểm thử hiệu năng giúp tìm vấn đề trước khi ảnh hưởng đến người dùng. **Performance monitoring** theo dõi hệ thống sau triển khai để đội ngũ kịp phản ứng khi có vấn đề. Cả hai giúp duy trì hiệu quả và độ tin cậy ở các giai đoạn khác nhau.

---

[Phần trước — Hiệu năng Generative AI và Agentic AI](07-hieu-nang-generative-va-agentic-ai.md) · [Mục lục chương](README.md) · [Phần tiếp theo — Giám sát hiệu năng](09-giam-sat-hieu-nang.md)
