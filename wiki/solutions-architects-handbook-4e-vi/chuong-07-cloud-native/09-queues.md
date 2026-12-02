# Xây dựng kiến trúc dựa trên queue

> Nguồn: Chương 7, trang PDF 352–356.

Các phần trước đã giới thiệu thiết kế microservice với REST API. Một lời gọi **request-response đồng bộ** buộc client chờ downstream service. Nếu service đó không sẵn sàng, request có thể thất bại trừ khi hệ thống có retry hoặc cơ chế phục hồi phù hợp.

**Queue-based architecture** đặt message queue giữa các service để công việc vẫn được giữ lại khi consumer không sẵn sàng. Cách này cung cấp giao tiếp bất đồng bộ và loose coupling: sau khi khôi phục, consumer có thể xử lý tiếp các message đã giữ lại.

Các thành phần chính:

- **Message:** gồm header và body. Header chứa metadata; body chứa nội dung message thực tế.
- **Queue:** giữ các message để sử dụng sau.
- **Producer:** service tạo và publish message vào queue.
- **Consumer:** service nhận và sử dụng message.
- **Message broker:** hỗ trợ thu thập, định tuyến và phân phối message giữa producer và consumer.

Dưới đây là các pattern queue-based điển hình.

## Queuing chain pattern

Pattern này được dùng khi cần xử lý tuần tự trên nhiều hệ thống liên kết. Ví dụ, pipeline xử lý ảnh gồm nhận ảnh và lưu lên server, chạy job tạo các bản có độ phân giải khác nhau, thêm watermark và tạo thumbnail. Nếu các bước phụ thuộc chặt chẽ, lỗi ở một phần có thể làm gián đoạn toàn bộ hoạt động.

Đặt queue giữa các hệ thống và job giúp loại bỏ single point of failure và tạo hệ thống loosely coupled. Queuing chain nối các hệ thống khác nhau, đồng thời cho phép tăng số server xử lý message song song. Có thể cấu hình auto-scaling để tắt server dư khi không còn ảnh cần xử lý.

Hình dưới dùng **Amazon Simple Queue Service (SQS)** làm queue.

![Hình 7.7 – Kiến trúc queuing chain pattern](hinh/7-7.jpg)

*Hình 7.7 – Kiến trúc queuing chain pattern.*

Các bước xử lý:

1. Khi ảnh gốc được tải lên server, ứng dụng cần thêm logo công ty làm watermark cho mọi ảnh. Một nhóm server **Amazon EC2 (Elastic Compute Cloud)** chạy batch job để thêm watermark rồi đưa ảnh đã xử lý vào Amazon SQS queue.
2. Nhóm EC2 thứ hai lấy các ảnh có watermark từ queue.
3. Các EC2 worker của nhóm thứ hai xử lý ảnh và tạo các phiên bản độ phân giải khác nhau.
4. Sau khi encode ảnh, worker đưa message vào SQS queue khác để tạo thumbnail.
5. Khi ảnh đã được xử lý, job xóa message khỏi queue trước đó để giải phóng chỗ.
6. Nhóm EC2 cuối nhận message đã encode từ queue và tạo thumbnail kèm thông tin bản quyền.

Lợi ích của kiến trúc:

- Xử lý bất đồng bộ, loosely coupled cho phép trả response nhanh mà không phải đợi acknowledgment từ service khác.
- Có thể tổ chức hệ thống bằng cách dùng SQS để liên kết lỏng các EC2 instance hoặc container.
- Message trong queue vẫn được giữ nguyên khi EC2 instance gặp lỗi. Điều này quan trọng với tính toàn vẹn dữ liệu và độ vững chắc của hệ thống: xử lý tiếp tục khi server hoạt động lại. Hệ thống có thể chịu và phục hồi sau lỗi server mà không mất dữ liệu quan trọng.

Nhu cầu ứng dụng có thể biến động và tạo lượng message ngoài dự kiến. Tự động hóa workload với queuing chain giúp xử lý các biến động này. Job observer pattern sau đây giải quyết tình huống tải tăng đột ngột.

## Job observer pattern

Queuing chain tạo kiến trúc loosely coupled, nhưng khi request biến động, vẫn cần điều chỉnh năng lực xử lý theo nhu cầu. **Job observer pattern** giải quyết việc này.

Có thể tạo **auto-scaling group** dựa trên số message đang chờ xử lý trong queue. Pattern duy trì hiệu năng bằng cách tăng hoặc giảm số server instance thực hiện job.

![Hình 7.8 – Kiến trúc job observer pattern](hinh/7-8.jpg)

*Hình 7.8 – Kiến trúc job observer pattern.*

Trong hình, nhóm EC2 bên trái chạy batch job và đưa message, chẳng hạn metadata ảnh, vào queue. Nhóm EC2 bên phải nhận và xử lý các message đó, ví dụ encode ảnh. Khi số message đạt ngưỡng, **Amazon CloudWatch** kích hoạt auto-scaling để bổ sung server cho nhóm consumer, đẩy nhanh xử lý. Khi **queue depth** xuống dưới ngưỡng, auto-scaling cũng loại bỏ server dư.

Job observer điều chỉnh năng lực tính toán theo quy mô công việc, mang lại hiệu quả và tiết kiệm chi phí. Job được hoàn thành nhanh, và quá trình có khả năng phục hồi: một server lỗi không làm việc xử lý job dừng lại.

Queue-based architecture tạo loose coupling nhưng chủ yếu hoạt động theo cách **asynchronous pull**: consumer lấy message từ queue khi có sẵn.

Trong cloud-native architecture, chia công việc thành các bước nhỏ, độc lập giữa các thành phần thường hữu ích, với một event kích hoạt các event khác. Phần tiếp theo giới thiệu Pipes-and-Filters để thực hiện cách tổ chức này.

---
[Trước: Reactive architecture](08-reactive.md) · [Mục lục](README.md) · [Tiếp: Pipes-and-Filters](10-pipes-and-filters.md)
