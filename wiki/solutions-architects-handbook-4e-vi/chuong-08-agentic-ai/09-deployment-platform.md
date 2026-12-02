# Các mô hình kiến trúc deployment và platform

[Mục lục chương](README.md) · Nguồn: trang PDF 401–406, từ “Deployment and platform architecture models” đến trước “How agentic AI architecture addresses industry use cases”.

**Deployment** là quyết định về mô hình vận hành, không chỉ là chọn nơi hosting. Nó xác định agent chạy ở đâu, mở rộng thế nào, team nào chịu trách nhiệm và có thể truy cập dữ liệu cùng dependency nào.

Trước khi chọn deployment model cho hệ thống agentic AI, cần hiểu môi trường vận hành của agent. Một số agent tồn tại ngắn và hoạt động theo event. Một số chạy như service dài hạn trong application platform. Một số phù hợp managed agent platform; số khác phải chạy gần dữ liệu cục bộ trong môi trường edge hoặc hybrid. Lựa chọn phụ thuộc thời gian chạy workload, latency, vị trí dữ liệu, compliance, hành vi scaling, nhu cầu tích hợp và mức trưởng thành của platform team. Hình sau minh họa cách các agent runtime model dùng chung platform service thay vì trở thành những triển khai tách rời.

![Hình 8.10 — Các mô hình deployment và platform cho agent](hinh/8-10.png)

*Hình 8.10 — Agent deployment and platform architecture models.*

| Nhãn trong hình | Tiếng Việt |
|---|---|
| Agent entry and routing — API Gateway, Cognito, and event triggers | Điểm tiếp nhận và định tuyến cho agent — API Gateway, Cognito và event trigger |
| Deployment choices | Các lựa chọn triển khai |
| Serverless agent runtime — Lambda and Step Functions for short tasks | Runtime agent serverless — Lambda và Step Functions cho tác vụ ngắn |
| Containerized agent runtime — ECS, Fargate, or EKS for services | Runtime agent trong container — ECS, Fargate hoặc EKS cho service |
| Managed agent platform — Bedrock AgentCore for managed runtime | Nền tảng agent được quản lý — Bedrock AgentCore cho managed runtime |
| Edge or local agent runtime — Greengrass or Outposts for local work | Runtime agent edge hoặc local — Greengrass hoặc Outposts cho công việc cục bộ |
| Federated domain agents — Domain-owned agents with contracts | Agent domain liên kết — agent do domain sở hữu, có contract |
| Shared platform foundation | Nền tảng platform dùng chung |
| Model access service — Amazon Bedrock and model routing | Dịch vụ truy cập model — Amazon Bedrock và model routing |
| Knowledge and memory — OpenSearch, S3, and DynamoDB | Tri thức và memory — OpenSearch, S3 và DynamoDB |
| Tool and API gateway — Controlled adapters and enterprise APIs | Tool và API gateway — adapter có kiểm soát và API doanh nghiệp |
| Agent registry — Ownership, capability, policy, and version | Danh bạ agent — quyền sở hữu, năng lực, policy và version |
| Any runtime can use these shared services as needed | Mọi runtime đều có thể dùng các dịch vụ chung này khi cần |
| Operate and govern across every runtime | Vận hành và quản trị xuyên suốt mọi runtime |
| Observability — CloudWatch traces, metrics, and logs | Khả năng quan sát — trace, metric và log CloudWatch |
| Governance controls — Identity, policy, audit, and risk tiers | Kiểm soát quản trị — identity, policy, audit và các cấp rủi ro |
| Lifecycle management — Release, test, rollback, and evidence | Quản lý vòng đời — phát hành, kiểm thử, rollback và bằng chứng |

Hình 8.10 mô tả nhiều agent runtime model cùng dùng một platform foundation. Request đi qua API, identity layer, chat channel hoặc event trigger rồi được chuyển tới runtime phù hợp workload. Serverless agent phù hợp tác vụ ngắn theo event; containerized agent phù hợp service chạy dài hoặc có dependency tùy chỉnh; managed platform giảm công việc platform engineering; edge agent hỗ trợ xử lý cục bộ; federated domain agent giữ quyền sở hữu của domain thông qua contract được quản trị.

Model access, retrieval, memory, tool gateway, observability, governance, lifecycle management và agent registry dùng chung tạo ra cơ chế kiểm soát nhất quán giữa các mô hình. Các phần dưới xem xét từng lựa chọn runtime.

Trước khi chọn nơi chạy agent, hãy xác định agent làm được gì và bên khác khám phá những năng lực đó thế nào. **Skill** mô tả tác vụ có thể lặp lại; approved tool thực hiện thao tác trên hệ thống doanh nghiệp. **Agent registration** ghi mục đích, người phụ trách, skill được hỗ trợ, quyền truy cập tool, mức rủi ro và version. Với agent dùng A2A, **agent card** công bố skill và giao diện giao tiếp. Những định nghĩa này áp dụng dù agent chạy trong serverless, container, managed platform hay edge.

## Agent skills and registration model

Khi thiết kế agentic AI, tránh xem mọi tác vụ là bài toán suy luận hoàn toàn mới. Nhiều tác vụ doanh nghiệp lặp lại theo cách có thể dự đoán, như kiểm tra trạng thái đơn, truy xuất policy, tạo ticket, tóm tắt hồ sơ hoặc kiểm tra hóa đơn. Hãy tài liệu hóa thành agent skill và kết nối với approved tool khi cần dữ liệu hoặc hành động trên hệ thống doanh nghiệp.

Skill mô tả khi nào thực hiện tác vụ, cần thông tin gì, được dùng tool nào, phải trả bằng chứng gì và xử lý lỗi hoặc escalation thế nào. Skill cần có owner và version để kiểm thử, bảo trì. Ví dụ, skill kiểm tra điều kiện hoàn tiền hướng dẫn agent thu thập thông tin đơn và policy rồi gọi eligibility service được chấp thuận. Service áp dụng policy rule và trả kết quả cùng bằng chứng hỗ trợ. Skill không tự cấp quyền truy cập hệ thống; runtime identity và tool control thực thi permission.

Đăng ký mục đích, owner, supported skill, approved tool, data access, mức rủi ro và version của mỗi agent. Với A2A, agent card có thể công bố skill và giao diện giao tiếp. Registry giúp team khám phá, tái sử dụng năng lực được chấp thuận, giảm tích hợp trùng lặp và giúp quản trị, vận hành agent dễ hơn.

## Event-driven serverless agent runtime

Runtime serverless theo event hữu ích cho tác vụ agent ngắn, được kích hoạt bởi event, tài liệu, cảnh báo hoặc bước workflow. Các dịch vụ như **AWS Lambda**, **Amazon EventBridge** và **AWS Step Functions** chạy tác vụ mà team không phải quản lý server. Mô hình phù hợp workload tăng giảm đột ngột, miễn là hoạt động trong giới hạn execution, concurrency, startup, năng lực downstream và service quota.

Ví dụ trong workflow bồi thường bảo hiểm, khách tải báo giá sửa chữa lên. Upload event bắt đầu workflow trích metadata, truy xuất tài liệu hợp đồng, yêu cầu model tóm tắt claim, kiểm tra eligibility rule và chuyển hồ sơ rủi ro cao đến human review. Agent không cần chạy liên tục: khi có việc thì được kích hoạt, thực hiện bước có kiểm soát, lưu state rồi kết thúc.

Mô hình giảm quản lý server và giúp một số chi phí gắn với mức sử dụng, nhưng cần thiết kế state cẩn thận. Function không được là nơi duy nhất giữ workflow state. Lưu durable state trong dịch vụ như **Amazon DynamoDB**, để workflow engine quản lý trình tự, retry, timeout và approval. Cũng cần cân nhắc execution limit, cold start, kích thước dependency, observability và độ phức tạp debugging.

## Containerized agent runtime

Runtime trong container phù hợp khi agent hoạt động như application service chạy dài. Container cho phép kiểm soát dependency, networking, runtime configuration và deployment pipeline nhiều hơn. Có thể chạy agent trên **Amazon ECS với AWS Fargate**, hoặc **Amazon EKS** khi tổ chức đã chọn Kubernetes làm platform standard.

Ví dụ, công ty SaaS chạy customer success agent thành containerized service. Agent nhận request từ ứng dụng, truy xuất tri thức riêng theo tenant, gọi approved tool và lưu conversation state. Vì thuộc product platform, engineering team có thể triển khai agent qua cùng **continuous integration and continuous delivery (CI/CD)** pipeline, observability stack, quy trình security scanning và release control đang dùng cho các application service khác.

Mô hình mang lại linh hoạt nhưng tăng trách nhiệm platform. Cần quản lý container image security, patching, scaling rule, network access, secret, runtime isolation và observability. Dùng khi agent cần custom library, private connectivity, session chạy dài hoặc tích hợp chặt với application platform hiện có.

## Managed agent platform model

Mô hình này dùng dịch vụ chuyên dụng để triển khai và vận hành agent. Ví dụ, **Amazon Bedrock AgentCore** cung cấp managed runtime, gateway, identity, memory và observability. Nó giảm phần hạ tầng runtime mà team phải xây dựng, vận hành; tuy nhiên thiết kế vẫn nằm trong giới hạn giao diện và cơ chế kiểm soát mà platform hỗ trợ.

Giả sử enterprise IT team xây agent để incident triage, tìm runbook, hỗ trợ access request và change review. Thay vì mỗi team tự tạo memory layer, tool gateway, identity integration và monitoring, platform team chuẩn hóa các năng lực qua managed agent platform. Cách này giảm công sức engineering trùng lặp và tăng tính nhất quán của governance.

Vẫn cần xem managed agent platform là một phần enterprise architecture, với ownership rõ ràng, identity boundary, quy tắc truy cập dữ liệu, tool permission, evaluation process và yêu cầu audit. Managed service giảm gánh nặng vận hành nhưng không loại bỏ trách nhiệm kiến trúc.

## Edge or local agent runtime

Runtime edge hoặc local hữu ích khi agent cần hoạt động gần nơi phát sinh dữ liệu hoặc nơi kết nối mạng hạn chế. Ví dụ gồm nhà máy, bệnh viện, cửa hàng bán lẻ, phương tiện, địa điểm xa hoặc địa điểm chịu quy định. Edge agent có thể dùng local model, policy đã cache, local event processing và đồng bộ có kiểm soát với cloud.

Ví dụ, nhà máy dùng edge agent xem sensor reading, phát hiện vấn đề chất lượng và đề xuất bước bảo trì. Nếu model, policy và dữ liệu cần thiết có sẵn tại chỗ, agent tiếp tục một phần phân tích khi kết nối cloud bị gián đoạn, rồi đồng bộ các bản tóm tắt, bằng chứng và quyết định được phép sau đó. Cách này giảm latency và duy trì một số chức năng khi mất kết nối.

Đánh đổi chính là capability và governance. Môi trường edge có thể hạn chế compute, kích thước model, gặp khó khăn cập nhật và đồng bộ phức tạp. Cần xác định quyết định nào được đưa ra tại chỗ, quyết định nào cần cloud service hoặc human approval. Với hành động rủi ro cao, local agent nên đề xuất thay vì thực thi, trừ khi policy cho phép rõ ràng.

## Federated domain agent model

Mô hình federated domain agent phù hợp khi các business unit, region hoặc domain cần giữ quyền kiểm soát dữ liệu, tool và policy của mình nhưng vẫn phối hợp qua kiến trúc chung. Mỗi domain sở hữu agent và cung cấp một số năng lực qua contract, API, event hoặc giao tiếp agent-to-agent.

Ví dụ, ngân hàng toàn cầu có agent riêng cho retail banking, fraud review, compliance và regional operations. Vấn đề khách hàng có thể cần ý kiến nhiều domain. Lead workflow yêu cầu bằng chứng từ fraud agent hoặc compliance agent mà không cấp cho mọi agent quyền truy cập toàn bộ hệ thống. Nhờ đó giữ ownership, data residency và trách nhiệm của domain.

Federation chỉ hoạt động khi contract rõ ràng. Cần tiêu chuẩn identity, message format, bằng chứng, timeout behavior, audit logging và escalation. Thiếu kiểm soát, federation có thể trở thành tập hợp agent rời rạc, khó vận hành và quản trị.

## Agent registry and platform services model

Mô hình agent registry và platform service quan trọng khi nhiều team bắt đầu xây agent. Thiếu registry, tổ chức dễ gặp **agent sprawl** — agent phát triển tràn lan. Team có thể tạo tool trùng, dùng policy khác nhau, gọi cùng hệ thống doanh nghiệp theo cách thiếu nhất quán hoặc triển khai agent không rõ người chịu trách nhiệm.

Agent registry cần mô tả owner, mục đích, approved tool, approved skill, data access, risk tier, model version, memory policy, evaluation status và operational contact. Cũng cần ghi agent chỉ được đề xuất, được gọi read-only tool hay được kích hoạt hành động thay đổi business state. Nhờ đó security, platform và architecture team hiểu từng agent làm được gì và ai chịu trách nhiệm về hành vi.

Registry cũng cần liên kết agent với reusable skill đã phê duyệt và ghi owner, version, permission boundary, mức rủi ro, test status cùng audit requirement của mỗi skill. Team có thể tái sử dụng năng lực có governance mà không tạo tích hợp trùng.

Platform service cung cấp năng lực chung như model access, tool gateway, skill catalog, retrieval service, memory, identity, policy enforcement, evaluation, observability, audit logging và lifecycle management. Các dịch vụ giúp team xây agent nhanh hơn mà vẫn giữ security và governance nhất quán toàn doanh nghiệp.

Ví dụ, doanh nghiệp lớn có agent cho customer support, procurement, finance, IT operations, sales và legal review. Central platform team cung cấp model routing, quyền dùng approved tool, reusable skill, memory control và evaluation pipeline. Domain team chịu trách nhiệm business workflow và chất lượng kết quả mà không phải dựng lại nền tảng mỗi lần.

Mô hình cân bằng chuẩn hóa với tính linh hoạt của domain. Platform team xác định cơ chế kiểm soát chung; business team xác định workflow, policy và tiêu chí thành công của domain. Khi số agent tăng, registry và platform service giúp tránh trùng lặp, quản lý rủi ro, tăng tái sử dụng và duy trì trách nhiệm vận hành rõ ràng.

---
[Trước: Safety, governance và reliability](08-safety-governance-reliability.md) · [Mục lục chương](README.md)

[Tiếp — Ứng dụng kiến trúc Agentic AI theo từng ngành](10-industry-use-cases.md), trang PDF 407.
