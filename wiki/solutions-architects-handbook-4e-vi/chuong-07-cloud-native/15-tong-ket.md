# Tổng kết Chương 7

> Nguồn: Chương 7, trang PDF 367–368.

Trong chương này, chúng ta đã tìm hiểu cách cloud-native architecture giúp thiết kế hệ thống có thể mở rộng, phục hồi, thay đổi và vận hành hiệu quả trên cloud. Cloud-native không chỉ là sử dụng hạ tầng cloud; đó còn là sử dụng managed service, automation, API, event, monitoring và thực hành bảo mật để đáp ứng nhu cầu nghiệp vụ thực tế.

Chương bắt đầu với các đặc điểm cốt lõi: microservices, serverless computing, elasticity, resilience, automation, thực hành DevOps, statelessness, API-first design và continuous monitoring. Hệ thống cloud-native hiện đại cũng cần sẵn sàng cho workload tích hợp AI, trong đó model gateway, retrieval service, memory store, tool gateway và event workflow đòi hỏi kỷ luật kiến trúc tương tự các hệ thống doanh nghiệp khác.

Chúng ta đã xem cách serverless giảm công việc quản lý hạ tầng và hỗ trợ workload event-driven, cùng các vấn đề cần thiết kế cho cold start, concurrency, quản lý state, security, monitoring, testing, cost và compliance. Sau đó, chương so sánh stateless với stateful và giải thích vì sao đưa state ra ngoài service lại quan trọng đối với khả năng mở rộng.

Các phần microservices, Saga, fan-out/fan-in và service mesh trình bày cách quản lý distributed transaction, xử lý song song, giao tiếp giữa service, bảo mật, observability và resilience. Quyết định sử dụng service mesh phải cân nhắc độ phức tạp vận hành và định hướng hiện tại của nền tảng, nhất là khi managed service tiếp tục thay đổi.

Reactive architecture, queue-based architecture, Pipes-and-Filters và EDA giúp tách rời các hệ thống và xử lý công việc bất đồng bộ. Chương cũng xem xét mô hình pub/sub và event stream, bao gồm cách analytics thời gian thực sử dụng streaming service để phát hiện thay đổi và kích hoạt hành động.

Backend for Frontend giúp điều chỉnh API cho web, mobile, smart TV và các trải nghiệm khác. Cloud-native pattern cũng áp dụng cho generative AI và agentic AI, nơi cần kiểm soát truy cập tool, workflow state, retrieval, audit log, evaluation và observability. Những kiến thức này giúp thiết kế hệ thống dễ mở rộng, có khả năng phục hồi, an toàn, có ý thức về chi phí và sẵn sàng cải tiến liên tục.

Chương tiếp theo đi vào **Agentic AI architecture design patterns**. Chúng ta sẽ tìm hiểu cách thiết kế ứng dụng AI biết lập kế hoạch tác vụ, sử dụng tool, truy xuất tri thức, quản lý memory, tuân thủ governance và hoạt động an toàn trên production. Các cloud-native pattern của chương này chính là nền tảng để xây dựng hệ thống agentic AI có khả năng mở rộng, an toàn và quan sát được.

---
[Trước: Anti-pattern](14-anti-patterns.md) · [Mục lục Chương 7](README.md) · [Mục lục sách](../README.md)
