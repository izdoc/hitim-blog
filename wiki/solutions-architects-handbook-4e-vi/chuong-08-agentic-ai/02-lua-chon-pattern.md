# Lựa chọn agentic AI pattern phù hợp

[Mục lục chương](README.md) · Nguồn: trang PDF 374–376, từ “Choosing the right agentic AI pattern” đến trước “Single-agent application patterns”.

Trước khi chọn agentic AI pattern, bạn cần hiểu **decision ladder** — các cấp độ lựa chọn kiến trúc. Kiến trúc đơn giản nhất có thể đáp ứng công việc thường là điểm khởi đầu an toàn nhất. Một **direct model call** có thể đủ cho câu hỏi tự chứa đầy đủ thông tin. Bổ sung **retrieval** khi câu trả lời phụ thuộc tri thức bên ngoài; bổ sung **tool** khi hệ thống phải đọc hoặc thay đổi dữ liệu ứng dụng. Dùng **workflow orchestration** khi nhiều bước hoặc tool cần thứ tự xác định, chạy song song, retry hoặc approval. Cân nhắc nhiều agent khi có thể chia công việc thành các chuyên môn riêng hoặc tác vụ độc lập mà một agent khó quản lý hết.

Quyết định này quan trọng vì mỗi cấp độ bổ sung cả năng lực lẫn trách nhiệm. Retrieval bổ sung tri thức doanh nghiệp nhưng đòi hỏi lọc chất lượng nguồn và quyền truy cập. Tool cho phép hành động nhưng cần authorization và audit. Workflow orchestration tăng độ tin cậy nhưng cần quản lý state. Phối hợp multi-agent bổ sung năng lực chuyên môn nhưng đòi hỏi điều phối, xử lý xung đột và kiểm soát chi phí.

Khi thiết kế ứng dụng agentic AI, trước tiên hãy hiểu tác vụ nghiệp vụ, mức tự chủ cần thiết, các hệ thống agent phải truy cập và rủi ro của từng hành động. Một số use case chỉ cần truy xuất nội dung doanh nghiệp đáng tin cậy. Các trường hợp khác cần truy cập tool có kiểm soát, workflow orchestration hoặc phối hợp với specialist agent. Bảng sau so sánh các cấp độ pattern phổ biến và trường hợp sử dụng phù hợp.

| Cấp độ pattern | Khi nào sử dụng | Vấn đề kiến trúc cần quan tâm |
|---|---|---|
| Direct model call | Soạn thảo đơn giản, tóm tắt hoặc tạo văn bản ít rủi ro. | Kiểm soát prompt input, chất lượng response và nguy cơ lộ dữ liệu. |
| Retrieval-augmented generation (RAG) assistant | Tác vụ cần nhiều tri thức, sử dụng nội dung doanh nghiệp cập nhật. | Quản lý chất lượng retrieval, quyền truy cập, độ mới và trích dẫn nguồn. |
| Single agent with tools | Tác vụ cần hành động được phê duyệt hoặc gọi API. | Kiểm soát truy cập tool, kiểm tra input và ghi log mọi hành động. |
| Sequential workflow | Quy trình nghiệp vụ lặp lại với các bước đã biết. | Giữ workflow state bên ngoài model và thực thi yêu cầu phê duyệt. |
| Planner-executor-evaluator | Tác vụ nhiều bước mà kế hoạch phụ thuộc context. | Tách planning, action, review và bằng chứng audit. |
| Multi-agent coordination | Tác vụ phức tạp cần các vai trò chuyên môn hoặc tách biệt domain. | Định nghĩa contract, shared state, xử lý xung đột và quyền sở hữu. |

*Bảng 8.1 — Lựa chọn agentic AI application pattern phù hợp.*

Như bảng thể hiện, mỗi cấp độ tăng cả năng lực lẫn trách nhiệm kiến trúc. RAG assistant có thể đủ nếu mục tiêu là trả lời câu hỏi từ tri thức doanh nghiệp đã được phê duyệt. Sequential workflow phù hợp hơn khi quy trình có các bước đã biết và cần state transition có thể dự đoán. Chỉ dùng multi-agent coordination khi tác vụ cần vai trò chuyên môn, tách domain hoặc đánh giá song song.

Với vai trò solutions architect, hãy chọn pattern đơn giản nhất đáp ứng nhu cầu nghiệp vụ, rồi chỉ tăng quyền tự chủ khi có thể kiểm soát, giám sát và quản trị hành vi đó.

## Các câu hỏi thiết kế trước khi chọn pattern

Khi đánh giá use case agentic AI, bắt đầu bằng các câu hỏi kiến trúc:

- Hệ thống cần hỗ trợ kết quả nghiệp vụ nào?
- Agent được phép đưa ra quyết định nào?
- Agent có thể gọi những tool nào?
- Hành động nào làm thay đổi business state?
- Agent có thể truy cập dữ liệu nào?
- Cần những bằng chứng gì?
- Điều gì bắt buộc phải được con người phê duyệt?
- Chuyện gì xảy ra khi model không chắc chắn hoặc tool gặp lỗi?

Ví dụ, khi thiết kế trợ lý ngân hàng hỗ trợ xem xét hồ sơ vay, hệ thống có thể tóm tắt tài liệu và thu thập bằng chứng, nhưng không được tự phê duyệt khoản vay. Với agent vận hành IT, hệ thống có thể tự khởi động lại service ở môi trường development, nhưng phải xin phê duyệt trước khi sửa firewall rule của production. Những quyết định này định hình việc chọn pattern.

Cũng cần cân nhắc latency và chi phí. Một model call có thể phản hồi nhanh. Workflow planner-executor-evaluator có thể gọi model nhiều lần, truy xuất tài liệu, gọi tool và chạy validation check. Các lớp kiểm soát bổ sung có thể xứng đáng với công việc rủi ro cao, nhưng không cần thiết cho tác vụ đơn giản.

Sau khi hiểu các cấp độ pattern, bạn có thể áp dụng vào use case thực tế. Với yêu cầu hoàn tiền trong hỗ trợ khách hàng, single agent with tools kết hợp approval workflow thường là điểm khởi đầu phù hợp vì cần chính sách, context khách hàng, trạng thái đơn và hành động có kiểm soát. Với incident response, event-driven workflow có watchdog phù hợp hơn vì cần task state, retry an toàn, escalation và recovery. Việc chọn pattern cần dựa trên workflow nghiệp vụ và mức rủi ro. Các phần tiếp theo xem xét chi tiết những pattern này.

---
[Trước: Giới thiệu](01-gioi-thieu.md) · [Tiếp: Single-agent application patterns](03-single-agent.md)
