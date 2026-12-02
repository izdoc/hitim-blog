# Hiệu năng ứng dụng Generative AI và Agentic AI

[Mục lục chương](README.md) · Trang PDF 460–469, đến trước “Performance testing”.

Hãy đo hiệu năng Generative AI và Agentic AI trên toàn bộ đường đi của request. Một yêu cầu có thể đi qua lớp API, runtime của ứng dụng hoặc agent, bộ dựng context, lớp retrieval, cache, lời gọi API của **foundation model** (mô hình nền tảng), bước kiểm tra đầu ra và bước streaming phản hồi. Chỉ cần một bước chậm, người dùng sẽ thấy cả tính năng phản hồi chậm.

Với Agentic AI, một request có thể kích hoạt nhiều lần gọi model, retrieval, gọi tool, kiểm tra phê duyệt và chuyển trạng thái workflow. Người dùng có thể phải đợi cả tác vụ nhiều bước hoàn tất. Hãy đo thời gian hoàn thành tác vụ, số bước của agent, độ trễ khi gọi tool, hành vi retry, thời gian chờ hàng đợi và thời gian chuyển cấp (**escalation**).

Trước khi tối ưu kiến trúc, hãy xác định trải nghiệm người dùng mong đợi. Chatbot trả lời một câu hỏi chính sách đơn giản có thể cần phản hồi trong vài giây. Agent điều tra sự cố có thể cần lâu hơn vì phải lấy runbook, kiểm tra dữ liệu giám sát và gọi tool vận hành. Trong cả hai trường hợp, hãy đo riêng thời gian phản hồi tương tác và thời gian để hoàn thành toàn bộ tác vụ.

![Hình 9.7 — Đường xử lý và hiệu năng của Generative AI và Agentic AI](hinh/9-7.jpeg)

*Hình 9.7 — User request đi qua API layer, runtime, context builder và foundation model API trước khi trả response. Runtime điều phối tool call. Context builder sử dụng retrieval và caching. Model routing chọn model phù hợp với tác vụ.*

Hiệu năng phụ thuộc vào toàn bộ kiến trúc bao quanh model. Mỗi giai đoạn có nguồn độ trễ và cách giảm độ trễ riêng.

### Độ trễ trên đường đi của request

- **User request.** Luồng bắt đầu khi người dùng gửi yêu cầu qua giao diện chat, giao diện workflow hoặc API. Độ trễ có thể xuất hiện ngay nếu phía client xử lý quá nhiều hoặc giao diện chờ đồng bộ một workflow chạy lâu. Hãy kiểm tra đầu vào sớm, hiển thị tiến độ và đưa tác vụ dài sang workflow bất đồng bộ.
- **API layer.** Lớp API xử lý xác thực, **throttling** (giới hạn lưu lượng), kiểm tra request và định tuyến. Độ trễ tăng khi kiểm tra identity, kiểm tra policy hoặc tích hợp API gateway chậm. Hãy giữ luồng xác thực gọn, cache metadata phân quyền có rủi ro thấp khi được phép, áp dụng throttling trước bước xử lý tốn tài nguyên và sớm chuyển request đến đúng runtime.
- **Runtime.** Runtime có thể là serverless function, dịch vụ chạy trong container, workflow engine hoặc agent runtime. Lớp này quản lý logic ứng dụng, lập kế hoạch, trạng thái và điều phối tool. Quá nhiều bước tuần tự, gọi tool lặp lại hoặc giữ trạng thái lớn trong bộ nhớ đều làm tăng độ trễ. Hãy chạy song song các bước độc lập, đặt timeout, lưu trạng thái bền vững bên ngoài model và hạn chế vòng lặp agent không cần thiết.
- **Tool calls.** Độ trễ có thể khó dự đoán do agent phụ thuộc vào API bên ngoài, SaaS, database, hệ thống ticket hoặc công cụ giám sát. Có thể dùng timeout, retry có **backoff**, **circuit breaker**, thao tác **idempotent** và gọi song song khi an toàn. Lời gọi tool rủi ro cao cần có workflow phê duyệt. Nếu người dùng chỉ cần đề xuất, hãy giữ bước phê duyệt ngoài **critical path** (đường xử lý quyết định thời gian phản hồi).
- **Context builder.** Bộ dựng context gom chỉ dẫn hệ thống, dữ liệu đầu vào của người dùng, memory, nội dung đã truy xuất và trạng thái workflow trước khi gọi model. Gửi quá nhiều context hoặc thực hiện quá nhiều bước tiền xử lý sẽ làm chậm hệ thống. Hãy rút gọn prompt, tóm tắt lịch sử dài, lọc nội dung truy xuất theo metadata và giữ phần liên quan đến tác vụ.
- **Retrieval.** Độ trễ đến từ tìm kiếm, lọc, xếp hạng (**ranking**), xếp hạng lại (**reranking**) và kiểm tra quyền trên các kho tri thức. Retrieval thiết kế kém có thể vừa chậm vừa lấy về context không phù hợp. Hãy dùng index hiệu quả, lọc theo metadata, dùng **hybrid search** khi hữu ích, thu hẹp tập ứng viên, tính trước embedding và đánh giá retrieval để cải thiện mức độ liên quan.
- **Caching.** Cache giúp giảm công việc lặp lại. Khi quy tắc nghiệp vụ cho phép, có thể cache văn bản chính sách ổn định, phần prompt dùng chung, bản tóm tắt, embedding, kết quả retrieval và phản hồi lặp lại. Rủi ro chính là context lỗi thời hoặc người dùng không có quyền xem. Hãy đặt thời hạn cache, dùng **cache key** có xét quyền truy cập và vô hiệu hóa mục cache khi nội dung nguồn thay đổi.
- **Model API call.** Lời gọi foundation model gồm gọi model, xử lý token và sinh đầu ra. Độ trễ phụ thuộc kích thước model, độ dài prompt và đầu ra, vị trí region, throttling và giới hạn dịch vụ. Hãy chọn model phù hợp, chuyển tác vụ đơn giản đến model nhanh hơn, giới hạn độ dài tối đa của đầu ra, dùng streaming và giữ prompt ngắn gọn.
- **Model routing.** Chuyển từng request đến model phù hợp nhất. Phân loại, định dạng hoặc tóm tắt đơn giản có thể dùng model nhỏ hơn hoặc nhanh hơn. Dành model lớn hơn cho suy luận phức tạp, tổng hợp hoặc quyết định có giá trị cao.
- **Response.** Giai đoạn này trả đầu ra theo luồng hoặc trả kết quả cuối cùng. Nếu ứng dụng đợi đủ toàn bộ câu trả lời mới hiển thị, người dùng sẽ cảm nhận rõ thời gian chờ. Có thể stream token, cập nhật từng phần tiến độ, tách đề xuất khỏi bước thực thi và thông báo khi tác vụ dài hoàn tất.

Hãy đặt **latency budget** (ngân sách độ trễ) cho từng giai đoạn. Chatbot hỗ trợ có thể cần phản hồi đầu tiên nhanh. Agent điều tra sự cố có thể cần thêm thời gian thu thập bằng chứng. Hãy đo toàn bộ luồng rồi tối ưu bước chậm nhất có ảnh hưởng đến trải nghiệm người dùng.

## Độ trễ trong kiến trúc multi-agent

Kiến trúc **multi-agent** có thể cải thiện chất lượng quyết định khi cần nhiều agent chuyên trách phối hợp, nhưng độ trễ cũng có thể tăng nhanh. Trong luồng single-agent, một agent có thể truy xuất context, gọi tool và tạo phản hồi. Trong luồng multi-agent, cùng yêu cầu đó có thể đi qua coordinator, nhiều agent chuyên trách, memory dùng chung, các bước đánh giá, xử lý bất đồng và người phê duyệt. Mỗi bước thêm vào có thể kéo theo độ trễ model, độ trễ gọi tool, thời gian chờ và chi phí điều phối.

Ví dụ, trợ lý xử lý sự cố IT có thể dùng một agent đọc log, một agent kiểm tra các lần triển khai gần đây, một agent lấy runbook và một coordinator tổng hợp phát hiện. Mỗi agent tập trung một việc nên đề xuất có thể tốt hơn. Nếu tất cả chạy tuần tự, người dùng có thể phải chờ quá lâu. Hãy xác định tác vụ nào có thể chạy song song và tác vụ nào phải chờ kết quả trước đó.

![Hình 9.8 — Kiến trúc độ trễ multi-agent](hinh/9-8.jpeg)

| Nhãn trong hình | Vai trò |
|---|---|
| User request / Coordinator | Tiếp nhận sự cố, yêu cầu hỗ trợ hoặc tác vụ nghiệp vụ. Coordinator lập kế hoạch và giao việc. |
| Log agent / Runbook agent | Kiểm tra log và trace, hoặc truy xuất các bước đã được phê duyệt. |
| Health agent / Risk agent | Kiểm tra metric và cảnh báo, hoặc xem xét chính sách và tác động. |
| Merge and evaluate / Response | So sánh bằng chứng, xử lý bất đồng và áp dụng quy tắc dừng. Trả kết quả tổng hợp, đề xuất hoặc hành động tiếp theo. |
| Shared state / Retrieval | Lưu trạng thái tác vụ và bằng chứng. Truy xuất chính sách, runbook và lịch sử. |
| Tools / Latency controls | Dùng API, công cụ giám sát và ticket. Kiểm soát bằng timeout, ngân sách và số lượt tối đa. |

*Hình 9.8 — Kiến trúc độ trễ multi-agent.*

Coordinator nhận request và phân việc (**fan-out**) cho các agent chuyên trách. Mỗi agent xử lý một phần việc rồi gửi bằng chứng về bước tổng hợp và đánh giá. Chạy song song có thể giảm độ trễ. Chạy tuần tự hoặc trao đổi quá nhiều có thể làm hệ thống chậm hơn. Để giữ khả năng phản hồi, hãy giảm context dùng chung, đặt timeout và số lượt tối đa, cache nội dung retrieval ổn định, và chuyển bất đồng chưa giải quyết được cho con người.

Rủi ro lớn nhất về độ trễ là các agent trao đổi không cần thiết. Nếu chúng liên tục hỏi lại, xem cùng bằng chứng hoặc tranh luận mà thiếu quy tắc dừng, workflow sẽ chậm và tốn chi phí. Hãy xác định vai trò, hợp đồng đầu vào và đầu ra, số lượt tối đa, timeout và đường chuyển cấp. Mỗi agent cần biết phần việc mình chịu trách nhiệm, bằng chứng phải trả và khi nào nên dừng.

Memory và context dùng chung cũng ảnh hưởng đến độ trễ. Gửi toàn bộ lịch sử hội thoại, tài liệu đã truy xuất và đầu ra của mọi tool cho từng agent khiến lời gọi model chậm và đắt hơn. Chỉ chuyển phần context agent cần. Ví dụ, agent bảo mật có thể cần log identity và quy tắc policy. Agent phụ trách độ tin cậy có thể cần metric, trace và lịch sử triển khai. Lọc context vừa giảm độ trễ vừa tăng mức độ liên quan.

Hãy thiết kế coordinator để tránh biến nó thành điểm nghẽn khiến mọi hành động phải chờ nhau. Trong nhiều trường hợp, coordinator có thể lập kế hoạch, chạy các agent độc lập song song, thu kết quả rồi thực hiện một bước tổng hợp hoặc đánh giá ngắn. Nếu các agent bất đồng và không giải quyết được, coordinator nên chuyển cấp thay vì kéo dài vòng trao đổi.

Có thể kết hợp chạy song song, giới hạn vòng lặp, giảm context, model routing, caching và workflow bất đồng bộ. Dùng model nhanh hơn cho phân loại, định tuyến và đánh giá đơn giản. Dành model lớn hơn cho việc cần suy luận sâu. Cache context ổn định như chính sách, runbook và thông tin đơn vị phụ trách dịch vụ. Với workflow chạy lâu, hãy stream tiến độ hoặc trả trạng thái tác vụ để người dùng không phải chờ đồng bộ.

Trên production, đo độ trễ từng bước. Theo dõi thời gian coordinator và agent chuyên trách, độ trễ gọi model, retrieval và tool, thời gian hàng đợi, số lượt agent, số lần retry và tổng thời gian hoàn thành tác vụ. Nhờ đó có thể tìm ra độ trễ đến từ model, tool, retrieval, thứ tự thực hiện workflow hay việc điều phối agent. Phần điều phối thêm chỉ đáng dùng khi cải thiện kết quả đủ để bù lại độ trễ tăng thêm.

## Các biện pháp kiểm soát hiệu năng cho Agentic AI

Hãy thiết kế các biện pháp giữ khả năng phản hồi ngay khi chuyển từ prototype lên production. Xác định nơi có thể phát sinh độ trễ, bước nào cần chạy đồng bộ, bước nào có thể chạy song song và tác vụ nào nên chuyển sang workflow bất đồng bộ.

- **Giới hạn kích thước context.** Prompt lớn, lịch sử hội thoại dài và quá nhiều tài liệu truy xuất làm model chậm hơn. Dùng lọc metadata, ranking, reranking và tóm tắt để giữ phần cần thiết trước khi gọi model. Trong multi-agent, chuyển context theo vai trò. Agent phân tích log có thể cần telemetry vận hành, còn agent rủi ro có thể cần chính sách và dữ liệu tác động. Context nhỏ hơn và đúng vai trò giúp giảm độ trễ và tăng chất lượng câu trả lời.
- **Dùng caching có cân nhắc.** Có thể cache kết quả retrieval ổn định, bản tóm tắt thường dùng, các phần system prompt, văn bản chính sách, embedding và phản hồi lặp lại khi quy tắc nghiệp vụ cho phép. **Semantic caching** hữu ích khi người dùng hỏi cùng ý bằng cách diễn đạt khác nhau. **Prompt caching** hữu ích khi nhiều request dùng chung một khối chỉ dẫn dài. Trong multi-agent, cache bằng chứng dùng chung như runbook, thông tin đơn vị phụ trách dịch vụ, đường chuyển cấp và bản tóm tắt chính sách để các agent không lặp lại cùng công việc retrieval.
- **Định tuyến đến đúng model.** Dùng model nhỏ hơn hoặc nhanh hơn cho phân loại, định tuyến, định dạng, tóm tắt đơn giản và nhận diện ý định. Dành model lớn hơn cho suy luận phức tạp, tổng hợp nhiều tài liệu hoặc workflow có giá trị cao. Các agent cũng có thể dùng model khác nhau. Ví dụ, router agent dùng model nhỏ, còn agent lập kế hoạch hay đánh giá dùng model mạnh hơn nếu cần suy luận sâu.
- **Chạy song song những bước độc lập khi an toàn.** Agent xử lý sự cố có thể cùng lúc lấy runbook, kiểm tra các lần triển khai gần đây và xem tín hiệu giám sát. Trong multi-agent, cho các agent chuyên trách chạy song song khi công việc độc lập. Coordinator sau đó tổng hợp đầu ra và xử lý bất đồng. Cách làm này chỉ giảm thời gian khi bước tổng hợp có phạm vi và điều kiện kết thúc rõ ràng.
- **Đặt timeout và giới hạn.** Tool, dịch vụ retrieval, lời gọi model hoặc agent chuyên trách chậm có thể làm cả workflow bị kẹt. Hãy đặt quy tắc timeout, giới hạn retry, số bước của agent, số lượt trao đổi giữa các agent và hành vi fallback. Nếu không kịp mục tiêu hiệu năng, agent có thể trả kết quả một phần, hỏi thêm, chuyển cấp hoặc đưa tác vụ sang workflow bất đồng bộ. Điều này đặc biệt quan trọng khi một agent chậm có thể giữ lại toàn bộ phản hồi.
- **Stream tiến độ.** Với phản hồi dài hoặc tác vụ nhiều bước, streaming giúp người dùng bắt đầu đọc hoặc thấy tiến độ khi hệ thống còn đang xử lý. Cách này hữu ích với tóm tắt tài liệu, điều tra sự cố, đánh giá di chuyển hệ thống và quy trình hỗ trợ khách hàng phức tạp. Coordinator có thể hiển thị các trạng thái như “đang lấy runbook”, “đang kiểm tra log”, “đang xem chính sách” và “đang chuẩn bị đề xuất”.

Hãy thiết kế các biện pháp này cùng nhau. Giảm context giúp model phản hồi nhanh hơn. Cache tránh xử lý lặp lại. Routing chọn đúng model, chạy song song giảm chờ, các giới hạn giữ workflow trong phạm vi và streaming giúp người dùng theo dõi tiến độ. Với multi-agent, việc phối hợp dễ trở thành nguồn độ trễ lớn nhất.

## Chỉ số hiệu năng của ứng dụng Agentic AI

Chỉ số thời gian phản hồi **end-to-end** chưa đủ để tìm nguồn chậm. Độ trễ có thể đến từ retrieval, model inference (suy luận của model), tool call, trạng thái workflow, điều phối agent hoặc người phê duyệt. Hãy gắn đo lường (**instrumentation**) ở từng giai đoạn để đội ngũ xác định đúng điểm nghẽn.

- **Retrieval latency.** Đo thời gian tìm kiếm, lọc, ranking, reranking và kiểm tra quyền truy cập nội dung. Foundation model mạnh vẫn cần đường retrieval nhanh và được tinh chỉnh. Độ trễ có thể tăng khi tài liệu nằm ở nhiều kho, thiếu metadata hoặc lọc quyền quá muộn. Theo dõi retrieval riêng với thời gian model để tinh chỉnh index, bộ lọc, cách chia đoạn (**chunking**) và logic xếp hạng.
- **Time to first token (TTFT).** Đo thời gian đến khi người dùng thấy phần đầu tiên của phản hồi. Chat và trợ lý tương tác có cảm giác nhanh hơn khi nội dung bắt đầu xuất hiện sớm. TTFT phụ thuộc kích thước prompt, model, hàng đợi, độ trễ mạng và throttling của nhà cung cấp. Streaming có thể cải thiện cảm nhận dù tổng thời gian hoàn thành giữ nguyên.
- **Total response time.** Đo từ lúc nhận yêu cầu đến khi trả câu trả lời cuối. Tính cả API routing, xử lý runtime, retrieval, model inference, kiểm tra đầu ra, định dạng, tạo trích dẫn và gửi phản hồi. Theo dõi theo từng use case, vì câu hỏi chính sách ngắn và phân tích sự cố dài cần mục tiêu khác nhau.
- **Tool-call latency.** Đo riêng từng lần gọi API, database, SaaS, workflow engine, hệ thống ticket hoặc công cụ giám sát để tìm dependency chậm. Chẳng hạn, agent xử lý sự cố có thể chậm vì API giám sát phản hồi lâu. Chỉ số cần tính thời gian request, retry, throttling, xác thực và phản hồi từ dịch vụ downstream.
- **Task completion time.** Đo toàn bộ workflow, gồm lập kế hoạch, retrieval, gọi tool, retry, phê duyệt, đánh giá, chuyển cấp và phản hồi cuối. Với multi-agent, đo thêm thời gian coordinator, agent chuyên trách, bước tổng hợp và xử lý bất đồng để xem lợi ích của việc phối hợp có xứng với độ trễ tăng thêm không.
- **p95 và p99 latency.** Theo dõi **tail latency** để thấy trải nghiệm của nhóm request phản hồi chậm nhất. Việc này đặc biệt quan trọng khi hệ thống phụ thuộc vào API bên ngoài, retrieval, nhà cung cấp model hoặc workflow agent nhiều bước. Xem p95 và p99 ở từng giai đoạn quan trọng. Số trung bình có thể trông tốt dù một nhóm người dùng vẫn gặp phản hồi rất chậm.
- **Queue time và throttling rate.** Queue time là thời gian request chờ trước khi bắt đầu xử lý. Throttling rate cho biết tần suất request bị làm chậm hoặc từ chối do giới hạn model, API, concurrency hoặc dịch vụ downstream. Theo dõi khi tải tăng hoặc nhiều agent gọi chung model hay tool. Nếu thời gian chờ tăng ở giờ cao điểm, hãy cân nhắc kiểm soát concurrency, ưu tiên request, model routing hoặc xử lý bất đồng bộ.
- **Agent step count và loop count.** Đo số bước cần để hoàn tất tác vụ. Số bước tăng có thể do kế hoạch kém, retrieval chưa tốt, kết quả tool thiếu rõ ràng hoặc agent tranh luận quá lâu. Đặt số bước và số lượt trao đổi tối đa. Nếu thường xuyên chạm giới hạn, workflow có thể cần định tuyến tốt hơn, hợp đồng tool rõ hơn hoặc chuyển cấp cho con người.
- **Cache hit ratio.** Đo tần suất hệ thống tái sử dụng prompt, bản tóm tắt, kết quả retrieval, embedding hoặc nội dung chính sách đã cache. Cache tốt giảm độ trễ và xử lý lặp. Cần theo dõi cả độ mới và tính đúng đắn của quyền truy cập để tránh trả context lỗi thời hoặc ngoài quyền.

Đo từng giai đoạn giúp xác định nên tinh chỉnh retrieval, giảm context, đổi model routing, chạy song song các agent, cải thiện tool hay chuyển tác vụ dài sang workflow bất đồng bộ. Các chỉ số cần có trên dashboard production và được xem lại khi phát hành, xử lý sự cố và lập kế hoạch năng lực.

---

[Phần trước — Hiệu năng ứng dụng di động](06-hieu-nang-ung-dung-di-dong.md) · [Mục lục chương](README.md) · [Phần tiếp theo — Kiểm thử hiệu năng](08-kiem-thu-hieu-nang.md)
