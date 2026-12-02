# Bản dịch nhãn trong hình minh họa

[Mục lục chương](README.md)

## Hình 5.1

Các cột từ trái sang phải là tại chỗ, hạ tầng dưới dạng dịch vụ (IaaS), nền tảng dưới dạng dịch vụ (PaaS), phần mềm dưới dạng dịch vụ (SaaS). Các hàng từ trên xuống là ứng dụng và dữ liệu, hệ điều hành và môi trường thực thi, máy chủ và ảo hóa, lưu trữ, mạng. Màu đậm biểu thị phần khách hàng quản lý. Màu nhạt biểu thị phần nhà cung cấp vận hành.

## Hình 5.2

| Nhãn | Bản dịch |
|---|---|
| User request | Yêu cầu người dùng |
| Route 53 / DNS routing | Route 53 / định tuyến DNS |
| API Gateway / Secure API entry point | API Gateway / điểm vào API an toàn |
| Lambda services / User, profile, and post functions | Dịch vụ Lambda / các hàm xử lý người dùng, hồ sơ và bài viết |
| Application data | Dữ liệu ứng dụng trong DynamoDB và S3 |
| Core application path | Luồng ứng dụng chính |
| EventBridge / SQS / Post-created event | Sự kiện tạo bài viết qua EventBridge hoặc SQS |
| AI enrichment / Moderation, summary, tags, and embeddings | Làm giàu bằng AI / kiểm duyệt, tóm tắt, gắn thẻ và embedding |
| Amazon Bedrock / Models, agents, and RAG | Amazon Bedrock / mô hình, tác nhân và RAG |
| AI metadata / DynamoDB and vector search | Metadata AI / DynamoDB và tìm kiếm vector |
| Asynchronous AI enrichment path | Luồng AI làm giàu bất đồng bộ |
| Operations and governance | Vận hành và quản trị. CloudWatch, CloudTrail, chính sách IAM, cảnh báo, log kiểm toán và kiểm soát chi phí cho cả hai luồng. |

## Hình 5.3

Luồng chính đi qua hiện trạng, đánh giá, chọn hướng, xác minh và vận hành. Ứng dụng tại chỗ có phụ thuộc trung tâm dữ liệu hiện hữu. Khảo sát gồm kiểm kê, ánh xạ phụ thuộc và đánh giá.

| Nhãn | Bản dịch |
|---|---|
| Retire or retain | Loại hệ thống ít giá trị hoặc giữ lại khi rủi ro di chuyển cao. |
| Relocate | Dời nền tảng với ít thay đổi ở cấp ứng dụng. |
| Rehost | Chuyển workload lên hạ tầng đám mây. |
| Replatform | Thay đổi có chọn lọc để dùng dịch vụ quản lý. |
| Cloud native | Hiện đại hóa để tận dụng dịch vụ quản lý, tự động hóa và mở rộng. |
| Refactor | Thiết kế lại dịch vụ và dữ liệu theo mẫu cloud-native. |
| Reimagine | Thiết kế lại năng lực nghiệp vụ và trải nghiệm. |
| Repurchase | Thay bằng SaaS hoặc sản phẩm được quản lý. |
| Selected path / Validate & migrate | Hướng đã chọn / kiểm thử, bảo vệ, cutover và vận hành. |
| Cloud / Production landing zone and operations | Đám mây / landing zone production và vận hành. |

## Hình 5.4

Từ trung tâm dữ liệu tại chỗ đến đám mây công cộng, quy trình chuẩn hóa (Cloud Migration Factory) đi qua các bước khảo sát, phân tích, lập kế hoạch, thiết kế, di chuyển, tích hợp, xác minh, vận hành và tối ưu.

## Hình 5.5

Người dùng (User) đi qua Internet vào môi trường tại chỗ (On-Premises). Bộ cân bằng tải (Load Balancer) phân phối yêu cầu đến máy web (Web Server), tiếp tục qua cân bằng tải đến máy ứng dụng (App Server). Tầng dữ liệu có cơ sở dữ liệu (Database) và cơ sở dữ liệu dự phòng (DB Standby).

## Hình 5.6

| Nhãn | Bản dịch |
|---|---|
| AWS Cloud / VPC | Đám mây AWS / mạng riêng ảo |
| Availability Zone 1 / 2 | Vùng sẵn sàng 1 / 2 |
| Elastic Load Balancing | Dịch vụ cân bằng tải co giãn |
| Amazon EC2 server cluster | Cụm máy Amazon EC2 |
| Auto Scaling group / Web layer | Nhóm tự co giãn / tầng web |
| Auto Scaling group / Application layer | Nhóm tự co giãn / tầng ứng dụng |
| Database layer | Tầng cơ sở dữ liệu |
| DB instance read replica | Bản sao cơ sở dữ liệu phục vụ đọc |
| DB instance standby | Cơ sở dữ liệu dự phòng |
| Users | Người dùng |

Giữ tên Route 53, Amazon S3, Amazon CloudFront và Amazon RDS. Cụm EC2 web và ứng dụng xuất hiện ở hai vùng sẵn sàng.

## Hình 5.7

Route 53 phân phối 80% lưu lượng tới AWS ở miền Đông Hoa Kỳ, Bắc Virginia và 20% tới trung tâm dữ liệu tại chỗ ở Ireland, châu Âu. Phía AWS có cụm EC2 web, cụm EC2 ứng dụng và Amazon RDS. Phía tại chỗ có máy web, máy ứng dụng và cơ sở dữ liệu. Hai tầng dữ liệu nối qua khối sao chép dữ liệu (Data Replication).

## Hình 5.8

Trong AWS Cloud, Amazon VPC có hai vùng sẵn sàng, mỗi vùng chứa một subnet. Cổng riêng ảo (VGW) nối đến điểm AWS Direct Connect qua giao diện ảo riêng (802.1Q VLAN, BGP). Kết nối dành riêng đi tới router khách hàng, qua WAN đến mạng khách hàng có máy trạm và máy chủ từ xa. Ghi chú trong hình nêu lưu lượng Direct Connect mặc định không mã hóa.

## Hình 5.9

Sáu trụ cột vận hành đám mây trong hình là thiết lập quản trị, bảo đảm tuân thủ, cấp phát và điều phối, giám sát và quan sát, tập trung vận hành, quản lý chi phí.
