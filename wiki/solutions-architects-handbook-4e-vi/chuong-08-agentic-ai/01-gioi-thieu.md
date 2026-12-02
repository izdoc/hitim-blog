# Giới thiệu các mẫu thiết kế ứng dụng agentic AI

[Mục lục chương](README.md) · Nguồn: trang PDF 370–374, dừng trước “Choosing the right agentic AI pattern”.

Một **agentic AI application design pattern** là cách tổ chức có thể áp dụng lặp lại cho hệ thống AI có khả năng hiểu mục tiêu, sử dụng context, lựa chọn bước xử lý, gọi tool và tạo kết quả. Pattern cung cấp cấu trúc kiến trúc đã được sử dụng để giải quyết vấn đề thường gặp. Nó không thay thế việc cân nhắc và quyết định của kiến trúc sư. Bạn vẫn cần điều chỉnh theo yêu cầu nghiệp vụ, độ nhạy cảm dữ liệu, quy định, latency, chi phí và mức trưởng thành vận hành.

Có thể xem agentic design pattern là cầu nối giữa nguyên tắc và triển khai. Nguyên tắc cho biết điều gì phải được bảo đảm. Chẳng hạn, agent phải hoạt động trong ranh giới cho phép, dùng context đáng tin cậy và tạo bằng chứng audit. Pattern cho thấy cách thực hiện: **tool gateway** giới hạn truy cập vào tool được chấp thuận; **planner-executor-evaluator** tách lập kế hoạch, hành động và đánh giá; **watchdog** có thể dừng vòng lặp không an toàn.

Ý tưởng cốt lõi là agentic AI vẫn là kiến trúc ứng dụng. Model quan trọng, nhưng kiến trúc bao quanh quyết định hệ thống có thể được kiểm thử, quản trị, mở rộng, bảo mật và cải tiến hay không. Vì vậy, chương tập trung vào pattern thực tế thay vì hành vi AI trừu tượng.

## Vì sao pattern quan trọng với agentic AI?

Hệ thống agentic AI có thể hành xử khác ứng dụng truyền thống. Workflow truyền thống thường có tập bước cố định. Agentic workflow có thể chọn bước tại runtime dựa trên mục tiêu và context đang có. Tính linh hoạt này hữu ích nhưng cũng tạo ra sự không chắc chắn. Cần architecture pattern để hệ thống dễ hiểu và được kiểm soát.

Ví dụ, trong hỗ trợ IT doanh nghiệp, người dùng báo ứng dụng nghiệp vụ chạy chậm. Agent có thể cần truy xuất runbook, xem log, kiểm tra các lần deployment gần đây, kiểm tra service health và đề xuất kế hoạch khắc phục. Nếu thiếu pattern cho planning, truy cập tool, memory và approval, agent có thể gọi tool sai thứ tự hoặc đề xuất hành động khi chưa đủ bằng chứng.

Nhiều workflow truyền thống mã hóa sẵn trình tự và thường tạo kết quả có thể dự đoán với input nhất định. Hệ thống agentic AI thường dựa vào foundation model như Claude, GPT, Gemini và các model khác. Các model này có tính xác suất, nên output có thể thay đổi theo prompt, context, hành vi model và thông tin được truy xuất.

Để agent tin cậy trên production, solutions architect có thể đặt model trong một **agent harness**. Harness quản lý tương tác giữa người dùng, ứng dụng, model và tool được phê duyệt. Nó có thể bao gồm **AI gateway** kiểm tra input/output bằng quy tắc: quyền truy cập, các mẫu PII đã biết, định dạng response và quy tắc chính sách tuân thủ, mà không phụ thuộc vào suy luận của model. Model xử lý công việc cần diễn giải; các guardrail bổ sung kiểm tra response và việc dùng tool. Hành động có tác động lớn vẫn cần con người đánh giá. Kết hợp các cơ chế này giúp hành vi của agent dễ dự đoán và có trách nhiệm giải trình hơn mà vẫn giữ tính linh hoạt của suy luận model.

Pattern tạo ngôn ngữ chung cho mọi team. Product team hiểu agent được phép làm gì. Security team đánh giá quyền và truy cập dữ liệu. Operations team giám sát hành vi. Engineering team kiểm thử từng thành phần. Chủ sở hữu nghiệp vụ quyết định hành động nào cần phê duyệt.

Khi thiết kế, hãy tách user experience, workflow control, model access, memory, retrieval, operations và governance. Sự phân tách giúp tránh xem một prompt đơn lẻ là toàn bộ kiến trúc ứng dụng. Hình 8.1 minh họa kiến trúc tham chiếu trên AWS.

![Hình 8.1 — Kiến trúc tham chiếu ứng dụng agentic AI](hinh/8-1.jpeg)

*Hình 8.1 — Agentic AI application reference architecture.*

| Nhãn trong hình | Tiếng Việt |
|---|---|
| Experience layer — Chat, workflow UI, or API | Tầng trải nghiệm — chat, giao diện workflow hoặc API |
| API and access — API Gateway and Cognito | API và truy cập — API Gateway và Cognito |
| Control plane — AWS Step Functions | Mặt phẳng điều khiển — AWS Step Functions |
| Agent runtime — Amazon Bedrock AgentCore | Môi trường thực thi agent — Amazon Bedrock AgentCore |
| Foundation model — Amazon Bedrock | Mô hình nền tảng — Amazon Bedrock |
| Memory and state — Amazon DynamoDB | Bộ nhớ và trạng thái — Amazon DynamoDB |
| Knowledge retrieval — OpenSearch Service and S3 | Truy xuất tri thức — OpenSearch Service và S3 |
| Operate and audit — CloudWatch and CloudTrail | Vận hành và kiểm toán — CloudWatch và CloudTrail |
| request / start workflow / plan and act | yêu cầu / bắt đầu workflow / lập kế hoạch và hành động |
| invoke / retrieve / state / observe | gọi / truy xuất / trạng thái / quan sát |

Người dùng tương tác qua experience layer như chat, workflow UI hoặc application API. Request đi qua API and access layer, nơi **Amazon API Gateway** và **Amazon Cognito** quản lý điểm tiếp nhận request, authentication và authorization. **AWS Step Functions** quản lý workflow state, trình tự, retry, approval và orchestration. Agent runtime sử dụng **Amazon Bedrock AgentCore** để phối hợp tác vụ, còn **Amazon Bedrock** cung cấp quyền truy cập foundation model.

Ứng dụng lưu task state trong **Amazon DynamoDB**, truy xuất tri thức doanh nghiệp đã phê duyệt từ **Amazon OpenSearch Service** và **Amazon S3**. **Amazon CloudWatch** thu thập application telemetry; **AWS CloudTrail** ghi hoạt động AWS API được hỗ trợ. Các quyết định nghiệp vụ, bằng chứng, phê duyệt và kết quả vẫn cần audit record ở cấp ứng dụng.

Cấu trúc này giữ model trong các cơ chế kiểm soát cần cho doanh nghiệp. Với workflow hỗ trợ khách hàng, control plane bắt đầu quy trình; agent truy xuất chính sách trả hàng và trạng thái đơn; memory giữ state của hồ sơ đang xử lý; tool gateway kiểm tra hành động hoàn tiền có được phép hay không. Khi bằng chứng mâu thuẫn, hệ thống có thể hỏi thêm thông tin hoặc kiểm tra hồ sơ bổ sung, trong khi memory giữ state của vụ việc.

Trước khi hoàn tiền, tool gateway thực thi quy tắc authorization, hạn mức hoàn tiền và phương thức thanh toán. Thiếu biên nhận, có tranh chấp trả hàng trước đó hoặc thông tin đơn mâu thuẫn đều có thể cần supervisor review, ngay cả khi số tiền nhỏ. Audit record ghi bằng chứng, đề xuất của agent, quy tắc đã áp dụng và quyết định cuối cùng.

Solutions architect cần bảo đảm agent không hành động tách rời các thành phần kiểm soát. Mục tiêu là mọi request, quyết định, tool call và kết quả đều có thể được quan sát, quản trị và cải thiện theo thời gian.

## Nguyên tắc và pattern

Chương 4 đã trình bày các nguyên tắc cốt lõi: ranh giới tự chủ rõ ràng, định hướng mục tiêu, thành phần dạng module, context management, governance control, safety check, observability và trách nhiệm của con người. Những nguyên tắc này xác định điều một kiến trúc tốt cần đạt trước khi chọn cách triển khai cụ thể.

Chương này tập trung vào design pattern, giúp biến nguyên tắc thành cấu trúc kiến trúc thực tế. Nguyên tắc yêu cầu hành động rủi ro cao phải được kiểm soát và phê duyệt. Pattern chỉ ra cách dùng luồng planner-executor-evaluator, approval workflow, tool gateway, audit log và human review để thực hiện. Nguyên tắc yêu cầu context đáng tin cậy; pattern hướng dẫn thiết kế retrieval, memory, permission filtering và evidence tracking.

Phân biệt này quan trọng vì không nên sao chép pattern máy móc. Pattern chỉ hữu ích khi giải quyết đúng vấn đề. Một knowledge assistant chỉ trả lời câu hỏi chính sách từ tài liệu được phê duyệt có thể không cần multi-agent; **retrieval-grounded assistant** đã đủ. Workflow onboarding xác định sẵn các bước có thể không cần dynamic planner; **sequential workflow pattern** với một vài bước được AI hỗ trợ có thể an toàn và dễ vận hành hơn.

Với vai trò solutions architect, trước hết hãy áp dụng nguyên tắc, rồi chọn pattern đơn giản nhất đáp ứng nhu cầu nghiệp vụ, bảo mật và vận hành. Chỉ bổ sung planner-executor-evaluator, supervisor-worker, shared memory hoặc multi-agent coordination khi use case thực sự cần độ phức tạp đó.
