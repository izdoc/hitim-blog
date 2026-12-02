# Các pattern điều phối agentic workflow

[Mục lục chương](README.md) · Nguồn: trang PDF 379–384, từ “Agentic workflow orchestration patterns” đến trước “Multi-agent coordination patterns”.

**Workflow orchestration pattern** hữu ích khi hành vi của agent phải nằm trong một quy trình nghiệp vụ đã xác định. Trong nhiều hệ thống doanh nghiệp, model cần hỗ trợ hoàn thành những bước cụ thể trong quy trình được quản trị, thay vì tự nghĩ ra workflow. **Workflow engine** chịu trách nhiệm quản lý state, thứ tự thực hiện, retry, approval, compensation và escalation. Agent hỗ trợ phân tích, retrieval, soạn thảo, lập kế hoạch và ra quyết định.

Nên dùng workflow orchestration khi quy trình có business rule, bước bàn giao, phê duyệt hoặc yêu cầu phục hồi. Các trường hợp phổ biến gồm yêu cầu quyền truy cập, xử lý yêu cầu bồi thường, mua sắm, chuyển cấp hỗ trợ khách hàng và ứng phó sự cố. Hình sau mô tả workflow incident response: agent hỗ trợ điều tra và đề xuất; workflow kiểm soát việc thực thi và governance.

![Hình 8.3 — Workflow orchestration cho incident response](hinh/8-3.jpeg)

*Hình 8.3 — Workflow orchestration pattern for incident response.*

| Nhãn trong hình | Tiếng Việt |
|---|---|
| Incident event — Monitoring alert or failed service | Event sự cố — cảnh báo giám sát hoặc service gặp lỗi |
| Workflow control — AWS Step Functions | Điều khiển workflow — AWS Step Functions |
| Planner and evaluator — Amazon Bedrock AgentCore | Thành phần lập kế hoạch và đánh giá — Amazon Bedrock AgentCore |
| Foundation model — Amazon Bedrock | Mô hình nền tảng — Amazon Bedrock |
| Evidence retrieval — CloudWatch logs and OpenSearch | Truy xuất bằng chứng — log CloudWatch và OpenSearch |
| Execution tools — AWS Lambda runbook actions | Tool thực thi — các hành động runbook bằng AWS Lambda |
| Human approval — SNS notification for risky action | Phê duyệt của con người — thông báo SNS cho hành động có rủi ro |
| Task ledger — Amazon DynamoDB | Sổ theo dõi tác vụ — Amazon DynamoDB |
| Audit and monitor — CloudTrail and CloudWatch | Kiểm toán và giám sát — CloudTrail và CloudWatch |
| start incident / orchestrate / reason / retrieve | bắt đầu xử lý sự cố / điều phối / suy luận / truy xuất |
| approved step / approval if required | bước đã được phê duyệt / phê duyệt nếu cần |
| update plan / state history / logs and outcome | cập nhật kế hoạch / lịch sử trạng thái / log và kết quả |

Hình 8.3 bắt đầu bằng incident event, như monitoring alert hoặc tín hiệu service gặp lỗi. **Amazon EventBridge** có thể chuyển event đến **AWS Step Functions**, nơi quản lý workflow state và orchestration. Planner và evaluator dùng **Amazon Bedrock AgentCore** để xác định cần bằng chứng nào, còn **Amazon Bedrock** cung cấp quyền truy cập model. Hệ thống truy xuất log, metric và bằng chứng liên quan từ các dịch vụ như **Amazon CloudWatch** và **Amazon OpenSearch Service**.

**Amazon DynamoDB** lưu **task ledger**, gồm các bước điều tra, giả định, bằng chứng, trạng thái hiện tại và hành động tiếp theo. Các bước khắc phục đã được phê duyệt được thực hiện qua AWS Lambda runbook action. Nếu hành động có rủi ro, **Amazon Simple Notification Service (Amazon SNS)** có thể thông báo cho người phê duyệt trước khi thực thi. CloudWatch thu thập operational telemetry, CloudTrail ghi hoạt động AWS API được hỗ trợ, còn workflow ghi quyết định, phê duyệt và kết quả vào application audit record.

Kiến trúc này giữ model trong workflow có kiểm soát. Agent hỗ trợ điều tra và đề xuất; workflow quyết định khi nào đi tiếp, retry, tạm dừng, escalation hoặc dừng hẳn. Thiết kế có hành vi dễ dự đoán hơn agent chỉ dựa vào prompt, đặc biệt khi workflow tác động production hoặc service ảnh hưởng khách hàng.

## Sequential workflow pattern

**Sequential workflow** được dùng khi các bước đã biết trước. Agent có thể hỗ trợ từng bước, còn workflow quyết định thứ tự. Pattern phổ biến trong quy trình chịu quy định hoặc lặp lại, như onboarding, xử lý yêu cầu bồi thường, yêu cầu quyền truy cập, mua sắm và xử lý sự cố.

Ví dụ, yêu cầu quyền truy cập của nhân viên có thể theo trình tự cố định: ghi nhận chi tiết yêu cầu, xác minh identity, kiểm tra policy, chuyển manager phê duyệt, tạo access ticket, thông báo cho người dùng và ghi log kết quả. Agent có thể tóm tắt yêu cầu, xác định thông tin còn thiếu và soạn nội dung trình duyệt, nhưng workflow engine cần kiểm soát state transition.

Pattern cải thiện reliability và auditability, đồng thời giảm nguy cơ agent bỏ qua bước bắt buộc. Đánh đổi là tính linh hoạt. Nếu quy trình thay đổi nhiều giữa các trường hợp, có thể cần routing, planning hoặc dynamic task management.

## Request routing pattern

**Routing and handoff pattern** chuyển tác vụ đến đúng specialist, workflow hoặc người xử lý. Router có thể phân loại request, phát hiện rủi ro, xác định domain và chọn hướng tiếp theo. Handoff quan trọng khi một agent không nên xử lý mọi domain hoặc quyết định.

Ví dụ, yêu cầu hỗ trợ khách hàng bắt đầu từ một intake agent. Nếu vấn đề liên quan thanh toán hóa đơn, workflow chuyển đến billing tool hoặc billing agent. Nếu có tín hiệu gian lận, nó chuyển sang risk review workflow. Nếu khách yêu cầu ngoại lệ, request được chuyển đến human supervisor.

Cần định nghĩa **handoff contract** rõ ràng. Agent hoặc workflow tiếp nhận phải biết mục tiêu, context, bằng chứng, state hiện tại và các câu hỏi chưa giải quyết. Bàn giao kém khiến người dùng phải trả lời lặp lại và các quyết định thiếu nhất quán.

## Parallel review pattern

**Parallel fan-out pattern** gửi cùng tác vụ hoặc bằng chứng đến nhiều reviewer đồng thời. Mỗi reviewer tập trung vào mối quan tâm riêng như chi phí, bảo mật, độ tin cậy, tuân thủ hoặc tác động đến khách hàng. Sau đó kết hợp kết quả thành đề xuất cuối cùng.

Ví dụ, trước khi công ty SaaS triển khai thay đổi lớn lên production, một agent đánh giá reliability risk, một agent xem xét tác động bảo mật, một agent xem nội dung truyền thông khách hàng và một agent kiểm tra mức sẵn sàng rollback. Cách này nhanh hơn đánh giá tuần tự và giúp release manager có góc nhìn rộng hơn.

Ở ví dụ khác, khi ngân hàng thấy số giao dịch thẻ thất bại tăng, các agent có thể độc lập xem payment log, service metric, khiếu nại khách hàng và thay đổi cấu hình gần đây. Coordinating agent kết hợp phát hiện của chúng cho operations team. Do các lượt đánh giá không phụ thuộc nhau, chạy song song có thể rút ngắn điều tra và mở rộng góc nhìn.

Rủi ro chính là đề xuất thiếu nhất quán. Cần bước merge hoặc evaluation để so sánh bằng chứng, xử lý bất đồng và chuyển xung đột chưa giải quyết đến người chịu trách nhiệm. Làm song song chỉ tăng tốc khi hệ thống tổng hợp kết quả rõ ràng.

## Evaluator-optimizer pattern

**Evaluator-optimizer** dùng một thành phần tạo output và thành phần khác đánh giá hoặc cải thiện output đó. Đôi khi pattern được gọi là **maker-checker**. Nó hữu ích khi chất lượng quan trọng và output có thể cải thiện qua đánh giá.

Ví dụ, trợ lý y tế soạn bản tóm tắt phối hợp chăm sóc. Evaluator kiểm tra bản tóm tắt có đủ thông tin bắt buộc, tránh nhận định lâm sàng không có căn cứ và loại bỏ dữ liệu nhạy cảm không cần thiết. Nếu phát hiện vấn đề, workflow gửi bản nháp về chỉnh sửa hoặc chuyển sang human review.

Pattern không được trở thành vòng lặp vô tận. Cần tiêu chí đánh giá, số lần sửa tối đa và quy tắc escalation. Cũng nên dùng **deterministic check** khi có thể. Evaluator dựa trên model hữu ích nhưng không thay thế policy rule, schema validation hoặc human review cho công việc rủi ro cao.

## Task ledger pattern

**Dynamic task ledger** duy trì danh sách có cấu trúc về tác vụ, giả định, bằng chứng, trạng thái và câu hỏi còn mở. Agent hoặc coordinator cập nhật ledger khi có thông tin mới. Pattern hữu ích khi chưa thể biết toàn bộ kế hoạch ngay từ đầu.

Ví dụ, trong sự cố lớn, cảnh báo ban đầu có thể chưa cho biết root cause. Task ledger theo dõi các bước điều tra, người phụ trách, bằng chứng, giả thuyết, kiểm tra đã hoàn tất và hành động tiếp theo. Khi telemetry mới đến, kế hoạch thay đổi. Ledger giúp cuộc điều tra được tổ chức rõ ràng.

Cần lưu ledger bên ngoài model. Nhờ vậy, con người thấy được kế hoạch và có thể khôi phục khi gặp lỗi. Ledger cũng giúp watchdog phát hiện tác vụ bị đình trệ, hành động lặp lại và phê duyệt còn thiếu.

## Planner-executor-evaluator pattern

**Planner-executor-evaluator** tổ chức workflow agentic AI phức tạp. Dùng khi không thể hoàn thành tác vụ an toàn chỉ bằng một model response hoặc tool call, đặc biệt khi hệ thống phải lập kế hoạch, thực hiện hành động được chấp thuận, kiểm tra bằng chứng và quyết định có cần human approval hay không.

**Planner** chia mục tiêu nghiệp vụ thành các bước. **Executor** thực hiện hành động hoặc tool call được chấp thuận. **Evaluator** kiểm tra kế hoạch, bằng chứng và output có đầy đủ, chính xác, phù hợp policy hay không. Phân tách này tăng khả năng kiểm soát vì một thành phần không đồng thời lập kế hoạch, hành động và tự phê duyệt kết quả của mình. Hình sau minh họa triển khai trên AWS.

![Hình 8.4 — Planner-executor-evaluator pattern](hinh/8-4.jpeg)

*Hình 8.4 — Planner-executor-evaluator pattern.*

| Nhãn trong hình | Tiếng Việt |
|---|---|
| Business goal — Incident, refund, or approval request | Mục tiêu nghiệp vụ — sự cố, hoàn tiền hoặc yêu cầu phê duyệt |
| Workflow control — AWS Step Functions | Điều khiển workflow — AWS Step Functions |
| Planner — Breaks goal into steps | Thành phần lập kế hoạch — chia mục tiêu thành các bước |
| Plan and task state — Amazon DynamoDB ledger | Kế hoạch và trạng thái tác vụ — ledger trên Amazon DynamoDB |
| Executor — Runs approved tool calls | Thành phần thực thi — chạy tool call đã được chấp thuận |
| Tools and evidence — APIs, logs, docs, systems | Tool và bằng chứng — API, log, tài liệu, hệ thống |
| Evaluator — Checks plan, evidence, and risk | Thành phần đánh giá — kiểm tra kế hoạch, bằng chứng và rủi ro |
| Human approval — Required for high-risk action | Phê duyệt của con người — bắt buộc với hành động rủi ro cao |
| Audit and monitor — CloudTrail and CloudWatch | Kiểm toán và giám sát — CloudTrail và CloudWatch |
| start / plan / store plan / approved steps | bắt đầu / lập kế hoạch / lưu kế hoạch / các bước đã được phê duyệt |
| call tools / results and evidence / escalate if needed | gọi tool / kết quả và bằng chứng / chuyển cấp nếu cần |
| tool log / state history | log tool / lịch sử trạng thái |

Hình 8.4 ánh xạ mục tiêu như sự cố, yêu cầu hoàn tiền hoặc yêu cầu phê duyệt thành các giai đoạn planning, execution và evaluation riêng. **AWS Step Functions** quản lý workflow control và giữ process state bên ngoài model. Planner dùng **Amazon Bedrock AgentCore** chia mục tiêu thành các bước rồi lưu kế hoạch trong task ledger như **Amazon DynamoDB**. Executor thực hiện tool call đã được chấp thuận qua dịch vụ như **AWS Lambda**. Tầng tool và bằng chứng có thể gồm API, log, tài liệu hoặc hệ thống doanh nghiệp.

Evaluator kiểm tra tool result, bằng chứng và mức rủi ro theo tiêu chí đã xác định. Hành động rủi ro cao được đưa qua human approval. CloudWatch thu thập operational telemetry; CloudTrail ghi hoạt động AWS API được hỗ trợ; application audit record lưu lịch sử state, bằng chứng, quyết định, tool result và approval.

Ví dụ trong incident response, planner có thể xác định cần xem log, kiểm tra deployment gần đây, xem service health và truy xuất runbook. Executor thực hiện những tool call được chấp thuận này. Evaluator kiểm tra biện pháp khắc phục có bằng chứng hỗ trợ và hành động có cần approval hay không. Nếu đề xuất khởi động lại service ngoài production, workflow có thể cho phép tự động. Nếu đề xuất thay đổi cấu hình production, workflow cần chuyển đến người phê duyệt.

Pattern kết hợp suy luận có tính xác suất của model với workflow control mang tính xác định. Model hỗ trợ phân tích mục tiêu và bằng chứng; workflow kiểm soát trình tự, approval, retry và audit.

Nên dùng khi tác vụ nhiều bước, hành động ảnh hưởng business state hoặc hệ thống phải tạo bằng chứng để review. Tránh dùng cho use case đơn giản vì nó tăng latency, chi phí và độ phức tạp triển khai. RAG assistant đơn giản hoặc bộ tool cho một agent có thể đủ khi công việc ít rủi ro và dễ xác minh.

---
[Trước: Single-agent patterns](03-single-agent.md) · [Mục lục chương](README.md)

[Tiếp: Multi-agent coordination patterns](05-multi-agent.md), trang PDF 384.
