# Bản dịch chữ trong hình minh họa

[Nội dung chương](README.md)

Giữ nguyên 14 hình được nhúng trong PDF. Bảng dưới dịch các nhãn, mô tả nội dung trực quan. Tên sản phẩm AWS được giữ nguyên.

## Hình 3.1 và 3.2

Hai hình dùng biểu tượng người, máy chủ, không có nhãn chữ cần dịch. Hình 3.1 tăng số máy để đáp ứng nhiều người hơn, minh họa mở rộng ngang. Hình 3.2 tăng kích thước một máy, minh họa mở rộng dọc.

## Hình 3.3 — Tự động co giãn máy chủ

| Nhãn gốc | Tiếng Việt |
|---|---|
| Auto Scaling Group | Nhóm tự động co giãn |
| Minimum Number of Servers | Số máy chủ tối thiểu |
| Number of Servers to Scale as Needed | Số máy chủ bổ sung khi cần mở rộng |
| Maximum Number of Servers | Số máy chủ tối đa |

Hình thể hiện ba máy tối thiểu, ba vị trí mở rộng bổ sung, tối đa sáu máy.

## Hình 3.4 — Kiến trúc ba tầng trên AWS

| Nhãn gốc | Tiếng Việt |
|---|---|
| AWS Cloud | Đám mây AWS |
| VPC | Đám mây riêng ảo |
| Availability Zone 1 / 2 | Vùng sẵn sàng 1 / 2 |
| Elastic Load Balancing | Dịch vụ cân bằng tải co giãn |
| Amazon EC2 server Cluster | Cụm máy chủ Amazon EC2 |
| Auto Scaling group | Nhóm tự động co giãn |
| Web Layer | Tầng web |
| Application Layer | Tầng ứng dụng |
| Database Layer | Tầng cơ sở dữ liệu |
| DB instance read replica | Máy cơ sở dữ liệu phục vụ bản sao đọc |
| DB instance standby | Máy cơ sở dữ liệu dự phòng |
| Users | Người dùng |

Route 53, Amazon S3, Amazon CloudFront, Amazon RDS là tên dịch vụ. Hình có tầng web, ứng dụng qua hai vùng sẵn sàng, cân bằng tải, các thành phần cơ sở dữ liệu và đường phân phối nội dung tĩnh.

## Hình 3.5 — Chống chịu bằng DNS

| Nhãn gốc | Tiếng Việt |
|---|---|
| User | Người dùng |
| Website | Website |
| DNS Server | Máy chủ DNS |
| CDN | Mạng phân phối nội dung |
| Region A / B | Khu vực A / B |
| Load Balancer | Bộ cân bằng tải |
| Auto Scaling | Tự động co giãn |
| Server Fleet | Nhóm máy chủ |
| Master Database, M | Cơ sở dữ liệu chính |
| Standby Database, S | Cơ sở dữ liệu dự phòng |

DNS định tuyến đến hai khu vực, mỗi khu vực có cân bằng tải, nhóm máy. Cơ sở dữ liệu chính kết nối sang dự phòng, CDN phục vụ nội dung.

## Hình 3.6 — Chịu lỗi

| Chữ gốc | Tiếng Việt |
|---|---|
| Workload demand: 4 equal server units | Nhu cầu xử lý tương đương bốn đơn vị máy chủ có năng lực bằng nhau. |
| 2 units per site | Hai đơn vị ở mỗi địa điểm. |
| 4 units per site | Bốn đơn vị ở mỗi địa điểm. |
| Site A | Địa điểm A. |
| Site B (failed) | Địa điểm B bị lỗi. |
| 2 units remain = 50% of required workload capacity | Còn hai đơn vị, bằng 50% năng lực cần cho tải. |
| 4 units remain = 100% of required workload capacity | Còn bốn đơn vị, bằng 100% năng lực cần cho tải. |
| In both designs, a site failure removes 50% of installed server capacity. | Trong cả hai thiết kế, lỗi một địa điểm làm mất 50% năng lực máy chủ đã lắp đặt. |

## Hình 3.7 — Khôi phục nhiều địa điểm theo mô hình lai

| Nhãn gốc | Tiếng Việt |
|---|---|
| AWS Cloud | Đám mây AWS |
| US East North Virginia Region | Khu vực miền Đông Hoa Kỳ, Bắc Virginia |
| Amazon EC2 server Cluster | Cụm máy chủ Amazon EC2 |
| Web Server Fleet | Nhóm máy chủ web |
| Application Server Fleet | Nhóm máy chủ ứng dụng |
| On-Premises | Hạ tầng tại chỗ |
| Europe Ireland | Châu Âu, Ireland |
| Web Servers | Các máy chủ web |
| Application Servers | Các máy chủ ứng dụng |
| Database | Cơ sở dữ liệu |
| Data Replication | Sao chép dữ liệu |

Route 53 định tuyến đến hạ tầng tại chỗ, hạ tầng AWS. Dữ liệu có đường sao chép giữa hai địa điểm; phía AWS dùng Amazon RDS.

## Hình 3.8 và 3.9 — Liên kết chặt, liên kết lỏng

| Nhãn gốc | Tiếng Việt |
|---|---|
| Web Server Fleet | Nhóm máy chủ web |
| Application Server Fleet | Nhóm máy chủ ứng dụng |
| Load Balancer | Bộ cân bằng tải |

Hình 3.8 nối trực tiếp nhiều máy web đến nhiều máy ứng dụng. Hình 3.9 đặt cân bằng tải ở giữa, tách hai nhóm máy.

## Hình 3.10 — Hàng đợi xử lý ảnh

| Nhãn gốc | Tiếng Việt |
|---|---|
| Image Storage | Lưu ảnh |
| Image Encoding | Mã hóa ảnh |
| Thumbnail Generation | Tạo ảnh thu nhỏ |
| Copyright Watermark | Đóng dấu bản quyền |
| Queue | Hàng đợi |
| put | Đưa thông điệp vào |
| get | Lấy thông điệp ra |

Ba hàng đợi nối lần lượt các công đoạn lưu ảnh, mã hóa, tạo thumbnail, đóng dấu bản quyền. Mỗi công đoạn đưa việc vào hàng đợi để công đoạn sau lấy xử lý.

## Hình 3.11 — Nguyên khối và microservice

| Nhãn gốc | Tiếng Việt |
|---|---|
| Monolithic Architecture | Kiến trúc nguyên khối |
| Microservice Architecture | Kiến trúc microservice |
| Server Contents | Nội dung trên máy chủ |
| Login / Login Service | Đăng nhập / dịch vụ đăng nhập |
| Order / Order Service | Đơn hàng / dịch vụ đơn hàng |
| Inventory / Inventory Service | Tồn kho / dịch vụ tồn kho |
| Cart / Cart Service | Giỏ hàng / dịch vụ giỏ hàng |
| Rating and Review / Rating and Review Service | Chấm điểm và đánh giá / dịch vụ chấm điểm, đánh giá |
| Database | Cơ sở dữ liệu |

Phía nguyên khối gom chức năng trên một máy, một cơ sở dữ liệu. Phía microservice tách thành dịch vụ cùng kho dữ liệu của chúng, có kết nối giữa dịch vụ.

## Hình 3.12 — Trải nghiệm người dùng

| Nhãn gốc | Tiếng Việt |
|---|---|
| User Experience | Trải nghiệm người dùng |
| Usability | Tính dễ sử dụng |
| Accessibility | Khả năng tiếp cận |
| Customer Satisfaction | Sự hài lòng của khách hàng |

Hai vòng tính dễ dùng, khả năng tiếp cận giao nhau ở sự hài lòng, nằm trong phạm vi trải nghiệm người dùng.

## Hình 3.13 — Kiến trúc API có thể mở rộng

| Nhãn gốc | Tiếng Việt |
|---|---|
| Web and Browser App | Ứng dụng web và trình duyệt |
| Store Point-of-Sale App | Ứng dụng bán hàng tại cửa hàng |
| Product Catalog Service | Dịch vụ danh mục sản phẩm |
| Order Service | Dịch vụ đơn hàng |
| Payment Service | Dịch vụ thanh toán |
| Shipping Service | Dịch vụ giao hàng |
| Reward API | API quyền lợi, thưởng cho khách hàng |
| Inventory DB | Cơ sở dữ liệu tồn kho |
| Order DB | Cơ sở dữ liệu đơn hàng |
| Payment DB | Cơ sở dữ liệu thanh toán |
| API | Giao diện lập trình ứng dụng |

Hai kênh dùng các dịch vụ thích hợp. Danh mục kết nối tồn kho, giao hàng. Đơn hàng kết nối giao hàng, dữ liệu đơn, Reward API. Thanh toán kết nối dữ liệu thanh toán, Reward API.

## Hình 3.14 — MVP

Hình không có nhãn chữ cần dịch. Chuỗi biểu tượng xe minh họa sản phẩm hoạt động được phát triển từng bước theo nhu cầu tải hàng, từ xe giao hàng nhỏ đến xe lớn hơn.
