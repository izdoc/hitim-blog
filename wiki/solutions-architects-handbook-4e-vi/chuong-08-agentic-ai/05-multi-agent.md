# Các pattern phối hợp multi-agent

[Mục lục chương](README.md) · Nguồn: trang PDF 384–387, từ “Multi-agent coordination patterns” đến trước “Context, state, and memory design patterns”.

**Multi-agent coordination pattern** hữu ích khi cần kết hợp nhiều vai trò, domain hoặc kỹ năng để giải quyết vấn đề. Tuy nhiên, hệ thống multi-agent không tự động tốt hơn single-agent. Nó làm tăng chi phí điều phối, latency, độ phức tạp của evaluation và rủi ro vận hành. Chỉ nên dùng khi việc tách domain, đánh giá chuyên môn, phân tích song song hoặc xác định rõ ranh giới trách nhiệm mang lại giá trị thực tế.

Thiết kế multi-agent tốt cần vận hành như một đội ngũ được quản lý chặt chẽ. Mỗi agent cần có vai trò rõ, quyền hạn giới hạn, input được xác định, output kỳ vọng, quy tắc timeout và cách escalation. **Coordinator** hoặc **supervisor** chịu trách nhiệm về workflow và bản tổng hợp cuối cùng; specialist agent đóng góp bằng chứng từ domain của mình. Hình sau minh họa trợ lý đánh giá kiến trúc multi-agent sử dụng AWS.

![Hình 8.5 — Multi-agent architecture review pattern](hinh/8-5.jpeg)

*Hình 8.5 — Pattern đánh giá kiến trúc multi-agent. Hình nằm ở cuối trang PDF 384; chú thích nằm đầu trang 385 trong nguồn.*

| Nhãn trong hình | Tiếng Việt |
|---|---|
| Architecture review — Proposed design or change request | Đánh giá kiến trúc — thiết kế được đề xuất hoặc yêu cầu thay đổi |
| Coordinator agent — Owns workflow and final summary | Agent điều phối — chịu trách nhiệm về workflow và bản tổng hợp cuối cùng |
| Security agent — Checks identity, data, and controls | Agent bảo mật — kiểm tra identity, dữ liệu và các cơ chế kiểm soát |
| Cost agent — Checks spend and optimization | Agent chi phí — kiểm tra chi tiêu và việc tối ưu |
| Reliability agent — Checks resilience and recovery | Agent độ tin cậy — kiểm tra khả năng phục hồi và khôi phục |
| Shared review state — Amazon DynamoDB | Trạng thái đánh giá dùng chung — Amazon DynamoDB |
| Evidence retrieval — OpenSearch and reference docs | Truy xuất bằng chứng — OpenSearch và tài liệu tham chiếu |
| Review summary — Findings, conflicts, recommendation | Bản tổng hợp đánh giá — phát hiện, xung đột và đề xuất |
| Human decision — Architect or review board | Quyết định của con người — kiến trúc sư hoặc hội đồng đánh giá |
| Audit and monitor — CloudTrail and CloudWatch | Kiểm toán và giám sát — CloudTrail và CloudWatch |
| submit / delegate / findings / retrieve | gửi / giao việc / các phát hiện / truy xuất |
| evidence links / consolidate / approve if needed / record | liên kết đến bằng chứng / tổng hợp / phê duyệt nếu cần / ghi nhận |

Trong Hình 8.5, coordinator nhận yêu cầu architecture review và giao những tác vụ có phạm vi tập trung cho specialist agent. Security agent kiểm tra identity, bảo vệ dữ liệu và các cơ chế kiểm soát. Cost agent đánh giá chi tiêu dự kiến và cơ hội tối ưu. Reliability agent xem xét resilience, recovery và mức sẵn sàng vận hành.

Mỗi specialist đóng góp phát hiện vào **shared review state**, có thể lưu trong **Amazon DynamoDB**, đồng thời truy xuất bằng chứng hỗ trợ từ nguồn được phê duyệt. Coordinator tổng hợp đề xuất, xung đột và câu hỏi còn mở. Quyết định rủi ro cao được chuyển đến architect hoặc review board. CloudWatch cung cấp khả năng quan sát vận hành; CloudTrail ghi hoạt động AWS API được hỗ trợ; application audit record ghi bằng chứng, output của agent, xung đột và quyết định cuối cùng.

Dùng pattern này khi đánh giá chuyên môn giúp nâng chất lượng quyết định. Nếu single agent, deterministic workflow hoặc review checklist có thể tạo cùng bằng chứng với ít công việc điều phối hơn, hãy chọn thiết kế đơn giản hơn.

## Supervisor-worker pattern

**Supervisor-worker** dùng supervisor agent giao việc cho một hoặc nhiều worker agent. Supervisor chịu trách nhiệm về tác vụ, theo dõi tiến độ, so sánh output và quyết định hoàn tất, retry hoặc escalation. Worker thực hiện tác vụ hẹp với quyền hạn giới hạn.

Ví dụ, trong vận hành SaaS, supervisor agent nhận cảnh báo. Nó giao một worker phân tích log, một worker xem metric và một worker truy xuất runbook. Supervisor kết hợp các phát hiện rồi đề xuất biện pháp giảm tác động. Nếu hành động có rủi ro, nó chuyển vụ việc đến **incident commander**.

Pattern phù hợp thực tế doanh nghiệp vì xác định rõ trách nhiệm giải trình. Supervisor chịu trách nhiệm điều phối; worker có thể được kiểm thử và thay thế độc lập. Cần định nghĩa worker contract, input schema, output schema, quy tắc timeout và escalation.

## Agent handoff pattern

**Routing** chọn nơi request cần đến. **Agent handoff** chuyển trách nhiệm xử lý sau khi một agent đã bắt đầu công việc. Dùng routing khi bước intake đã có đủ thông tin để chuyển vụ việc mới đến specialist, tool, workflow hoặc con người. Dùng agent handoff khi agent đang xử lý phát hiện cần specialist khác tiếp tục vụ việc. Agent đầu tiên không còn chịu trách nhiệm điều phối vụ việc đó.

Ví dụ, order-support agent điều tra một đơn giao hàng bị thất lạc và phát hiện khách bị tính tiền hai lần. Nó bàn giao hồ sơ đang xử lý cho billing agent, kèm order ID, tóm tắt hội thoại, phát hiện về giao hàng, bằng chứng tính tiền, hành động đã hoàn tất và câu hỏi còn mở. Billing agent trở thành người phụ trách hồ sơ. Cần ghi lý do bàn giao và agent tiếp nhận vào audit trail để cuộc điều tra tiếp tục mà không phải bắt đầu lại.

## Agent council pattern

**Agent council** cho phép nhiều agent đóng góp các góc nhìn được xác định trước khi đưa ra đề xuất. Mỗi agent có thể đại diện cho security, cost, reliability, compliance, customer experience hoặc operations. Mục tiêu là đánh giá có cấu trúc, dựa trên bằng chứng và có người chịu trách nhiệm quyết định; cuộc trao đổi cần có giới hạn rõ ràng.

Ví dụ, trợ lý enterprise architecture review yêu cầu cost agent, security agent, reliability agent và operations agent đánh giá thiết kế đề xuất. Mỗi agent cung cấp phát hiện và bằng chứng. Coordinator tổng hợp các điểm đồng thuận, bất đồng và câu hỏi còn mở cho architect.

Pattern hữu ích cho **trade-off analysis**, ít hữu ích hơn với tác vụ đơn giản. Cần giới hạn số lượt trao đổi, xác định yêu cầu bằng chứng và chỉ định người chịu trách nhiệm quyết định. Nếu các agent bất đồng, hệ thống cần escalation thay vì che giấu xung đột.

## Hierarchical agent pattern

**Hierarchical task decomposition** chia mục tiêu lớn thành các mục tiêu con rồi giao cho agent hoặc workflow cấp dưới. Lead agent quản lý kết quả tổng thể, specialist agent xử lý từng subdomain. Specialist agent hoặc workflow cấp dưới tạo deliverable riêng; lead agent quản lý dependency và tích hợp chúng thành kết quả cuối cùng.

Supervisor-worker tập trung giao tác vụ có giới hạn, giám sát tiến độ và xử lý retry hoặc escalation. Agent council đưa nhiều góc nhìn vào cùng một quyết định, rồi tổng hợp điểm đồng thuận và bất đồng. Dùng hierarchy khi kết quả cuối cần nhiều phần đáng kể kết hợp lại.

Ví dụ, đánh giá hiện đại hóa ngân hàng có thể gồm application inventory, data classification, regulatory review, migration wave planning, cost estimation và operational readiness. Lead agent điều phối specialist agent cho từng lĩnh vực, rồi tạo bản đánh giá tổng hợp cho architecture team.

Pattern hữu ích khi tác vụ lớn có ranh giới domain tự nhiên. Rủi ro là cấu trúc phân cấp trở nên khó quan sát. Cần theo dõi trạng thái tác vụ, bằng chứng, giả định và người chịu trách nhiệm ở mỗi cấp.

## Swarm coordination pattern

**Swarm** là nhóm agent phi tập trung cùng hướng đến một mục tiêu chung. Agent trao đổi message hoặc bổ sung phát hiện vào shared workspace, rồi chọn tác vụ tiếp theo dựa trên điều đã biết. Chúng có thể điều tra song song các hướng khác nhau, nhờ agent khác xem xét một phát hiện hoặc bàn giao việc cho agent có tool hay kiến thức domain phù hợp hơn. Trình tự không cố định từ đầu. Vì vậy, swarm hữu ích khi câu hỏi và hướng điều tra phù hợp chỉ xuất hiện trong lúc làm việc.

Ví dụ, nhà bán lẻ điều tra tỷ lệ trả hàng tăng có thể để các agent xem phản hồi khách hàng đã ẩn danh, lý do trả hàng, báo cáo chất lượng sản phẩm và chính sách đối thủ. Một agent phát hiện hàng trả tập trung ở một kích cỡ sản phẩm; agent khác kiểm tra liệu mô tả sản phẩm hoặc thay đổi nhà cung cấp có giải thích được hiện tượng đó hay không. Các agent chia sẻ bằng chứng và theo các hướng mới khi chúng xuất hiện. Product team đánh giá kết quả trước khi thay đổi chính sách trả hàng hoặc thông tin niêm yết sản phẩm.

Tính linh hoạt này đòi hỏi ranh giới rõ ràng. Agent có thể điều tra trùng, đưa ra kết luận mâu thuẫn hoặc chuyển việc qua lại mà không hoàn tất. Cần xác định dữ liệu và tool từng agent được dùng, cách ghi nhận phát hiện, giới hạn thời gian và chi phí, cùng điều kiện kết thúc điều tra. Phải có con người chịu trách nhiệm đánh giá kết quả. Dùng supervisor-worker khi cần giao trách nhiệm và kiểm soát tiến độ; dùng agent council khi một nhóm specialist cố định phải đánh giá cùng một quyết định.

Nếu dùng swarm, cần xác định ranh giới, budget, stop rule và final review. Swarm có thể sáng tạo, nhưng hệ thống production của doanh nghiệp vẫn cần quyết định có trách nhiệm giải trình.

---
[Trước: Workflow orchestration](04-workflow-orchestration.md) · [Mục lục chương](README.md)

[Tiếp: Context, state, and memory design patterns](06-context-state-memory.md), trang PDF 387.
