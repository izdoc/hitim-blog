# Các pattern ứng dụng single-agent

[Mục lục chương](README.md) · Nguồn: trang PDF 376–379, đến trước “Agentic workflow orchestration patterns”.

**Single-agent pattern** thường là điểm khởi đầu tốt nhất cho use case agentic AI trong doanh nghiệp. Trong thiết kế này, một agent chịu trách nhiệm về mục tiêu của người dùng, truy xuất context cần thiết, gọi tool đã được chấp thuận và trả response hoặc đề xuất. Kiến trúc phía sau vẫn cần identity, retrieval, memory, policy check, kiểm soát tool, observability và audit logging bao quanh agent.

Nên chọn single-agent khi một agent có thể chịu trách nhiệm rõ ràng cho tác vụ. Ví dụ, customer support agent trả lời câu hỏi sản phẩm, kiểm tra trạng thái đơn, truy xuất chính sách trả hàng và chuẩn bị yêu cầu hoàn tiền. IT support agent hướng dẫn troubleshooting thông thường và bắt đầu workflow yêu cầu quyền truy cập. Nếu tác vụ cần nhiều domain chuyên môn, đánh giá song song hoặc ủy nhiệm phức tạp, có thể chuyển sang workflow orchestration hoặc multi-agent coordination.

Kiến trúc single-agent hữu ích khi agent có thể xử lý mục tiêu từ tiếp nhận đến trả lời, đồng thời sử dụng các service được kiểm soát xung quanh. Hình sau mô tả trợ lý hỗ trợ khách hàng sử dụng AWS để xử lý yêu cầu hoàn tiền hoặc đổi hàng.

![Hình 8.2 — Trợ lý hỗ trợ khách hàng single-agent](hinh/8-2.jpeg)

*Hình 8.2 — Single-agent customer support assistant.*

| Nhãn trong hình | Tiếng Việt |
|---|---|
| Customer request — Refund or replacement case | Yêu cầu khách hàng — trường hợp hoàn tiền hoặc đổi hàng |
| Experience and API — Amazon Connect or API Gateway | Trải nghiệm và API — Amazon Connect hoặc API Gateway |
| Single agent runtime — Amazon Bedrock AgentCore | Môi trường thực thi một agent — Amazon Bedrock AgentCore |
| Foundation model — Amazon Bedrock | Mô hình nền tảng — Amazon Bedrock |
| Policy retrieval — OpenSearch Service and S3 | Truy xuất chính sách — OpenSearch Service và S3 |
| Case state — Amazon DynamoDB | Trạng thái hồ sơ xử lý — Amazon DynamoDB |
| Tool gateway — API Gateway and Lambda | Cổng truy cập tool — API Gateway và Lambda |
| Human approval — Supervisor review for high risk | Phê duyệt của con người — cấp giám sát xem xét khi rủi ro cao |
| Monitor and audit — CloudWatch and CloudTrail | Giám sát và kiểm toán — CloudWatch và CloudTrail |
| submit request / route goal / invoke / retrieve | gửi yêu cầu / chuyển mục tiêu / gọi / truy xuất |
| validated action / approval if high risk | hành động đã được kiểm tra / phê duyệt nếu rủi ro cao |
| store state / case audit / logs and metrics | lưu trạng thái / kiểm toán hồ sơ / log và metric |

Hình 8.2 theo dõi request từ experience layer như **Amazon Connect** hoặc application API đến single-agent runtime dùng **Amazon Bedrock AgentCore**. Agent dùng **Amazon Bedrock** cho model reasoning, truy xuất chính sách trả hàng và tri thức hỗ trợ từ **Amazon OpenSearch Service** cùng **Amazon S3**, lưu case state trong **Amazon DynamoDB**, gọi tool được chấp thuận qua gateway xây bằng **Amazon API Gateway** và **AWS Lambda**.

Hành động ít rủi ro như kiểm tra trạng thái đơn hoặc lấy thông tin giao hàng có thể tiếp tục tự động. Hành động rủi ro cao, như hoàn số tiền lớn hoặc xử lý ngoại lệ chính sách, được chuyển đến người đánh giá. **Amazon CloudWatch** có thể thu thập application telemetry; **AWS CloudTrail** ghi hoạt động AWS API được hỗ trợ. Workflow cũng cần bản ghi cấp ứng dụng về bằng chứng, phê duyệt, tool call và kết quả.

## Tool-using agent pattern

**Single-agent-with-tools pattern** cho phép một agent gọi tool đã được chấp thuận để hoàn thành tác vụ. Agent có thể truy xuất thông tin, kiểm tra trạng thái, tạo ticket, gửi thông báo hoặc cập nhật bản ghi. Quyết định kiến trúc quan trọng là tool phải là năng lực được quản trị, cung cấp qua tool gateway hoặc API được phê duyệt; quyền truy cập không được tùy ý, không giới hạn.

Ví dụ, support agent thương mại điện tử kiểm tra trạng thái đơn, truy xuất chính sách trả hàng, xem tracking giao hàng và tạo yêu cầu hoàn tiền. Agent xử lý được nhiều tình huống thường gặp, nhưng kiến trúc cần phân loại tool theo rủi ro. Đọc trạng thái đơn là ít rủi ro. Hoàn tiền làm thay đổi business state. Cập nhật fraud flag có thể có rủi ro cao. Mỗi hành động cần cơ chế kiểm soát khác nhau.

Pattern hữu ích khi muốn chuyển từ trả lời sang thực hiện hành động, đồng thời cũng tăng rủi ro. Cần kiểm tra tool input, thực thi least privilege, ghi log mọi lời gọi và đưa hành động rủi ro cao qua approval. Cũng cần error handling rõ ràng khi tool không sẵn sàng hoặc trả dữ liệu mâu thuẫn.

## Reasoning-and-acting loop

**Reasoning-and-acting (ReAct)** tổ chức vòng lặp: agent xác định bước tiếp theo, gọi tool hoặc retrieval service để hành động, quan sát kết quả rồi quyết định tiếp. Trong kiến trúc production, không công khai private model reasoning vì nó có thể chứa context nhạy cảm hoặc kết luận trung gian chưa được xác minh, và bản thân nó không thể hiện hệ thống thực sự đã làm gì. Thay vào đó, lưu bản tóm tắt quyết định ngắn gọn, hành động đã thực hiện, kết quả quan sát và bằng chứng được sử dụng.

Ví dụ, IT support agent nhận thấy người dùng không truy cập được ứng dụng. Nó truy xuất access policy, kiểm tra group membership, gọi identity system và thấy người dùng thiếu role cần thiết. Sau đó nó đề xuất workflow yêu cầu quyền truy cập. Nếu cần manager approval, agent khởi tạo workflow thay vì cấp quyền trực tiếp.

Pattern này phù hợp khi bước tiếp theo phụ thuộc kết quả tool. Rủi ro là vòng lặp chạy quá lâu hoặc gọi tool không cần thiết. Hãy đặt loop limit, cost budget, retry rule và stop condition. Nếu không tiến triển, agent cần hỏi làm rõ hoặc escalation.

## Retrieval-grounded agent pattern

**Retrieval-grounded agent** sử dụng tri thức doanh nghiệp làm nguồn căn cứ chính. Trước khi trả lời, agent truy xuất tài liệu, chính sách, runbook, ticket, hồ sơ hoặc dữ liệu có cấu trúc đã được phê duyệt. Pattern quan trọng khi câu trả lời phải cập nhật, cụ thể và có đủ cơ sở để giải trình.

Ví dụ, support agent cho sản phẩm SaaS có thể truy xuất tài liệu sản phẩm, cấu hình tenant của khách hàng, thông báo incident và support policy. Nếu tài liệu sản phẩm thay đổi hôm qua, agent phải dùng tài liệu hiện hành thay vì chỉ dựa vào kiến thức model. Response cần có đủ bằng chứng để kỹ sư hỗ trợ hoặc khách hàng có thể tin cậy.

Cần thiết kế retrieval thành một năng lực kiến trúc riêng. Retrieval tốt phụ thuộc indexing, metadata, chất lượng tài liệu, chunking, ranking, độ mới, permission filtering và evaluation. Retrieval yếu vẫn có thể dẫn đến câu trả lời sai dù model mạnh.

---
[Trước: Lựa chọn pattern](02-lua-chon-pattern.md) · [Mục lục chương](README.md)

[Tiếp: Agentic workflow orchestration patterns](04-workflow-orchestration.md), trang PDF 379.
