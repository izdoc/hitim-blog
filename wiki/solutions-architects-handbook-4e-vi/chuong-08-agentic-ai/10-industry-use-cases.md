# Ứng dụng kiến trúc Agentic AI theo từng ngành

[Mục lục chương](README.md) · Trang PDF 407–410.

Sau khi nắm được các pattern kiến trúc Agentic AI chính, bạn có thể áp dụng chúng vào các use case thực tế. Cùng một nền tảng có thể phục vụ hỗ trợ khách hàng, ngân hàng, y tế, bán lẻ, sản xuất và vận hành doanh nghiệp. Mỗi use case cần cơ chế kiểm soát riêng. Có nơi cần phản hồi nhanh hơn, có nơi cần bằng chứng chắc chắn hơn và quy trình phê duyệt. Những nơi khác cần xử lý tại chỗ, khả năng kiểm toán hoặc kiểm soát chặt quyền truy cập dữ liệu.

Khi thiết kế giải pháp, hãy bắt đầu bằng câu hỏi “Kiến trúc này cần cải thiện quyết định hay quy trình nghiệp vụ nào?”. Khi đã hiểu workflow, bạn có thể xác định giải pháp cần retrieval, quyền truy cập tool, workflow orchestration, memory, human approval, multi-agent coordination hay edge deployment. Nhờ vậy, việc xây dựng agent phục vụ giá trị nghiệp vụ và xuất phát từ nhu cầu thực tế.

## Hỗ trợ khách hàng

Hỗ trợ khách hàng là điểm khởi đầu thực tế vì dễ xác định ranh giới giữa trả lời và hành động. Agent có thể truy xuất tài liệu sản phẩm, tóm tắt lịch sử hồ sơ, kiểm tra trạng thái đơn hàng hoặc tài khoản và soạn phản hồi. Các hành động làm thay đổi đơn hàng, tài khoản hoặc khoản thanh toán cần được kiểm soát chặt hơn.

Trong workflow thương mại điện tử, agent có thể kiểm tra trạng thái đơn hàng, sự kiện giao hàng, chính sách đổi trả, hạng khách hàng và dấu hiệu gian lận. Agent có thể xử lý yêu cầu cung cấp thông tin, như giải thích tình trạng giao hàng hoặc điều kiện trả hàng. Phê duyệt hoàn tiền, ngoại lệ liên quan đến gian lận và khiếu nại có giá trị lớn cần chuyển cho người giám sát. Thiết kế phù hợp là một **retrieval-grounded agent** hoạt động qua **tool gateway**, có **evaluator** và cơ chế **human-in-the-loop (HITL)** để xử lý ngoại lệ.

## IT doanh nghiệp và Site Reliability Engineering (SRE)

Trong IT doanh nghiệp và **Site Reliability Engineering (SRE)**, tốc độ rất quan trọng, nhưng phản ứng tự động cũng có thể làm sự cố nghiêm trọng hơn. Agent có thể giúp phân loại cảnh báo (triage), xem log, truy xuất runbook, rà soát các lần triển khai gần đây và đề xuất biện pháp giảm tác động. Workflow vẫn giữ quyền kiểm soát vận hành.

Khi có cảnh báo trên production, SRE agent có thể thu thập telemetry, đối chiếu với hoạt động triển khai gần đây, lấy runbook đã phê duyệt và chuẩn bị phương án xử lý. Trong môi trường ít rủi ro hơn, agent có thể thực hiện các hành động đã phê duyệt, như thu thập dữ liệu chẩn đoán hoặc khởi động lại một dịch vụ không trọng yếu. Biện pháp khắc phục trên production cần được người chỉ huy xử lý sự cố (**incident commander**) hoặc kỹ sư trực (**on-call engineer**) phê duyệt. Vì vậy, kiến trúc cần workflow orchestration, task ledger, watchdog, checkpoint, kế hoạch rollback và bằng chứng kiểm toán đầy đủ.

## Ngân hàng và dịch vụ tài chính

Ngân hàng và dịch vụ tài chính cần governance chặt chẽ vì đề xuất của agent có thể ảnh hưởng đến khách hàng, luồng tiền, quyết định tín dụng và nghĩa vụ tuân thủ quy định. Trong ngành này, agent thường hữu ích hơn với vai trò hỗ trợ ra quyết định so với việc tự quyết hoàn toàn.

Trợ lý thẩm định khoản vay có thể tóm tắt chứng từ thu nhập, phát hiện bằng chứng còn thiếu, đối chiếu hồ sơ với chính sách cho vay và chuẩn bị đề xuất cho cán bộ tín dụng. Agent điều tra gian lận có thể thu thập lịch sử giao dịch, tín hiệu hành vi khách hàng, thông tin thiết bị và quy tắc chính sách, rồi trình bày bằng chứng để xem xét. Quyết định cuối cùng vẫn thuộc trách nhiệm của con người hoặc workflow nghiệp vụ đã được phê duyệt. Hệ thống hỗ trợ quyết định bằng suy luận dựa trên thông tin truy xuất (**retrieval-grounded reasoning**), policy checks, evaluation, approval và audit logging.

## Vận hành y tế

Use case trong y tế cần tính đến quyền riêng tư của bệnh nhân, an toàn và bằng chứng. Agentic AI có thể hỗ trợ nhân viên lâm sàng, điều phối viên chăm sóc và đội ngũ hành chính. Các quyết định lâm sàng cần có căn cứ, và dữ liệu bệnh nhân chỉ nên được tiết lộ khi cần thiết.

Trợ lý xin phê duyệt trước (**prior authorization**) có thể tóm tắt ghi chú lâm sàng, truy xuất tiêu chí của bên chi trả, xác định giấy tờ còn thiếu và chuẩn bị bộ hồ sơ yêu cầu. Điều phối viên chăm sóc hoặc nhân viên lâm sàng có thể xem xét đề xuất trước khi nộp. Identity, access control, data minimization, tham chiếu bằng chứng và human review tạo thành các lớp kiểm soát thiết yếu cho retrieval, shared memory, evaluation và guardrails.

## Bán lẻ và chuỗi cung ứng

Quyết định trong bán lẻ và chuỗi cung ứng phụ thuộc vào biến động nhu cầu, tồn kho, giới hạn của nhà cung cấp và các ngoại lệ trong logistics. Khi điều kiện tồn kho, chi phí hoặc giao hàng thay đổi, cần xác định rõ agent được phép tự động đưa ra những cam kết nào.

Khi nhu cầu một sản phẩm tăng đột biến, agent có thể kiểm tra mức tồn kho, lead time của nhà cung cấp, lịch khuyến mãi, sức chứa kho và các giới hạn khi thực hiện đơn hàng (**fulfillment constraints**). Agent có thể đề xuất bổ sung hàng, điều chuyển tồn kho hoặc liên hệ lại với nhà cung cấp. Đơn đặt mua giá trị cao và hành động ảnh hưởng đến cam kết với khách hàng cần phê duyệt. Event-driven workflow, tool có kiểm soát, retrieval và state management giúp thực thi ranh giới này.

## Sản xuất

Use case trong sản xuất thường cần context tại chỗ, latency thấp và độ tin cậy vận hành cao. Agent có thể hỗ trợ kiểm tra chất lượng, lập kế hoạch bảo trì, quản lý phụ tùng và xử lý sự cố tại xưởng. Trong một số trường hợp, agent cần chạy gần máy móc hoặc hệ thống cục bộ vì kết nối mạng hoặc latency ảnh hưởng đến công việc.

Edge agent có thể phát hiện bất thường ở thiết bị, truy xuất lịch sử bảo trì, so sánh tín hiệu với những dạng lỗi đã biết và đề xuất các bước kiểm tra. Cloud workflow sau đó có thể điều phối việc mua phụ tùng, lên lịch bảo trì và xin phê duyệt của người giám sát. Kiến trúc cần quy định hành động nào có thể thực hiện tại chỗ, hành động nào cần kết nối cloud và hành động nào cần con người xem xét. Checkpoint giúp lưu lại tiến độ khi quy trình chuyển giữa các môi trường và bước phê duyệt này.

Các ngành có thể dùng chung nền tảng và chuẩn hóa identity, model access, retrieval, memory, tool governance, workflow control, observability, evaluation và audit. Mỗi domain cần tự xác định nguồn dữ liệu, policy, ngưỡng phê duyệt và cách đo thành công.

Tùy use case, agent cần biết những thông tin khác nhau và được phép thực hiện những việc khác nhau. Bảng 8.2 nối từng workflow với vai trò của agent, các cơ chế kiểm soát kiến trúc và những quyết định cần con người xem xét.

| Use case | Agent làm gì | Trọng tâm kiến trúc | Human review |
|---|---|---|---|
| Hỗ trợ khách hàng | Trả lời câu hỏi về đơn hàng và đổi trả. Xử lý các tác vụ thông thường qua tool đã phê duyệt. | Retrieval, kiểm soát tool và lịch sử hồ sơ. | Yêu cầu trả hàng bất thường, dấu hiệu gian lận hoặc ngoại lệ có giá trị lớn. |
| IT doanh nghiệp và SRE | Phân loại cảnh báo, kiểm tra các lần triển khai, lấy runbook và thu thập dữ liệu chẩn đoán. | Event-driven workflow, checkpoint, watchdog và audit record. | Các thay đổi có tác động đáng kể đến production. |
| Ngân hàng và dịch vụ tài chính | Tổng hợp bằng chứng và đề xuất để thẩm định khoản vay hoặc xem xét gian lận. | Policy checks, theo dõi bằng chứng và kiểm soát truy cập dữ liệu. | Quyết định tuân theo quy trình xem xét có người chịu trách nhiệm của ngân hàng. |
| Vận hành y tế | Chuẩn bị yêu cầu prior authorization và xác định giấy tờ còn thiếu. | Truy cập dữ liệu bệnh nhân, data minimization và tham chiếu bằng chứng. | Quyết định lâm sàng hoặc quyết định theo chính sách cần nhân viên có thẩm quyền. |
| Bán lẻ và chuỗi cung ứng | Đề xuất bổ sung hàng hoặc điều chuyển tồn kho khi nhu cầu thay đổi. | Dữ liệu tồn kho hiện tại, workflow state và tool đã phê duyệt. | Khoản mua giá trị cao hoặc thay đổi cam kết với khách hàng. |
| Sản xuất | Phát hiện bất thường ở thiết bị và điều phối công việc bảo trì. | Edge processing, điều phối qua cloud và cơ chế kiểm soát an toàn. | Các hành động thuộc phạm vi quy trình an toàn của nhà máy. |

*Bảng 8.2 — Các use case Agentic AI theo ngành.*

Có thể dùng chung nền tảng, nhưng mỗi domain phải xác định quyền truy cập dữ liệu, hành động được phép và ngưỡng phê duyệt riêng. Hãy bắt đầu từ workflow nghiệp vụ rồi chọn retrieval, tool, orchestration và các bước xem xét cần thiết.

---

[Phần trước — Deployment và platform](09-deployment-platform.md) · [Mục lục chương](README.md)

[Tiếp — Các anti-pattern phổ biến trong kiến trúc Agentic AI](11-anti-patterns.md), trang PDF 411.
