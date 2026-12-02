# Checklist đánh giá Well-Architected cho kiến trúc Agentic AI

[Mục lục chương](README.md) · Trang PDF 417–421, đến trước mục “Summary”.

Trước khi đưa ứng dụng Agentic AI lên production, hãy đánh giá nó như bất kỳ workload doanh nghiệp nào khác. **AWS Well-Architected Framework** có sáu trụ cột gồm vận hành xuất sắc (*operational excellence*), bảo mật (*security*), độ tin cậy (*reliability*), hiệu quả hiệu năng (*performance efficiency*), tối ưu chi phí (*cost optimization*) và tính bền vững (*sustainability*). Với Agentic AI, bạn còn cần xem xét hành vi của model, chất lượng retrieval, memory, quyền truy cập tool, phê duyệt, bằng chứng kiểm toán và lượng token sử dụng.

Một cuộc đánh giá Well-Architected cho Agentic AI cần giúp bạn trả lời những câu hỏi thực tế sau.

- Bạn có thể giải thích vì sao agent đưa ra một đề xuất không?
- Bạn có bằng chứng cho thấy agent đã dùng dữ liệu, prompt, model, policy và tool call nào không?
- Agent có thể dừng an toàn khi độ tin cậy thấp hoặc khi một tool gặp lỗi không?
- Bạn có thể kiểm soát chi phí khi agent suy luận qua nhiều bước không?
- Các team bảo mật và quản lý rủi ro có thể xác minh agent chỉ có quyền tối thiểu (**least privilege**) và không thể vượt qua các cơ chế kiểm soát của doanh nghiệp không?

Các chương sau sẽ đi sâu hơn vào những vấn đề này.

- **Hiệu quả hiệu năng và độ trễ.** Chương 9 (*Performance Considerations*) hướng dẫn tối ưu model latency, hiệu năng retrieval, kích thước context, streaming response, caching, xử lý bất đồng bộ và model routing.
- **Bảo mật, quyền riêng tư và tuân thủ.** Chương 10 (*Security Considerations*) trình bày cách bảo vệ identity, kiểm soát truy cập dữ liệu và quyền dùng tool, phòng chống prompt injection, mã hóa, ghi audit log và bảo vệ workload chịu quy định.
- **Độ tin cậy và khả năng phục hồi.** Chương 11 (*Architectural Reliability Considerations*) trình bày cách thiết kế retry, fallback, checkpointing, rollback, idempotency, khôi phục sau thảm họa, cô lập lỗi và duy trì khả năng phục hồi khi vận hành workload Agentic AI.
- **Vận hành xuất sắc và vận hành production.** Chương 12 (*Operational Excellence Considerations*) hướng dẫn giám sát agent, quản lý sự cố, đánh giá hành vi, cải tiến runbook, xử lý thay đổi model hoặc prompt và vận hành hệ thống Agentic AI theo thời gian.
- **Sử dụng token hiệu quả và tối ưu chi phí.** Chương 13 (*Cost Considerations*) hướng dẫn kiểm soát chi phí model, lượng token, kích thước context, số lần gọi tool, việc tóm tắt memory, lựa chọn model, caching và chi phí mỗi tác vụ.

Mục tiêu là xác nhận ứng dụng an toàn, đáng tin cậy, có thể quan sát, kiểm soát được chi phí và có thể hỗ trợ khi vận hành thực tế. Hãy xem agent là một thành phần trong workload được quản trị và rà soát các cơ chế kiểm soát xung quanh trước khi cho agent phục vụ người dùng thật, truy cập dữ liệu thật hoặc thực hiện hành động nghiệp vụ. Bản gốc dẫn sang mục các anti-pattern thường gặp ở đây. Trong PDF, mục đó nằm ở trang 411. [Các anti-pattern phổ biến](11-anti-patterns.md)

Khi đánh giá thiết kế ứng dụng Agentic AI, hãy xem xét toàn bộ kiến trúc doanh nghiệp. Ngoài lựa chọn model, cần đánh giá mức độ phù hợp với nghiệp vụ, kiểm soát workflow, truy cập dữ liệu, quyền dùng tool, memory, cơ chế an toàn, evaluation, vận hành, chi phí và trách nhiệm sở hữu. Qua đó, bạn có thể xác nhận agent hoạt động trong một hệ thống được quản trị với quyền truy cập tool doanh nghiệp được kiểm soát.

Hãy bắt đầu bằng việc xác định workflow có thực sự cần agent hay không. Một số tác vụ phù hợp hơn với tự động hóa theo quy tắc cố định (*deterministic automation*), tìm kiếm nội bộ, analytics hoặc workflow engine truyền thống. Agent phù hợp khi hệ thống cần diễn giải mục tiêu, xử lý context thay đổi, truy xuất bằng chứng, chọn tool phù hợp hoặc hỗ trợ các quyết định cần phán đoán.

Trước khi phê duyệt thiết kế, hãy tổ chức các nội dung đánh giá theo một cấu trúc đơn giản để các bên liên quan dễ theo dõi. Team nghiệp vụ có thể quan tâm đến giá trị và rủi ro. Team bảo mật có thể quan tâm đến quyền truy cập và audit. Team vận hành có thể quan tâm đến giám sát và xử lý sự cố. Checklist dưới đây chỉ rõ bằng chứng cần xác minh ở từng nhóm trước khi thông qua thiết kế.

| Nhóm đánh giá | Mục cần kiểm tra | Nội dung cần xác minh |
|---|---|---|
| Phù hợp nghiệp vụ | Xác nhận workflow cần agent. | Use case cần diễn giải mục tiêu, xử lý context thay đổi, xem xét bằng chứng, chọn tool hoặc hỗ trợ quyết định cần phán đoán. |
| Phù hợp nghiệp vụ | Đặt tiêu chí thành công đo được. | Thiết kế nêu rõ giá trị nghiệp vụ, chỉ số thành công, mức tăng năng suất dự kiến, cải thiện chất lượng hoặc giảm rủi ro. |
| Quyền tự chủ | Xác định agent được phép làm gì. | Kiến trúc nêu rõ hành động chỉ được đề xuất, hành động tự động, hành động cần phê duyệt và hành động bị chặn. |
| Quyền tự chủ | Thực thi giới hạn bên ngoài prompt. | Các cấp rủi ro, policy check, quy tắc dừng và approval workflow được triển khai trong service hoặc logic workflow. |
| Context | Xác minh nguồn dữ liệu đáng tin cậy. | Retrieval dùng nguồn đã phê duyệt, có metadata, kiểm soát độ mới, lọc theo quyền truy cập và tham chiếu nguồn. |
| Context | Kiểm thử chất lượng retrieval. | Thiết kế có retrieval evaluation, kiểm thử theo kịch bản và kiểm tra context lỗi thời, thiếu hoặc mâu thuẫn. |
| Memory | Phân loại memory theo mục đích. | Session state, long-term memory, bản tóm tắt và bản ghi chính thức được phân biệt rõ. |
| Memory | Áp dụng quy tắc lưu giữ và xóa. | Memory nhạy cảm hoặc tạm thời có quy định về thời hạn lưu giữ, kiểm soát truy cập, mã hóa, rà soát và xóa. |
| Tool | Kiểm soát mọi tool call. | Mỗi tool có người phụ trách, schema, mô hình phân quyền, quy tắc kiểm tra hợp lệ, rate limit, cơ chế xử lý lỗi và audit log. |
| Tool | Phân loại rủi ro của tool. | Phân biệt hành động chỉ đọc, có thể đảo ngược, không thể đảo ngược, liên quan tài chính, chịu quy định hoặc ảnh hưởng đến khách hàng. |
| An toàn | Bổ sung cơ chế an toàn và phục hồi. | Định nghĩa guardrail, watchdog, checkpoint, rollback, fallback và đường chuyển cấp (*escalation*). |
| An toàn | Yêu cầu phê duyệt với hành động rủi ro cao. | Hồ sơ phê duyệt của con người có bằng chứng, danh tính người duyệt, dấu thời gian, quyết định và hành động cuối cùng đã thực hiện. |
| Vận hành | Giám sát hành vi trên production. | Có thể theo dõi dashboard, trace, log, model call, kết quả retrieval, tool call, chi phí, latency và vi phạm policy. |
| Vận hành | Quản lý vòng đời và trách nhiệm sở hữu. | Agent có người phụ trách, bộ kiểm thử evaluation, quy trình phát hành, runbook xử lý sự cố, ngân sách và kế hoạch ngừng sử dụng. |

*Bảng 8.4 — Checklist đánh giá kiến trúc Agentic AI.*

Bảng 8.4 bao quát toàn bộ hệ thống. Checklist xem xét vì sao use case cần agent, quyền tự chủ được giới hạn thế nào, context nào đáng tin cậy, memory được quản trị ra sao, tool nào được phép gọi, cách ngăn hành vi không an toàn và cách vận hành hệ thống. Cấu trúc này giúp các team sản phẩm, kỹ thuật, bảo mật, quản lý rủi ro, tuân thủ và vận hành dùng chung tiêu chí khi đánh giá.

Với workload chạy trên AWS, **AWS Well-Architected Agentic AI Lens** cung cấp cách đánh giá có cấu trúc. Tài liệu mở rộng sáu trụ cột Well-Architected cho các hệ thống agentic, bao gồm phạm vi hoạt động của agent, quyền truy cập tool, memory, orchestration, giám sát của con người, độ tin cậy và chi phí. Hãy đánh giá lại khi agent có thêm tool hoặc được trao quyền tự chủ cao hơn. [AWS Well-Architected Agentic AI Lens](https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/agentic-ai-lens.html)

---

[Phần trước — Kết hợp các pattern](12-putting-patterns-together.md) · [Mục lục chương](README.md) · [Phần tiếp theo — Tổng kết](14-tong-ket.md)
