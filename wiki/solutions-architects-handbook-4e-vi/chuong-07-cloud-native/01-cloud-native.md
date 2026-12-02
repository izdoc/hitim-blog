# Kiến trúc cloud-native là gì?

[Chương 7](README.md) · Trang PDF 325–328

Chương 5 đã giới thiệu các chiến lược di chuyển lên đám mây như lift-and-shift, replatform, repurchase và retire. Để tận dụng đầy đủ những lợi ích và mô hình tính phí của đám mây, cần áp dụng kiến trúc cloud-native. Đây là cách thiết kế, xây dựng và chạy ứng dụng nhằm khai thác năng lực của cloud computing. Ứng dụng được xây dựng để hoạt động hiệu quả, mở rộng tốt và có khả năng phục hồi trong môi trường đám mây luôn thay đổi.

Ứng dụng cloud-native vận dụng các dịch vụ đám mây, tự động hóa và phương pháp phát hành hiện đại. Những đặc điểm chính gồm:

- **Microservices.** Ứng dụng thường gồm nhiều dịch vụ nhỏ với mức phụ thuộc thấp (loosely coupled). Mỗi microservice đảm nhận một năng lực nghiệp vụ và có thể được phát triển, triển khai, mở rộng độc lập.
- **Serverless computing.** Với workload hướng sự kiện, ứng dụng có thể dùng serverless để chạy mà nhóm phát triển không phải cấp phát hay quản lý máy chủ. Nhà cung cấp phụ trách scaling, availability và vận hành hạ tầng để nhóm tập trung vào logic ứng dụng.
- **Elasticity và scalability.** Ứng dụng tăng hoặc giảm quy mô theo nhu cầu, nhờ auto-scaling và load balancing. Tài nguyên được sử dụng hiệu quả hơn và chi phí giảm.
- **Resilience và fault tolerance.** Hệ thống được thiết kế để tiếp tục hoạt động khi có sự cố. Redundancy (dự phòng), automated recovery (khôi phục tự động) và các cơ chế chịu lỗi giúp duy trì dịch vụ.
- **Automation.** Tự động hóa được áp dụng cho triển khai, mở rộng, giám sát và phục hồi. Nhờ giảm can thiệp thủ công, quy trình hiệu quả hơn và ít lỗi do con người.
- **DevOps practices.** Nhóm phát triển và vận hành cộng tác chặt chẽ, xây dựng văn hóa continuous integration, continuous delivery và cải tiến qua những vòng lặp ngắn.
- **Statelessness.** Các thành phần tránh phụ thuộc vào trạng thái cục bộ của một máy chủ. Nhờ đó, ứng dụng dễ mở rộng theo chiều ngang (horizontal scaling).
- **API-first.** API có vai trò trung tâm. Giao diện rõ ràng và tài liệu đầy đủ giúp microservice giao tiếp với nhau và tích hợp với dịch vụ khác.
- **Continuous monitoring and improvement.** Hệ thống được theo dõi liên tục về hiệu năng, độ tin cậy, bảo mật và chi phí. Logs, metrics, traces, cảnh báo và tín hiệu về trải nghiệm người dùng giúp nhóm phát hiện vấn đề và cải tiến.
- **AI-ready operations.** Hệ thống hiện đại ngày càng có thêm dịch vụ generative AI, model gateway, retrieval service, event processor và agent workflow. Các thành phần này cũng cần tự động hóa, phân quyền tối thiểu (least privilege), observability, scaling và cô lập lỗi như các phần còn lại.

Di chuyển lên đám mây là cơ hội sử dụng tính năng của nền tảng hiệu quả hơn. Với giá pay-as-you-go, chi phí gắn với lượng tài nguyên thực tế sử dụng. Có thể tăng giảm tài nguyên theo tải mà không cần đầu tư hạ tầng cố định. Tuy nhiên, cần tính toán việc cấp phát để tránh overprovisioning và chi phí không cần thiết.

Hạ tầng toàn cầu của đám mây cho phép triển khai ứng dụng ở nhiều region, gần người dùng hơn để giảm latency và cải thiện trải nghiệm. Doanh nghiệp có thể phục vụ nhiều địa điểm mà không cần xây data center ở khắp thế giới.

Chuyển từ capital expenditure (CapEx, chi phí đầu tư) sang operational expenditure (OpEx, chi phí vận hành) cũng mang lại lợi ích tài chính. Chi phí được phân bổ theo thời gian thay cho khoản đầu tư phần cứng và bảo trì ban đầu. Cách này phù hợp hơn với việc lập ngân sách và phân bổ nguồn lực. Khi đội ngũ và ứng dụng phân tán, kiểm soát chi phí trở thành thách thức, nên cần các biện pháp quản lý hiệu quả giữa các nhóm.

Kiến trúc cloud-native giúp khai thác khả năng mở rộng, tính linh hoạt và hiệu quả chi phí. Hãy xét ứng dụng media streaming (phát nội dung đa phương tiện) để so sánh cách cloud-native kết hợp serverless với kiến trúc on-premises.

Trong phương án cloud-native, xác thực người dùng, gợi ý nội dung, mã hóa video và lưu trữ được xây thành các microservice riêng. Các dịch vụ được đóng gói thành serverless function để chạy khi có event hoặc trigger phù hợp. Ví dụ, tải video mới lên sẽ tự động kích hoạt function mã hóa video. Tương tác của người dùng kích hoạt function gợi ý nội dung. Managed services đảm nhận cơ sở dữ liệu, lưu trữ, xác thực và cả môi trường thực thi function.

Trong phương án on-premises của ví dụ, ứng dụng chạy trên máy chủ và hạ tầng của công ty. Một ứng dụng monolithic đảm nhận xác thực, phân phối nội dung và xử lý video. Muốn mở rộng, nhóm phải thao tác thủ công và mua thêm phần cứng.

Khi phát triển cloud-native, cần cân nhắc **provider lock-in**, tức mức độ phụ thuộc vào nhà cung cấp. Công cụ và dịch vụ riêng của một nền tảng như AWS có thể khó chuyển nguyên trạng sang nền tảng khác. Tên dịch vụ, cách gọi và khả năng cung cấp có thể khác nhau đáng kể. Những tính năng chuyên biệt giúp tối ưu vận hành trên nền tảng đã chọn nhưng có thể khiến việc di chuyển về sau phức tạp hơn. Vì vậy, cần cân bằng giữa lợi ích của tính năng nâng cao và mức độ độc lập với nền tảng muốn duy trì.

So với cách triển khai on-premises truyền thống trong ví dụ, cloud-native kết hợp serverless có thể cải thiện scalability, hiệu quả chi phí, resilience và tốc độ đáp ứng.

[Đọc tiếp: Xây dựng kiến trúc serverless](02-serverless.md)
