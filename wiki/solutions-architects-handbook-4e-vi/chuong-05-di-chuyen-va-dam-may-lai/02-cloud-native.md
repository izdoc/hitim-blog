# Kiến trúc cloud-native và AI tác nhân trên đám mây

[Mục lục chương](README.md) · Trang PDF 220–225

## Kiến trúc cloud-native

Tối ưu ứng dụng cho khả năng mở rộng theo nhu cầu, thiết kế phân tán và thay thế thành phần lỗi. Hạ tầng tại chỗ thường có chu kỳ mua sắm dài. Với đám mây, nhóm có thể tăng giảm tài nguyên theo tải, dùng hạ tầng toàn cầu để đặt workload gần người dùng và thử ý tưởng trước khi cấp dung lượng lớn. Tải mùa mua sắm, chẳng hạn, có thể được đáp ứng bằng co giãn thay vì giữ công suất đỉnh quanh năm.

Xây dựng khả năng phục hồi, tự khắc phục và sẵn sàng cao qua CI/CD, tự động hóa hạ tầng, theo dõi và cảnh báo. Tự động hóa giảm thao tác lặp và sai sót. Đánh giá dùng công cụ quan sát tích hợp để giảm chi phí giấy phép. Chọn vùng triển khai theo độ trễ, sẵn sàng cao, phục hồi thảm họa và ràng buộc dữ liệu. Kiến trúc sư cần nhìn từng thành phần về hiệu năng, co giãn, chịu lỗi, bảo mật và tự động hóa.

Đám mây còn cung cấp dữ liệu lớn, phân tích, ML, IoT, GenAI, AI tác nhân và mô hình nền tảng. Chi phí theo mức sử dụng thúc đẩy việc chỉ chạy tài nguyên khi cần. Theo mô hình trách nhiệm chia sẻ, nhà cung cấp bảo vệ hạ tầng bên dưới, còn khách hàng cấu hình và bảo vệ ứng dụng, dữ liệu theo dịch vụ mình chọn.

### Kiến trúc AI tác nhân trên đám mây

Bổ sung kiểm soát truy cập mô hình, truy xuất ngữ cảnh, công cụ, trạng thái quy trình, bộ nhớ, phê duyệt, chính sách và kiểm toán vào nền tảng cloud-native. Tách lập kế hoạch, thực thi, bộ nhớ, công cụ, quản trị và đánh giá. Dùng dịch vụ AI quản lý, cơ sở dữ liệu vector, bộ máy quy trình, cổng API, sự kiện, định danh và giám sát theo nhu cầu.

Ví dụ tác nhân hỗ trợ CNTT có giao diện chat, môi trường chạy tác nhân, lớp truy xuất runbook và lịch sử sự cố, cổng công cụ tích hợp ticket và giám sát, cùng luồng duyệt hành động khắc phục rủi ro cao. Chương 8 đi sâu cổng mô hình, điều phối, kho vector, quy trình và dịch vụ đánh giá.

### Thiết kế cloud-native

- Đóng gói thành phần trong container, tách dịch vụ theo nhu cầu và tự động triển khai qua CI/CD.
- Xây ứng dụng serverless với Lambda và DynamoDB. Xây hồ dữ liệu với S3, Glue cho ETL và Athena cho truy vấn theo nhu cầu.
- Dùng Bedrock cho mô hình, tác nhân và RAG. Sách nêu SageMaker AI cho huấn luyện, tinh chỉnh, triển khai, đánh giá và MLOps.
- Dùng CloudWatch cho log, giám sát và cảnh báo, CloudTrail cho kiểm toán hoạt động AWS.

![Hình 5.2 — Ứng dụng blog ngắn trên AWS](assets/hinh-5.2.jpg)

*Hình 5.2 — Kiến trúc cloud-native cho ứng dụng blog ngắn. [Bản dịch nhãn](CHU-TRONG-HINH.md#hình-52).*

Ở luồng chính, Route 53 xử lý định tuyến DNS, API Gateway là điểm vào API, Lambda xử lý kiểm tra người dùng, tra cứu hồ sơ và bài viết. DynamoDB lưu hồ sơ, metadata và trạng thái. S3 giữ ảnh, video, nội dung tĩnh. Khi tạo hoặc đọc bài, các hàm kiểm tra thông tin người dùng và đăng ký, lấy tệp cần thiết. Dịch vụ quản lý giúp ứng dụng đáp ứng lưu lượng đột biến do chiến dịch hoặc bài lan truyền.

Sau khi bài được tạo, ứng dụng phát sự kiện qua EventBridge hoặc SQS. Lambda chạy nền gọi Bedrock để kiểm duyệt, tóm tắt, trích thẻ, tạo embedding hoặc hỗ trợ RAG. Metadata làm giàu lưu vào DynamoDB và có thể lập chỉ mục vector cho tìm kiếm, bảng tin cá nhân hóa. Tách luồng AI giữ yêu cầu chính nhanh hơn. Theo dõi cả hai luồng bằng CloudWatch, CloudTrail và giới hạn quyền bằng IAM. Tính chi phí theo số yêu cầu, xử lý và dữ liệu lưu theo từng dịch vụ.

[Tiếp theo — Chiến lược di chuyển](03-chien-luoc-di-chuyen.md)
