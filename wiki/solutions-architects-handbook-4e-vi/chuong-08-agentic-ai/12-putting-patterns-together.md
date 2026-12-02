# Kết hợp các pattern

[Mục lục chương](README.md) · Trang PDF 413–417, đến trước mục “Well-Architected review checklist for agentic AI architecture”.

Hãy kết hợp các pattern quanh một workflow thực tế. Trong production, một thiết kế có thể dùng agent để truy xuất tri thức, gọi tool, tiếp tục công việc dựa trên workflow state, lưu memory, phối hợp với các agent chuyên trách và hoạt động trong phạm vi kiểm soát được quy định rõ.

Phần lớn ứng dụng Agentic AI thực tế dùng nhiều pattern. Bạn có thể bắt đầu với một **retrieval-grounded agent**, bổ sung quyền truy cập tool có kiểm soát, đặt agent trong một workflow, thêm bước human approval rồi mới bổ sung các agent chuyên trách về rủi ro, chính sách hoặc giao tiếp. Việc chọn pattern là một quá trình thiết kế kiến trúc được điều chỉnh khi hệ thống phát triển.

Hãy bắt đầu từ workflow nghiệp vụ. Xác định mục tiêu của người dùng, nguồn dữ liệu, hệ thống lưu bản ghi chính thức (**systems of record**), tool có thể thay đổi trạng thái nghiệp vụ, quyết định cần phê duyệt và bằng chứng cần cho audit. Sau đó chọn tập pattern nhỏ nhất đáp ứng các nhu cầu này. Khi hệ thống trưởng thành hơn, bạn có thể tăng mức tự chủ, với điều kiện hành vi của agent có thể quan sát, kiểm thử và quản trị được.

## Ví dụ end-to-end về agent hỗ trợ hoàn tiền cho khách hàng

Một công ty thương mại điện tử muốn cải thiện cách xử lý yêu cầu hoàn tiền và đổi sản phẩm. Mục tiêu là rút ngắn thời gian phản hồi, tăng tính nhất quán và giúp nhân viên hỗ trợ xử lý được nhiều hồ sơ hơn. Hoàn tiền sai có thể gây thất thoát doanh thu, tạo cơ hội gian lận và làm giảm chất lượng trải nghiệm của khách hàng.

Use case này cần nhiều hơn khả năng trả lời của một chatbot đơn giản. Hệ thống cần chính sách đổi trả hiện hành, lịch sử đơn hàng, sự kiện giao hàng, lịch sử trao đổi với khách hàng, dấu hiệu gian lận và trạng thái thanh toán. Hệ thống cũng cần quyền truy cập có kiểm soát vào các tool để tạo yêu cầu hoàn tiền, cấp sản phẩm thay thế, mở hồ sơ hỗ trợ hoặc thông báo cho người giám sát.

Có thể bắt đầu với một **retrieval-grounded agent** để truy xuất chính sách đổi trả, quy tắc áp dụng cho sản phẩm và knowledge base hỗ trợ khách hàng. Sau đó, agent dùng pattern **single-agent-with-tools** để kiểm tra trạng thái đơn hàng và thông tin giao hàng. **Tool gateway** quy định hành động nào chỉ đọc và hành động nào cần phê duyệt.

Nếu số tiền hoàn nhỏ và chính sách cho phép xử lý tự động, workflow có thể tạo yêu cầu hoàn tiền và thông báo cho khách hàng. Nếu đơn hàng có giá trị cao, khách từng được hoàn tiền nhiều lần, bằng chứng giao hàng không khớp hoặc có dấu hiệu gian lận, workflow chuyển hồ sơ cho người giám sát. Agent chuẩn bị bản tóm tắt kèm bằng chứng để người giám sát nhanh chóng ra quyết định.

Trước khi kết hợp các pattern, hãy xem toàn bộ workflow nghiệp vụ. Một yêu cầu hoàn tiền cần truy xuất tri thức, tra cứu đơn hàng, kiểm tra rủi ro, truy cập tool có kiểm soát, phê duyệt, trao đổi với khách hàng và lưu bằng chứng kiểm toán. Hình 8.11 cho thấy những thành phần này phối hợp ra sao trong môi trường hỗ trợ khách hàng thương mại điện tử.

![Hình 8.11 — Kiến trúc end-to-end của agent hỗ trợ hoàn tiền](hinh/8-11.jpeg)

*Hình 8.11 — Kiến trúc end-to-end của agent hỗ trợ hoàn tiền cho khách hàng.*

| Nhãn trong hình | Tiếng Việt |
|---|---|
| Customer or support rep — Refund or replacement request | Khách hàng hoặc nhân viên hỗ trợ — yêu cầu hoàn tiền hoặc đổi sản phẩm |
| Experience and API layer — Connect and API Gateway | Lớp trải nghiệm và API — Connect và API Gateway |
| Refund workflow control — Step Functions owns state | Điều phối workflow hoàn tiền — Step Functions quản lý state |
| Refund agent runtime — Bedrock AgentCore | Môi trường chạy agent hoàn tiền — Bedrock AgentCore |
| Foundation model — Amazon Bedrock | Foundation model — Amazon Bedrock |
| Order and delivery data — DynamoDB and order APIs | Dữ liệu đơn hàng và giao hàng — DynamoDB và API đơn hàng |
| Policy retrieval — Return policy in OpenSearch and S3 | Truy xuất chính sách đổi trả trong OpenSearch và S3 |
| Risk and fraud check — Event signals and rules | Kiểm tra rủi ro và gian lận — tín hiệu sự kiện và quy tắc |
| Tool gateway — Lambda adapters validate actions | Tool gateway — các adapter Lambda kiểm tra hành động |
| Supervisor approval — SNS review for high-risk cases | Người giám sát phê duyệt — SNS hỗ trợ xem xét hồ sơ rủi ro cao |
| Refund action — Approved payment or case API | Hành động hoàn tiền — API thanh toán hoặc API hồ sơ đã được phê duyệt |
| Customer notification — Status update or case message | Thông báo khách hàng — cập nhật trạng thái hoặc tin nhắn về hồ sơ |
| Audit and monitoring — CloudTrail and CloudWatch | Kiểm toán và giám sát — CloudTrail và CloudWatch |
| request / start case / analyze / invoke | gửi yêu cầu / mở hồ sơ / phân tích / gọi model |
| order evidence / retrieve policy / evidence | bằng chứng đơn hàng / truy xuất chính sách / bằng chứng |
| approved action / risk check / high-risk approval | hành động được phép / kiểm tra rủi ro / phê duyệt trường hợp rủi ro cao |
| approved refund / notify customer / outcome log | khoản hoàn tiền đã được phê duyệt / thông báo khách hàng / log kết quả |

Yêu cầu hoàn tiền đi vào qua lớp trải nghiệm và API, sau đó được workflow service quản lý. Agent truy xuất chính sách, kiểm tra bằng chứng về đơn hàng và giao hàng, gọi foundation model và dùng tool gateway để thực hiện các hành động có kiểm soát. Hồ sơ rủi ro thấp có thể đi theo workflow đã phê duyệt. Hồ sơ hoàn tiền rủi ro cao cần người giám sát phê duyệt. Các dịch vụ giám sát và kiểm toán ghi lại từng quyết định quan trọng, bằng chứng, tool call và kết quả để doanh nghiệp có thể rà soát, cải tiến và quản trị quy trình theo thời gian.

Khi số lượng hồ sơ tăng, công ty có thể bổ sung các agent chuyên trách. Policy agent kiểm tra điều kiện hoàn tiền. Risk agent kiểm tra dấu hiệu gian lận. Communication agent soạn phản hồi cho khách hàng. Coordinator agent tổng hợp bằng chứng và chuyển hồ sơ đến nơi xử lý phù hợp. Chỉ nên tăng độ phức tạp khi việc này cải thiện chất lượng quyết định hoặc số hồ sơ xử lý được trong một khoảng thời gian (**throughput**). Bảng sau trình bày các pattern được dùng cùng với quyết định thiết kế tương ứng.

| Nhu cầu kiến trúc | Pattern phù hợp | Quyết định thiết kế |
|---|---|---|
| Trả lời theo chính sách hiện hành | Retrieval-grounded agent | Lập chỉ mục tài liệu chính sách đã được phê duyệt, kèm metadata, yêu cầu về độ mới và bộ lọc quyền truy cập. |
| Kiểm tra đơn hàng và giao hàng | Single agent with tools | Cung cấp tool tra cứu đơn hàng và lô hàng ở chế độ chỉ đọc qua tool gateway. |
| Thực hiện hoàn tiền | Human-in-the-loop và approval workflow | Chỉ tự động xử lý trong giới hạn rủi ro thấp mà chính sách cho phép. |
| Xử lý gian lận hoặc ngoại lệ | Routing và handoff | Chuyển hồ sơ rủi ro cao cho người giám sát hoặc workflow xử lý rủi ro. |
| Kiểm soát chất lượng | Evaluator-optimizer | Kiểm tra phản hồi có dẫn bằng chứng và tuân thủ chính sách hoàn tiền. |
| Kiểm soát vận hành | Watchdog và audit log | Theo dõi các lần thử hoàn tiền lặp lại, lỗi tool, chi phí và vi phạm chính sách. |

*Bảng 8.3 — Đối chiếu pattern kiến trúc agent với quyết định thiết kế.*

Trong ví dụ này, retrieval cung cấp bằng chứng, tool cho phép hành động có kiểm soát, workflow quản lý state và human approval xử lý ngoại lệ. Mỗi pattern đảm nhiệm một công việc cụ thể, với mức tự chủ phù hợp với công việc đó.

## Ví dụ end-to-end về agent xử lý sự cố IT doanh nghiệp

Mục tiêu nghiệp vụ của agent xử lý sự cố IT là giúp đội vận hành phản ứng nhanh hơn với cảnh báo. Agent nhận monitoring event, truy xuất runbook, rà soát các lần triển khai gần đây, xem log, tóm tắt những nguyên nhân có khả năng xảy ra và đề xuất cách giảm tác động. Trong một số trường hợp rủi ro thấp, agent có thể thực hiện một bước đã được phê duyệt trong runbook.

Use case này cần **event-driven agent pattern** vì công việc bắt đầu từ cảnh báo và sự kiện vận hành. Nó cũng cần **planner-executor-evaluator** vì agent phải xác định cần thu thập bằng chứng nào trước khi đề xuất hành động. Workflow nên lưu **checkpoint** vì quá trình xử lý sự cố thường phải tiếp tục từ những bước đã hoàn tất, thử lại hoặc bàn giao giữa các team.

Agent chỉ nên gọi những tool đã được phê duyệt qua gateway. Các hành động chỉ đọc, như truy xuất log, có thể được phép chạy tự động. Những hành động như khởi động lại dịch vụ trong môi trường development có thể được phép theo chính sách. Thay đổi quy tắc mạng trên production cần được con người phê duyệt.

**Watchdog** rất cần thiết trong tình huống này. Nếu agent lặp lại cùng một biện pháp khắc phục đã thất bại, vượt giới hạn gọi tool hoặc không tìm được đủ bằng chứng, agent nên dừng và chuyển cấp (**escalate**). **Observability** cần ghi lại mọi model call, kết quả retrieval, tool call, lần chuyển trạng thái workflow và phê duyệt của con người. Nhờ đó, đội vận hành có thể tin cậy hệ thống và cải tiến theo thời gian.

Hai ví dụ kết hợp các pattern khác nhau vì rủi ro khác nhau. Workflow hoàn tiền tập trung vào chính sách, định tuyến hồ sơ có dấu hiệu gian lận và phê duyệt. Workflow xử lý sự cố tập trung vào event trigger, lập kế hoạch, checkpoint, tool thực thi runbook, watchdog và escalation. Trong cả hai ví dụ, mỗi thành phần có vai trò rõ ràng và mọi hành động có hậu quả đáng kể đều có thể giải thích và xem xét lại.

---

[Phần trước — Các anti-pattern phổ biến](11-anti-patterns.md) · [Mục lục chương](README.md)

[Phần tiếp theo — Checklist đánh giá Well-Architected](13-well-architected-checklist.md), trang PDF 417.
