# Xây dựng kiến trúc RESTful cho website thương mại điện tử

[Chương 6](README.md) · [Phần trước: SOA và REST](02-soa-va-rest.md) · Trang PDF 284–286

Một website thương mại điện tử như Amazon phục vụ người dùng trên khắp thế giới và có danh mục lên đến hàng triệu sản phẩm. Mỗi sản phẩm lại có nhiều hình ảnh, bài đánh giá và video. Duy trì một danh mục lớn như vậy để khách hàng ở khắp nơi có thể tra cứu và mua sắm là một bài toán khó.

Kiến trúc tham chiếu trên AWS dưới đây áp dụng các nguyên tắc RESTful. Các dịch vụ được thiết kế để có thể vận hành độc lập với nhau ở mức cao nhất có thể.

![Hình 6.3 – Kiến trúc RESTful cho website thương mại điện tử](hinh/6-3.jpg)

**Cách đọc Hình 6.3.** Khung ngoài là đám mây AWS. Bên trong mạng riêng ảo (VPC) có dịch vụ ứng dụng thương mại điện tử, dịch vụ gợi ý sản phẩm, bộ nhớ đệm cho danh mục và phiên người dùng, cùng dịch vụ thanh toán giỏ hàng. Ở bên trái, sơ đồ thể hiện Route 53, CloudFront, kho S3 chứa nhật ký, dữ liệu lượt nhấp và ảnh sản phẩm, cùng đường riêng cho yêu cầu mua hàng và thanh toán qua kết nối mã hóa (ghi là SSL trong hình). Bên phải là công cụ tìm kiếm (ghi là Amazon Elasticsearch trong hình) và DynamoDB, nơi lưu danh mục sản phẩm, hồ sơ người dùng và giao dịch.

Các thành phần trong Hình 6.3 phối hợp như sau.

1. **Phân giải tên miền.** Khi người dùng nhập địa chỉ website vào trình duyệt, trình duyệt cần tìm địa chỉ máy chủ qua DNS. Amazon Route 53 trả lời truy vấn DNS để trình duyệt có thể kết nối đến nơi chạy ứng dụng web.
2. **Phân phối nội dung.** Khách hàng ở nhiều nơi trên thế giới thường xem qua nhiều sản phẩm trước khi mua. Danh mục có nhiều nội dung tĩnh như hình ảnh và video. Một mạng phân phối nội dung (CDN) như Amazon CloudFront lưu đệm những tệp này và phân phối chúng đến người dùng.
3. **Lưu trữ tệp.** Amazon S3 lưu nội dung của danh mục như ảnh và video sản phẩm, cùng các dữ liệu ứng dụng khác như tệp nhật ký.
4. **Duy trì phiên trên nhiều thiết bị.** Một khách hàng có thể thêm món hàng vào giỏ bằng điện thoại rồi chuyển sang máy tính để thanh toán. Để phục vụ hành trình này, ứng dụng cần lưu thông tin phiên vào một kho có khả năng lưu giữ lâu dài, chẳng hạn DynamoDB. Đây là cơ sở dữ liệu NoSQL không yêu cầu một lược đồ cố định, cũng phù hợp để lưu danh mục và các thuộc tính riêng của từng loại sản phẩm.
5. **Lưu đệm dữ liệu sản phẩm.** Amazon ElastiCache làm lớp đệm cho dữ liệu sản phẩm, giúp giảm số thao tác đọc và ghi mà cơ sở dữ liệu phải xử lý. Nhờ vậy, ứng dụng có thể đáp ứng nhanh hơn và giảm độ trễ.
6. **Tìm kiếm.** Khách hàng cần dễ dàng tìm được sản phẩm muốn mua. Chức năng này ảnh hưởng trực tiếp đến doanh số và kết quả kinh doanh. Với thiết kế mới trên AWS, tác giả gợi ý cân nhắc Amazon OpenSearch Service cho tìm kiếm và phân tích, Amazon Kendra cho tìm kiếm trong doanh nghiệp, hoặc Amazon Bedrock Knowledge Bases khi ứng dụng cần tạo sinh có hỗ trợ truy xuất thông tin (RAG).
7. **Gợi ý sản phẩm.** Dựa trên lịch sử xem hàng, những lần mua trước và ngữ cảnh hiện tại, ứng dụng có thể gợi ý thêm những món khách hàng muốn mua. Có thể xây dựng một dịch vụ riêng để đọc dữ liệu lượt nhấp và dữ liệu danh mục từ Amazon S3. Dịch vụ dùng máy học hoặc AI tạo sinh để cá nhân hóa kết quả, rồi cung cấp gợi ý qua một API có cơ chế quản trị.
8. **Triển khai và vận hành.** Ứng dụng thương mại điện tử có thể có nhiều tầng và thành phần cần triển khai thường xuyên. AWS Elastic Beanstalk tự động cấp phát hạ tầng, triển khai ứng dụng, điều chỉnh tài nguyên theo tải và giám sát ứng dụng khi chạy.

REST vẫn được dùng rộng rãi cho ứng dụng web và di động. Nhiều hệ thống hiện đại kết hợp API REST với vi dịch vụ và các mẫu kiến trúc hướng sự kiện. Chương 7 sẽ trình bày chi tiết các mẫu thiết kế này trong kiến trúc ứng dụng trên nền tảng đám mây. Phần tiếp theo của chương hiện tại tìm hiểu cách dùng bộ nhớ đệm để giảm độ trễ.

[Đọc tiếp: Xây dựng kiến trúc sử dụng bộ nhớ đệm](04-bo-nho-dem.md)
