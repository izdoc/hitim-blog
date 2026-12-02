# Áp dụng cloud-native pattern cho generative AI và agentic AI workload

> Nguồn: Chương 7, trang PDF 362–365.

Ứng dụng **generative AI** và **agentic AI** nên được thiết kế như hệ thống cloud-native để có thể mở rộng, tích hợp nền tảng doanh nghiệp và chạy tin cậy trên production. Một lời gọi model tự nó chưa phải là kiến trúc; đó chỉ là một thành phần trong hệ thống lớn hơn. Vẫn cần experience layer, API layer, model gateway, retrieval layer, memory hoặc state store, tool gateway, workflow orchestration, policy check, evaluation, monitoring và audit logging.

Điều này quan trọng khi đi xa hơn **proof of concept (PoC)**. Trong PoC, team có thể kết nối UI trực tiếp với model để chứng minh model trả lời câu hỏi hoặc tóm tắt tài liệu được. Cách này hữu ích để học, nhưng chưa đủ cho production. Production cần authentication, authorization, bảo vệ dữ liệu, input validation, rate limit, kiểm soát chi phí, fallback, error handling và traceability. Đồng thời cần biết dữ liệu nào được truy xuất, model nào được gọi, tool nào được dùng, câu trả lời nào được tạo và hành động có được con người phê duyệt hay không.

Ví dụ, trợ lý IT support của doanh nghiệp nhận yêu cầu xử lý incident qua giao diện chat. Trợ lý có thể truy xuất runbook đã phê duyệt, tóm tắt tín hiệu monitoring gần đây, kiểm tra service health, gọi ticketing API và đề xuất kế hoạch khắc phục. Có thể dùng serverless function xử lý event, queue cho công việc bất đồng bộ, event stream cho telemetry, managed database cho state và API để kiểm soát truy cập tool. Kiến trúc có thể mở rộng mà không cho AI agent truy cập trực tiếp mọi hệ thống doanh nghiệp.

Trong thiết kế này, mỗi cloud-native pattern có vai trò rõ ràng. Stateless service giúp mở rộng agent runtime vì bất kỳ compute instance hoặc function đang sẵn sàng nào cũng xử lý được request. Stateful store quản lý lịch sử hội thoại, task state và tiến độ workflow, kèm retention và access control. Event-driven pattern ghi nhận tool call, phê duyệt, model response, kết quả evaluation và kết quả thực hiện. Queue hỗ trợ công việc kéo dài, retry và **back-pressure** khi downstream chậm. API mở quyền sử dụng tool theo cách kiểm soát được, thay vì cho agent truy cập trực tiếp cơ sở dữ liệu hay hệ thống nội bộ.

**Retrieval** cũng cần thiết kế cloud-native. Nếu trợ lý dùng tri thức doanh nghiệp, cần pipeline tiếp nhận tài liệu, quy trình indexing, vector store hoặc search service, metadata filter, access control và chiến lược làm mới dữ liệu. Tổ chức y tế có thể cho trợ lý truy xuất tài liệu chính sách, nhưng chỉ khi người dùng có quyền đọc chúng. Trợ lý ngân hàng có thể truy xuất chính sách sản phẩm, nhưng không được lấy dữ liệu khách hàng bị hạn chế nếu request chưa được cấp quyền và ghi log. Retrieval layer phải thực thi quyền truy cập, độ mới của dữ liệu và khả năng truy nguồn.

**Tool gateway** là thành phần quan trọng khác. Agentic AI thường cần gọi ticketing system, CRM, payment service, knowledge base, monitoring system hoặc workflow engine. Không nên để model gọi trực tiếp các hệ thống này. Thay vào đó, chỉ cung cấp các hành động đã được chấp thuận qua tool gateway hoặc API layer. Nhờ vậy có thể kiểm tra input, áp dụng policy, thực thi **least privilege**, ghi log mọi hành động và yêu cầu con người phê duyệt thao tác rủi ro cao. Đọc một incident ticket có thể ít rủi ro, nhưng khởi động lại production service cần phê duyệt và kế hoạch rollback.

Cloud-native pattern cũng giúp quản lý độ tin cậy và sự cố. Model có thể trả lời thiếu; retrieval service có thể không sẵn sàng; tool call có thể timeout; workflow có thể phải dừng để chờ phê duyệt. Retry, timeout, circuit breaker, dead-letter queue, fallback response và escalation path giúp hệ thống có hành vi dự đoán được. Chẳng hạn, khi monitoring API không hoạt động, trợ lý không được tự bịa thông tin service health. Nó cần nói rõ tín hiệu hiện không có, tiếp tục bằng bằng chứng đang có hoặc chuyển cho người vận hành.

**Observability** rất quan trọng với GenAI và agentic AI. Monitoring truyền thống theo dõi latency, error, throughput và mức sử dụng tài nguyên. Hệ thống AI còn cần theo dõi phiên bản prompt, phiên bản model, chất lượng retrieval, thành công của tool call, chi phí mỗi request, lượng token, vi phạm policy, phản hồi người dùng và tỷ lệ escalation. Những dữ liệu này giúp xác định hệ thống đang cải thiện hay bị drift, đồng thời hỗ trợ team vận hành điều tra incident khi đề xuất của AI không rõ ràng hoặc sai.

**Security và governance** phải được thiết kế ngay từ đầu. GenAI có thể gặp prompt injection, rò rỉ dữ liệu, retrieval trái phép, dùng tool không an toàn và câu trả lời thiên lệch hoặc thiếu chính xác. Các biện pháp cloud-native như identity and access management, encryption, network segmentation, secrets management, logging, policy-as-code và automated guardrail giúp giảm rủi ro. Với agentic AI, còn cần xác định ranh giới hành động, quy tắc phê duyệt, bằng chứng audit và điều kiện dừng.

Với vai trò solutions architect, cần dùng cloud-native pattern để đưa GenAI và agentic AI từ PoC lên production. Mục tiêu không chỉ là tạo câu trả lời hữu ích, mà còn xây dựng hệ thống an toàn, tin cậy, quan sát được và có ý thức về chi phí, để đội ngũ thực tế có thể vận hành và các cơ chế kiểm soát nghiệp vụ có thể quản trị. Tư duy cloud-native giúp AI workload dễ mở rộng, giám sát, bảo mật và cải thiện theo thời gian.

Đến đây, chương đã trình bày nhiều design pattern cloud-native. Phần tiếp theo xem xét các anti-pattern cần tránh.

---
[Trước: Backend for Frontend](12-bff.md) · [Mục lục](README.md) · [Tiếp: Anti-pattern](14-anti-patterns.md)
