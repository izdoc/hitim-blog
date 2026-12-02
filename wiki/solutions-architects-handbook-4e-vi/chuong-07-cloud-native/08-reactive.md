# Reactive architecture

> Nguồn: Chương 7, trang PDF 349–352.

Kiến trúc cloud-native có thể gồm nhiều thành phần hoạt động do sử dụng nhiều microservice và module nhỏ, nên cần được bảo vệ trước sự cố. **Reactive architecture** là cách thiết kế phần mềm có thể xử lý thay đổi hiệu quả và duy trì khả năng phản hồi trong nhiều điều kiện. Cách này hữu ích cho hệ thống lớn, phân tán, cần tính sẵn sàng và khả năng phản hồi cao ngay cả khi có lỗi hoặc nhu cầu tăng mạnh.

Các nguyên tắc dựa trên **Reactive Manifesto**, tài liệu nêu bốn đặc điểm cốt lõi: **responsive, resilient, elastic và message-driven**. Bản gốc dẫn người đọc đến website Reactive Manifesto.

- **Responsive — phản hồi nhanh:** ưu tiên trả lời request của người dùng kịp thời, bất kể tải hay trạng thái hệ thống.
- **Resilient — có khả năng phục hồi:** xử lý lỗi có kiểm soát, khôi phục nhanh và tiếp tục hoạt động ngay cả khi một số thành phần thất bại.
- **Elastic — co giãn:** tăng hoặc giảm quy mô theo nhu cầu, sử dụng tài nguyên hiệu quả và duy trì phản hồi khi workload thay đổi.
- **Message-driven — giao tiếp qua message:** các thành phần trao đổi message bất đồng bộ. Nhờ đó, chúng loosely coupled, được cô lập độc lập và có thể truy cập từ các vị trí khác nhau.

Reactive architecture dựa nhiều vào microservices: chia chức năng thành các service nhỏ có thể mở rộng riêng, giúp cải thiện scalability, maintainability và rút ngắn chu kỳ triển khai. Giao tiếp mang tính event-driven: các thành phần tương tác qua event bất đồng bộ, sử dụng tài nguyên hiệu quả hơn và cải thiện hiệu năng.

Dữ liệu được quản lý phi tập trung: mỗi microservice quản lý dữ liệu riêng, giảm phụ thuộc và tranh chấp tài nguyên dùng chung. Điều này cải thiện resilience và khả năng khôi phục nhanh. Isolation và autonomy là yếu tố trung tâm, giúp một thành phần thất bại độc lập mà không ảnh hưởng tính sẵn sàng toàn hệ thống, tăng khả năng chịu lỗi.

Scalability đạt được bằng **horizontal scaling**: thêm service instance để xử lý tải tăng, thay vì nâng năng lực của instance hiện có.

Kiến trúc còn sử dụng **circuit breaker, timeout và retry** để quản lý, phục hồi lỗi và ngăn sự cố ở một thành phần lan thành gián đoạn toàn hệ thống. Kết hợp các nguyên tắc này tạo ra hệ thống đáp ứng tốt hơn nhu cầu người dùng, phục hồi tốt trước lỗi và có thể graceful degradation khi chịu tải.

Reactive architecture phù hợp với hệ thống lớn, phân tán, phải xử lý workload biến động, phục hồi nhanh và mang lại trải nghiệm phản hồi tốt.

## Ví dụ nền tảng game trực tuyến

Giả sử hàng nghìn người chơi cùng tương tác trong thế giới ảo. Reactive architecture giúp nền tảng duy trì phản hồi khi tải và tình trạng lỗi thay đổi:

- **Responsive:** phản hồi nhanh thao tác người chơi để nhân vật di chuyển, dùng phép và tương tác với vật thể theo thời gian thực.
- **Resilient:** nếu một server ngừng hoạt động do lỗi kỹ thuật, hệ thống tự phân phối lại tải sang server khỏe mạnh, giữ trải nghiệm không gián đoạn cho các người chơi khác.
- **Elastic:** khi nhiều người tham gia vào giờ cao điểm, hệ thống cấp thêm server để scale out. Khi số người giảm, tài nguyên dư được giải phóng để tiết kiệm chi phí.
- **Message-driven:** hành động như dùng phép hoặc giao dịch vật phẩm được truyền qua message. Giao tiếp bất đồng bộ giảm bottleneck và giữ trải nghiệm mượt mà dù nhiều hành động xảy ra cùng lúc.

## Các bước triển khai

- Thiết kế các thành phần giao tiếp bất đồng bộ qua **message queue**, tránh blocking và cải thiện khả năng phản hồi.
- Triển khai **Actor model**: các actor trao đổi message và mỗi actor xử lý message tuần tự để tránh vấn đề concurrency.
- Tích hợp resilience pattern như **Circuit Breaker** và **Bulkhead**, đã trình bày ở Chương 6, để xử lý lỗi và ngăn lỗi dây chuyền.
- Sử dụng auto-scaling để cấp tài nguyên linh hoạt theo tải. Các cloud platform như AWS cung cấp công cụ cho mục đích này.
- Dùng thư viện hoặc framework reactive như **Akka**, **Spring WebFlux**, **ReactiveX**, cung cấp các abstraction để xây dựng reactive system.

## Ví dụ theo dõi quảng cáo trên AWS

![Hình 7.6 – Kiến trúc tham chiếu của ứng dụng theo dõi quảng cáo](hinh/7-6.jpg)

*Hình 7.6 – Kiến trúc tham chiếu của ứng dụng ad-tracking.*

Kiến trúc minh họa ứng dụng theo dõi quảng cáo sử dụng AWS cho cả xử lý thời gian thực và xử lý batch.

Khi người dùng xem hoặc nhấp quảng cáo, application load balancer chuyển request đến service phù hợp. Ứng dụng xử lý từng request độc lập, không ghi ngay vào cơ sở dữ liệu. Thay vào đó, **Amazon Kinesis Data Streams** thu thập event và một **AWS Lambda** function ghi chúng vào bảng **Amazon DynamoDB**. Kinesis Data Streams là dịch vụ có khả năng mở rộng và lưu trữ bền vững để thu thập, xử lý streaming data; ở đây nó làm bộ đệm event khi traffic tăng đột biến.

Để truy cập nhanh dữ liệu quan trọng, **Amazon ElastiCache for Redis** đóng vai trò primary cache. Các cập nhật dữ liệu cốt lõi được đồng bộ qua kiến trúc truyền message, dùng event stream ghi nhận và truyền thay đổi từ mọi hệ thống liên quan. Lambda function xử lý stream và làm mới primary cache, giúp hệ thống đáp ứng lượng request biến động trong khi giữ tính toàn vẹn và hiệu năng.

Các dịch vụ AWS này kết hợp để hỗ trợ tính responsive, resilient, elastic và message-driven của reactive system. Message queue là thành phần quan trọng của loose coupling, nên phần tiếp theo xem xét các queue-based pattern.

---
[Trước: Service mesh](07-service-mesh.md) · [Mục lục](README.md) · [Tiếp: Queue-based architecture](09-queues.md)
