# Đối chiếu nhãn trong hình Chương 7

[Mục lục](README.md)

Giữ nguyên ảnh gốc để bảo toàn sơ đồ, mũi tên, số bước và tên sản phẩm. Bảng dưới dịch các nhãn nội dung; tên dịch vụ, acronym và event identifier được giữ nguyên. Các bước xử lý tương ứng được dịch trong từng bài.

## Hình 7.1 — Serverless

Bản dịch toàn bộ nhãn nằm ngay dưới [Hình 7.1 trong bài serverless](02-serverless.md).

## Hình 7.2 — Stateless

| Nhãn gốc | Tiếng Việt |
|---|---|
| AWS Cloud | Đám mây AWS |
| Availability zone 1 / 2 | Vùng sẵn sàng 1 / 2 |
| VPC | Virtual Private Cloud — mạng đám mây riêng ảo |
| Elastic load balancing | Cân bằng tải co giãn |
| Amazon EC2 server cluster | Cụm server Amazon EC2 |
| DynamoDB NoSQL Store | Kho NoSQL DynamoDB |
| Auto scaling / Auto scaling group | Tự động mở rộng / nhóm tự động mở rộng |
| Web layer | Tầng web |
| Application layer | Tầng ứng dụng |
| Database layer | Tầng cơ sở dữ liệu |
| DB Instance read replica | Database instance là bản sao phục vụ đọc |
| DB Instance standby | Database instance dự phòng |

Amazon RDS, Route 53, Amazon S3 và Amazon CloudFront là tên dịch vụ.

## Hình 7.3 — Bình chọn

| Nhãn gốc | Tiếng Việt |
|---|---|
| Users send the vote to a phone number as a message | Người dùng gửi phiếu bình chọn bằng tin nhắn đến một số điện thoại |
| Message content is sent | Nội dung tin nhắn được gửi đi |
| The Lambda function extracts the vote from the message and stores it | Lambda trích phiếu bình chọn từ tin nhắn và lưu lại |
| Store each vote | Lưu từng phiếu |
| DynamoDB stores votes where DynamoDB Streams is enabled, which tracks changes in the tables | DynamoDB lưu phiếu; DynamoDB Streams được bật để theo dõi thay đổi của bảng |
| AWS Lambda writes the sum of the votes (aggregate to second) in another Amazon DynamoDB table | Lambda ghi tổng số phiếu, tổng hợp theo giây, vào bảng DynamoDB khác |
| Store the sum of votes | Lưu tổng số phiếu |
| Amazon S3 host website and query data in Amazon DynamoDB to show final dashboard | Website được lưu trên S3 và truy vấn dữ liệu DynamoDB để hiển thị dashboard kết quả |
| Route 53 provides a website address and routing to the web page | Route 53 cung cấp địa chỉ website và định tuyến đến trang web |
| The user requests to see the final voting result | Người dùng yêu cầu xem kết quả bình chọn cuối cùng |

## Hình 7.4 — Saga

| Nhãn gốc | Tiếng Việt |
|---|---|
| Order Service / Payment Service / Stock Service / Shipping Service | Dịch vụ đơn hàng / thanh toán / tồn kho / giao hàng |
| Receives create order request | Nhận yêu cầu tạo đơn |
| Order in "pending" state | Đơn ở trạng thái chờ xử lý |
| Publishes "OrderCreated" event | Phát event `OrderCreated` |
| Processes payment | Xử lý thanh toán |
| Publishes "PaymentProcessed" event | Phát event `PaymentProcessed` |
| Verifies and reserves stock | Kiểm tra và giữ tồn kho |
| Publishes "StockReserved" event | Phát event `StockReserved` |
| Schedules delivery | Lên lịch giao hàng |
| Publishes "ShipmentScheduled" event | Phát event `ShipmentScheduled` |
| Updates order to "completed" | Cập nhật đơn sang trạng thái hoàn tất |

## Hình 7.5 — Service mesh kiểu cũ

| Nhãn gốc | Tiếng Việt |
|---|---|
| Container Discovery | Khám phá container |
| Data Plane | Mặt phẳng dữ liệu |
| Control Plane | Mặt phẳng điều khiển |
| Proxy | Thành phần proxy trung gian |
| Product Catalog Microservice | Microservice danh mục sản phẩm |
| Order Microservice | Microservice đơn hàng |
| Cart Microservice | Microservice giỏ hàng |
| Inventory Microservice | Microservice tồn kho |
| AWS Identity and Access Management (IAM) | Dịch vụ quản lý danh tính và quyền truy cập AWS |

Giữ tên AWS App Mesh, AWS Cloud Map, AWS Fargate, AWS X-Ray, Amazon CloudWatch và AWS CloudTrail. Vị trí nhãn Data Plane/Control Plane giữ nguyên như hình nguồn; đây là hình kiến trúc cũ của sách, không phải sơ đồ thiết kế mới.

## Hình 7.6 — Ad-tracking

| Nhãn gốc | Tiếng Việt |
|---|---|
| Data Collection | Thu thập dữ liệu |
| Data Ingestion | Tiếp nhận dữ liệu |
| Application Load Balancer (ALB) | Bộ cân bằng tải ứng dụng |
| Amazon EC2 Container Registry | Kho container Amazon EC2, giữ tên ghi trong hình |
| Lambda Function | Hàm Lambda |
| Core Data Updates | Cập nhật dữ liệu cốt lõi |

Các tên AWS Fargate, Amazon Kinesis Data Streams, Amazon DynamoDB và Amazon ElastiCache giữ nguyên.

## Hình 7.7 — Queuing chain

| Nhãn gốc | Tiếng Việt |
|---|---|
| Put Message | Đưa message vào queue |
| Get Message | Lấy message |
| Process Job | Xử lý job |
| Delete Successfully Processed Message | Xóa message đã xử lý thành công |
| Message in Queue | Message trong queue |

Các số 1–6 khớp sáu bước được dịch trong [bài queue](09-queues.md).

## Hình 7.8 — Job observer

| Nhãn gốc | Tiếng Việt |
|---|---|
| Put Message / Get Message | Đưa message vào / lấy message ra |
| Message Queue | Hàng đợi message |
| Message Threshold | Ngưỡng số lượng message |
| Amazon CloudWatch Monitoring Queue threshold | CloudWatch giám sát ngưỡng của queue |
| AWS Auto Scaling add additional server | AWS Auto Scaling bổ sung server |

## Hình 7.9 — Pub/sub

| Nhãn gốc | Tiếng Việt |
|---|---|
| Customer Photo Upload application | Ứng dụng để khách hàng tải ảnh lên |
| Apply Filters | Áp dụng các bộ lọc |
| Email Notification | Thông báo qua email |
| Create Thumbnail | Tạo ảnh thu nhỏ |

Giữ tên Amazon API Gateway, Amazon S3, Amazon SNS, Amazon SQS và AWS Lambda.

## Hình 7.10 — Clickstream

| Nhãn gốc | Tiếng Việt |
|---|---|
| Clickstream data from customers | Dữ liệu clickstream từ khách hàng |
| Receives click events from apps | Nhận click event từ ứng dụng |
| Ingests real-time event streams | Tiếp nhận event stream theo thời gian thực |
| Conversion rates | Tỷ lệ chuyển đổi |
| Calculates conversion rates | Tính tỷ lệ chuyển đổi |
| Delivers streaming data | Chuyển dữ liệu streaming tới đích |
| Anomalies | Các bất thường |
| Detects anomalies and triggers notifications | Phát hiện bất thường và kích hoạt thông báo |
| Publishes alerts to subscribers | Phát cảnh báo đến subscriber |
| Stores raw and processed clickstream files | Lưu file clickstream gốc và đã xử lý |
| HTTP notification — Sends alert to another service | Thông báo HTTP — gửi cảnh báo đến service khác |
| Email notification — Sends alert to campaign team | Thông báo email — gửi cảnh báo đến team chiến dịch |

Tên dịch vụ giữ nguyên như hình: Amazon API Gateway, Amazon Kinesis Data Streams, Amazon Managed Service for Apache Flink, Amazon Data Firehose, AWS Lambda, Amazon SNS và Amazon S3.
