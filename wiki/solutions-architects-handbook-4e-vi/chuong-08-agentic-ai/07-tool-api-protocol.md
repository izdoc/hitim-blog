# Tích hợp tool, API và agent protocol

[Mục lục chương](README.md) · Nguồn: trang PDF 393–396, từ “Tool, API, and agent protocol integration” đến trước “Safety, governance, and reliability controls”.

Các pattern tích hợp **tool, API và protocol** xác định cách agent tương tác với hệ thống doanh nghiệp, agent khác và event-driven workflow. Đây là nơi agentic AI bắt đầu tham gia hoạt động thực tế. Model response có thể cung cấp thông tin cho người dùng, nhưng quyền truy cập tool và giao tiếp agent-to-agent có thể kích hoạt hoạt động nghiệp vụ. Khi agent có thể gọi hệ thống, giao việc hoặc publish event, kiến trúc cần cơ chế kiểm soát rõ ràng về identity, authorization, validation, auditing và recovery.

Hai open protocol liên quan đến các tích hợp này là **Model Context Protocol (MCP)** và **Agent2Agent (A2A)**. MCP chuẩn hóa cách ứng dụng AI kết nối với tool và contextual data. A2A hỗ trợ giao tiếp và phối hợp tác vụ giữa các agent độc lập. Cả hai có thể kết hợp với event-driven architecture để xử lý tool result, agent response, approval và công việc downstream qua contract rõ ràng và workflow có thể quan sát.

Hình sau minh họa cách MCP, A2A và event-driven execution phối hợp trong kiến trúc doanh nghiệp, dùng AWS làm ví dụ.

![Hình 8.8 — Tích hợp MCP, A2A và event-driven](hinh/8-8.jpeg)

*Hình 8.8 — MCP, A2A, and event-driven integration.*

| Nhãn trong hình | Tiếng Việt |
|---|---|
| Primary agent — Owns user goal and policy boundary | Agent chính — chịu trách nhiệm về mục tiêu người dùng và ranh giới policy |
| A2A gateway — Agent discovery, task request, response | Cổng A2A — khám phá agent, yêu cầu tác vụ và phản hồi |
| Domain agent — Finance, risk, support, or IT agent | Agent chuyên trách domain — tài chính, rủi ro, hỗ trợ hoặc IT |
| MCP client and gateway — Tool and context access | MCP client và gateway — truy cập tool và context |
| MCP servers — Tools, resources, prompts | MCP server — tool, resource và prompt |
| Enterprise systems — Records, docs, tickets, data APIs | Hệ thống doanh nghiệp — hồ sơ, tài liệu, ticket và data API |
| Event backbone — Amazon EventBridge | Hạ tầng event trung tâm — Amazon EventBridge |
| Async execution — SQS workers and retries | Thực thi bất đồng bộ — worker SQS và retry |
| Human approval — SNS review or escalation | Phê duyệt của con người — review hoặc escalation qua SNS |
| Audit and monitor — CloudTrail and CloudWatch | Kiểm toán và giám sát — CloudTrail và CloudWatch |
| A2A request / delegate / publish result | request A2A / giao việc / publish kết quả |
| MCP tool call / invoke tool / read or act | lời gọi tool MCP / gọi tool / đọc hoặc hành động |
| tool event / route / approval event | event tool / định tuyến / event phê duyệt |
| execution log / data access log | log thực thi / log truy cập dữ liệu |

Trong Hình 8.8, primary agent chịu trách nhiệm về mục tiêu người dùng và policy boundary. Khi tác vụ cần specialist, nó gửi A2A request có cấu trúc qua A2A gateway đến domain agent. Khi cần tool hoặc dữ liệu doanh nghiệp, primary agent dùng MCP client hoặc gateway để truy cập MCP server đã được chấp thuận.

**Amazon EventBridge** có thể định tuyến kết quả domain agent, yêu cầu phê duyệt và downstream trigger. **Amazon Simple Queue Service (Amazon SQS)** hỗ trợ thực thi bất đồng bộ, retry và xử lý lỗi; **Amazon SNS** thông báo đến người phê duyệt. CloudWatch thu thập application telemetry; CloudTrail ghi hoạt động AWS API được hỗ trợ; application audit record giữ agent request, tool call, bằng chứng, phê duyệt và kết quả.

Thiết kế tách ba trách nhiệm tích hợp. MCP hỗ trợ agent-to-tool và agent-to-context. A2A hỗ trợ phối hợp giữa các agent độc lập. Event-driven architecture xử lý định tuyến bất đồng bộ, retry, approval và downstream execution. Tách rõ trách nhiệm giúp hệ thống dễ bảo mật, kiểm thử và vận hành hơn.

Cũng có thể dùng **tool gateway** để xác định agent được thực hiện hành động nào, và **API gateway** để cung cấp các hành động đó qua enterprise API. Trong nhiều kiến trúc, hai thành phần phối hợp với nhau. Ví dụ, support agent thương mại điện tử yêu cầu trạng thái đơn qua API gateway; tool gateway xác định agent chỉ được đọc đơn, tạo yêu cầu trả hàng hay gửi yêu cầu hoàn tiền để phê duyệt. Các phần sau xem xét chi tiết MCP, A2A và event-driven execution.

## Tích hợp tool và context dựa trên MCP

MCP hữu ích khi muốn agent truy cập tool, data source, prompt hoặc enterprise context qua giao diện nhất quán. Có thể cung cấp năng lực đã được chấp thuận qua MCP server, thay vì viết logic tích hợp riêng cho từng tool. Agent kết nối qua MCP client hoặc gateway, khám phá tool có sẵn và gọi theo mô hình tương tác chuẩn.

Ví dụ, IT support agent của doanh nghiệp cần truy cập ticketing system, runbook repository, monitoring data và configuration record. Thay vì cho agent truy cập trực tiếp từng hệ thống, có thể cung cấp hành động được chấp thuận qua MCP server. Một server cung cấp tìm kiếm runbook; server khác cung cấp tra cứu ticket; server khác cung cấp infrastructure metadata chỉ đọc. Agent sử dụng các tool qua giao diện được quản trị.

Vẫn cần xem MCP là một **enterprise integration surface** — bề mặt tích hợp của doanh nghiệp. MCP chuẩn hóa truy cập nhưng không loại bỏ nhu cầu identity, authorization, tool allowlist, network control, input validation, logging và data protection. Trong kiến trúc AWS, managed gateway như **Amazon Bedrock AgentCore Gateway** có thể chuyển API, Lambda function và service hiện có thành tool tương thích MCP, cung cấp qua endpoint an toàn.

## Phối hợp agent dựa trên A2A

A2A hữu ích khi một agent cần yêu cầu agent khác thực hiện công việc mà không phải biết cách triển khai nội bộ. Điều này quan trọng trong doanh nghiệp lớn vì các team có thể xây agent bằng framework, platform hoặc vendor khác nhau. A2A cung cấp cách chung để giao tiếp, giao tác vụ và trả kết quả.

Ví dụ, corporate travel agent nhận yêu cầu công tác và cần finance agent quyết định về policy. Travel agent không cần truy cập trực tiếp quy tắc hay hệ thống tài chính. Nó gửi request có cấu trúc đến finance agent. Finance agent kiểm tra policy, trả quyết định kèm bằng chứng; travel agent tiếp tục workflow. Cách này cũng áp dụng giữa customer support agent với fraud agent, hoặc IT operations agent với security agent.

Cần quản trị giao tiếp A2A như giao tiếp service-to-service. Xác định agent identity, trust boundary, message contract, timeout rule, yêu cầu bằng chứng và audit logging. Một agent không được vượt qua cơ chế kiểm soát của domain khác chỉ vì có thể gửi A2A request.

## Event-driven tool execution pattern

**Event-driven execution** kết nối MCP và A2A với workflow doanh nghiệp thực tế. Agent có thể gọi tool, nhận kết quả từ agent khác, phát hiện rủi ro hoặc yêu cầu phê duyệt. Mỗi bước có thể publish event. Hệ thống khác subscribe event để tiếp tục workflow mà không làm mọi thành phần phụ thuộc chặt vào nhau.

Ví dụ, sau khi support agent xác định khách cần sản phẩm thay thế, nó publish event như đề xuất đổi hàng. Fulfillment workflow kiểm tra điều kiện, giữ tồn kho, yêu cầu approval nếu cần và thông báo khách hàng. Với hành động rủi ro cao, event kích hoạt human approval workflow. Nếu thực thi thất bại, event có thể được retry hoặc chuyển vào dead-letter queue.

Pattern cải thiện scalability và auditability, đồng thời hỗ trợ replay và testing. Vấn đề thiết kế chính là xử lý trùng. Event handler cần **idempotent** để cùng một event không tạo nhiều lần hoàn tiền, ticket hoặc đơn hàng.

Chỉ kết hợp MCP, A2A và event-driven execution khi kiến trúc cần cả ba trách nhiệm: truy cập tool hoặc context có quản trị, phối hợp giữa agent do các bên độc lập quản lý và thực thi workflow bất đồng bộ. Tách rõ các trách nhiệm giúp truy vết lỗi và xác định người chịu trách nhiệm dễ hơn.

MCP và A2A là giao diện tích hợp; các cơ chế kiểm soát doanh nghiệp vẫn cần được triển khai. Identity, authorization, versioning, observability, governance và operational ownership vẫn thuộc kiến trúc ứng dụng bao quanh.

---
[Trước: Context, state và memory](06-context-state-memory.md) · [Mục lục chương](README.md)

[Tiếp: Safety, governance, and reliability controls](08-safety-governance-reliability.md), trang PDF 396.
