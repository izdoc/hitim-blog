# Xây dựng event-driven architecture

> Nguồn: Chương 7, trang PDF 358–361.

Khi **event-driven architecture (EDA)** được sử dụng trong cloud-native architecture, các thành phần có thể phản ứng ngay khi dữ liệu và event xuất hiện. Cloud resource mở rộng theo lượng event biến động, còn xử lý bất đồng bộ giúp các service giữ tính độc lập.

EDA giúp nối các event để hoàn thành workflow. Chẳng hạn, thanh toán online hoàn tất có thể kích hoạt tạo hóa đơn và gửi email xác nhận. Message queue thường phối hợp các công việc này; EDA cũng có thể sử dụng mô hình publisher/subscriber hoặc event stream.

## Publisher/subscriber model

Trong **publisher/subscriber (pub/sub)**, khi một event được publish, mọi subscriber nhận thông báo và thực hiện hành động phù hợp nhu cầu xử lý dữ liệu của mình.

Ví dụ, ứng dụng photo studio áp dụng các bộ lọc cho ảnh và gửi thông báo đến người dùng:

![Hình 7.9 – EDA pub/sub cho ứng dụng photo studio](hinh/7-9.jpg)

*Hình 7.9 – Event-driven architecture theo pub/sub cho ứng dụng photo studio.*

Luồng ban đầu:

1. Người dùng tải ảnh lên **Amazon S3 bucket** bằng ứng dụng web hoặc mobile.
2. S3 bucket gửi thông báo đến **Amazon SNS**.

Amazon SNS cung cấp message topic với các subscriber sau:

- Subscriber thứ nhất dùng email service; ngay khi tải ảnh xong, email được gửi đến người dùng.
- Subscriber thứ hai sử dụng **Amazon SQS queue**, nhận message từ SNS topic và dùng mã **AWS Lambda** áp dụng các filter để cải thiện chất lượng ảnh.
- Subscriber thứ ba trực tiếp sử dụng Lambda function để tạo thumbnail.

Ở đây, S3 là producer, publish message lên SNS topic cho nhiều subscriber nhận. Khi message đến SQS, nó cũng kích hoạt event để Lambda xử lý ảnh.

## Event stream model

Trong mô hình này, consumer đọc luồng event liên tục từ producer. Có thể dùng event stream để thu thập clickstream log liên tục và gửi cảnh báo nếu phát hiện bất thường, như hình dưới.

![Hình 7.10 – Kiến trúc event stream để phân tích clickstream](hinh/7-10.jpg)

*Hình 7.10 – Kiến trúc event stream cho clickstream analysis.*

**Amazon Kinesis** được dùng để tiếp nhận, xử lý và lưu streaming data liên tục. Trong hình, khách hàng nhấp trên ứng dụng thương mại điện tử qua web và mobile, tạo thành luồng click event.

Clickstream đi qua **Amazon API Gateway** đến ứng dụng analytics để phân tích theo thời gian thực. **Amazon Managed Service for Apache Flink**, trước đây là **Amazon Kinesis Data Analytics**, tính conversion rate trong khoảng thời gian nhất định, chẳng hạn số người mua hàng trong năm phút gần nhất. Sau khi tổng hợp theo thời gian thực, dịch vụ gửi kết quả đến **Amazon Data Firehose**, rồi lưu file dữ liệu vào S3 để xử lý thêm khi cần.

Một Lambda function đọc event stream và kiểm tra dữ liệu để tìm bất thường. Khi phát hiện bất thường ở conversion rate, Lambda gửi email đến team phụ trách chiến dịch. Event stream chạy liên tục, còn Lambda đọc để tìm event cụ thể.

Trong EDA, producer và consumer hoạt động độc lập, dùng event làm phương tiện giao tiếp. Producer gửi event mà không cần biết consumer nào sẽ xử lý; consumer lắng nghe event mình quan tâm mà không cần biết ai tạo ra. Vì vậy, hệ thống linh hoạt và dễ mở rộng: có thể thêm consumer mới mà không sửa producer hiện có, hỗ trợ scalability và adaptability.

## Các thách thức cần xử lý

- **Tránh xử lý trùng:** cùng event có thể được gửi nhiều lần do retry mạng hoặc service gián đoạn. Consumer cần **idempotency**, để xử lý một event nhiều lần không gây hành vi sai hoặc dữ liệu thiếu nhất quán.
- **Xử lý message lỗi:** cần cơ chế xử lý lỗi hiệu quả. Có thể sử dụng **dead-letter queue** lưu event không xử lý được để kiểm tra hoặc retry sau; consumer cũng cần logic quản lý exception mà không làm gián đoạn toàn hệ thống.
- **Thứ tự event:** xử lý đúng thứ tự có thể rất quan trọng. Có thể cần sequencing pattern hoặc **event sourcing** để duy trì thứ tự event của từng entity.
- **Theo dõi và giám sát event:** khi hệ thống mở rộng, cần theo dõi luồng event và sức khỏe hệ thống. Logging, tracing và alerting phù hợp cung cấp khả năng quan sát và chẩn đoán lỗi nhanh.
- **Quản lý event schema:** schema có thể thay đổi khi hệ thống phát triển. Cần **schema registry** và chiến lược versioning để consumer phân biệt các phiên bản event, tránh làm gián đoạn hệ thống.

EDA hỗ trợ cloud-native architecture có khả năng mở rộng cao và dễ bổ sung chức năng, nhưng đòi hỏi thiết kế và vận hành kỹ lưỡng để duy trì resilience, consistency và maintainability. Theo bản gốc, AWS đã đổi tên một số dịch vụ Kinesis nhưng vẫn giữ khả năng streaming cốt lõi: **Amazon Kinesis Data Firehose** trở thành **Amazon Data Firehose**; **Amazon Kinesis Data Analytics** trở thành **Amazon Managed Service for Apache Flink**.

Tính module cần hiện diện xuyên suốt các tầng kiến trúc. Phần tiếp theo xem xét cách BFF áp dụng ý tưởng này cho backend riêng của từng frontend.

---
[Trước: Pipes-and-Filters](10-pipes-and-filters.md) · [Mục lục](README.md) · [Tiếp: Backend for Frontend](12-bff.md)
