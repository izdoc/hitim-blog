# Các pattern thiết kế context, state và memory

[Mục lục chương](README.md) · Nguồn: trang PDF 387–393, từ “Context, state, and memory design patterns” đến trước “Tool, API, and agent protocol integration”.

Các pattern **context, state và memory** xác định cách agent truy xuất, lưu trữ, chia sẻ, tóm tắt và xóa thông tin. Chúng rất quan trọng vì hành vi agent phụ thuộc nhiều vào context. Nếu context sai, lỗi thời, quá nhiều hoặc nhạy cảm, agent có thể đưa ra đề xuất kém chất lượng hoặc quyết định không an toàn.

Cần xem memory là một phần của kiến trúc ứng dụng. Model có thể dùng context để suy luận, nhưng kiến trúc phải quyết định thông tin nào được truy xuất, state nào được lưu, ai được truy cập, giữ trong bao lâu và có thể audit hoặc xóa bằng cách nào. Điều này đặc biệt quan trọng trong bảo hiểm, ngân hàng, y tế và hệ thống khu vực công, nơi yêu cầu privacy, retention và audit rất nghiêm ngặt. Hình sau mô tả pattern context, state và memory cho trợ lý xử lý yêu cầu bồi thường bảo hiểm trên AWS.

![Hình 8.6 — Context, state và memory cho trợ lý xử lý yêu cầu bồi thường bảo hiểm](hinh/8-6.jpeg)

*Hình 8.6 — Context, state, and memory for an insurance claim assistant.*

| Nhãn trong hình | Tiếng Việt |
|---|---|
| Identity context — User, role, and claim access | Context danh tính — người dùng, vai trò và quyền truy cập hồ sơ bồi thường |
| Agent runtime — Amazon Bedrock AgentCore | Môi trường thực thi agent — Amazon Bedrock AgentCore |
| Foundation model — Amazon Bedrock | Mô hình nền tảng — Amazon Bedrock |
| Policy knowledge — OpenSearch and S3 claim docs | Tri thức về hợp đồng bảo hiểm — OpenSearch và tài liệu bồi thường trên S3 |
| Shared case memory — Claim evidence and reviewer notes | Memory dùng chung của hồ sơ — bằng chứng bồi thường và ghi chú của người đánh giá |
| Session state — Active claim task in DynamoDB | Trạng thái phiên — tác vụ bồi thường đang xử lý trong DynamoDB |
| Relationship memory — Customer, policy, vehicle, provider | Memory về quan hệ — khách hàng, hợp đồng bảo hiểm, phương tiện, nhà cung cấp |
| Security controls — KMS encryption and access rules | Kiểm soát bảo mật — mã hóa KMS và quy tắc truy cập |
| Audit history — CloudTrail records memory use | Lịch sử kiểm toán — CloudTrail ghi nhận việc sử dụng memory |
| authorized request / invoke / retrieve / evidence | request đã được cấp quyền / gọi / truy xuất / bằng chứng |
| store current state / case state / relationships | lưu trạng thái hiện tại / trạng thái hồ sơ / các quan hệ |
| protect / access events / history | bảo vệ / event truy cập / lịch sử |

Hình 8.6 bắt đầu bằng identity context, gồm người dùng, role và quyền truy cập claim. Agent runtime dùng **Amazon Bedrock AgentCore**, gọi **Amazon Bedrock** để truy cập model. Tri thức về hợp đồng bảo hiểm được truy xuất từ nguồn đã phê duyệt như **Amazon OpenSearch Service** và **Amazon S3**. **Amazon DynamoDB** lưu workflow state đang hoạt động; **governed case memory** giữ bằng chứng, ghi chú đánh giá, chi tiết được trích xuất và lịch sử quyết định.

Graph store như **Amazon Neptune** có thể biểu diễn quan hệ giữa khách hàng, hợp đồng bảo hiểm, phương tiện, nhà cung cấp và các yêu cầu bồi thường trước đây. **AWS Key Management Service (AWS KMS)** cùng access policy bảo vệ context và memory. CloudTrail ghi hoạt động AWS API được hỗ trợ; truy cập, quyết định và thay đổi ở cấp ứng dụng cần audit record riêng.

Sơ đồ thể hiện context và memory mà trợ lý có thể sử dụng. Trong quy trình bồi thường hoàn chỉnh, **workflow orchestrator** phối hợp tạo claim, tải ảnh, thu thập báo giá sửa chữa, kiểm tra hợp lệ và human review. Nó gọi agent runtime khi một bước cần hiểu tài liệu hoặc phân tích hồ sơ. Hệ thống quản lý bồi thường vẫn là **source of truth** về trạng thái claim.

Kiến trúc giúp tách các loại memory thay vì dồn tất cả vào một context window lớn. Ví dụ, trợ lý có thể cần quy tắc hợp đồng bảo hiểm, ảnh thiệt hại đã tải lên, báo giá sửa chữa, lịch sử bồi thường, trao đổi với khách hàng và ghi chú đánh giá. Một phần là task state tồn tại ngắn hạn; một phần là case memory dài hạn; một phần là context về quan hệ. Một phần là dữ liệu nhạy cảm cần giảm thiểu, mã hóa hoặc xóa theo retention rule. Solutions architect cần xác định rõ các ranh giới để memory duy trì tính liên tục mà không trở thành kho dữ liệu thiếu quản lý.

## Session state pattern

**Session state** lưu trạng thái hội thoại hoặc tác vụ hiện tại. Nó có thể gồm mục tiêu người dùng, bước đã hoàn tất, lựa chọn đã chọn, phê duyệt đang chờ, bằng chứng tạm thời và trạng thái workflow hiện tại. Session state giúp agent tiếp tục tác vụ mà không yêu cầu người dùng nhắc lại thông tin.

Ví dụ, trợ lý onboarding nhân viên có thể nhớ nhân viên đã xác minh identity, chọn laptop và gửi yêu cầu manager approval. Bước tiếp theo tiếp tục từ state hiện tại. Trong workflow bồi thường bảo hiểm, agent có thể nhớ claim đã được tạo, ảnh đã được tải lên nhưng vẫn thiếu báo giá sửa chữa. Hệ thống cần lưu state này trong **durable store**, không chỉ trong context window của model.

Cần xác định thông tin nào thuộc session state và thời gian tồn tại. Giảm thiểu dữ liệu nhạy cảm; state tạm thời cần hết hạn khi không còn cần thiết. Session state phục vụ workflow đang hoạt động, không nên trở thành memory store vĩnh viễn.

## Short-term và long-term memory patterns

Phân biệt **short-term memory** và **long-term memory** là cách thực tế nhất để suy nghĩ về memory trong ứng dụng agentic AI. Short-term memory giúp agent quản lý phiên hiện tại hoặc tác vụ đang hoạt động. Long-term memory giúp ghi nhớ thông tin hữu ích qua nhiều phiên. Phân biệt này quan trọng vì các thông tin khác nhau không nên được lưu cùng cách hoặc giữ cùng thời hạn.

Short-term memory tương tự **working memory** trong application workflow. Nó có thể gồm mục tiêu hiện tại, context hội thoại gần đây, lựa chọn đã chọn, bằng chứng đã truy xuất, phê duyệt đang chờ và task state hiện tại. Chẳng hạn, trong workflow bồi thường, short-term memory ghi nhận khách đã tải ảnh thiệt hại, đang chờ báo giá sửa chữa và claim đang chờ kiểm tra tài liệu. Nhờ đó agent tiếp tục hội thoại mà không hỏi lại thông tin.

Short-term memory giữ context cần cho tương tác hiện tại hoặc tác vụ đang hoạt động, gồm message gần đây, bước còn chờ và bằng chứng tạm thời. Long-term memory giữ thông tin được phê duyệt để agent tiếp tục công việc qua nhiều phiên, như tóm tắt hồ sơ, quyết định trước đây và tham chiếu tài liệu đã nộp. Mỗi loại cần quy tắc riêng về access, retention và deletion. Hình dưới thể hiện cả hai trong ứng dụng agentic AI.

![Hình 8.7 — Short-term và long-term memory cho trợ lý bồi thường bảo hiểm](hinh/8-7.jpeg)

*Hình 8.7 — Short-term and long-term memory for an insurance claim assistant.*

| Nhãn trong hình | Tiếng Việt |
|---|---|
| Identity context — User, role, and access scope | Context danh tính — người dùng, role và phạm vi truy cập |
| Agent runtime — Amazon Bedrock AgentCore | Môi trường thực thi agent — Amazon Bedrock AgentCore |
| Foundation model — Amazon Bedrock | Mô hình nền tảng — Amazon Bedrock |
| Trusted knowledge — OpenSearch Service and S3 | Tri thức đáng tin cậy — OpenSearch Service và S3 |
| Short-term memory — Current session and task state | Bộ nhớ ngắn hạn — phiên và task state hiện tại |
| Long-term memory — Approved summaries across sessions | Bộ nhớ dài hạn — bản tóm tắt được phê duyệt dùng qua nhiều phiên |
| Semantic memory — Facts, policies, and product knowledge | Bộ nhớ ngữ nghĩa — sự kiện thực tế, chính sách và tri thức sản phẩm |
| Episodic memory — Past cases, incidents, and outcomes | Bộ nhớ theo sự kiện — hồ sơ, sự cố và kết quả trước đây |
| Procedural memory — Approved runbooks and task steps | Bộ nhớ quy trình — runbook và các bước tác vụ được phê duyệt |
| Governance controls — KMS, retention, audit, deletion | Kiểm soát quản trị — KMS, lưu giữ, kiểm toán và xóa |
| authorized context / invoke / retrieve / approved summary | context đã được cấp quyền / gọi / truy xuất / bản tóm tắt đã được phê duyệt |
| store active state / promote only if useful / protect and retain | lưu trạng thái đang hoạt động / chỉ chuyển sang bộ nhớ dài hạn nếu hữu ích / bảo vệ và lưu giữ |
| facts / events / how-to | kiến thức thực tế / sự kiện / cách thực hiện |

Hình 8.7 thu hẹp kiến trúc trước vào **memory lifecycle**. Trong workflow bồi thường, khách có thể quay lại hỏi về claim đã tạo, hỏi về tài liệu đã nộp hoặc đổi cơ sở sửa chữa đã chọn. Long-term memory giúp trợ lý lấy lại context trước đó mà không yêu cầu khách nhắc lại. Trợ lý vẫn phải lấy trạng thái claim hiện tại và thực hiện thay đổi qua **claims system of record**.

Short-term memory giữ claim state đang hoạt động, tài liệu đã tải lên, hành động đang chờ và bằng chứng tạm thời. Long-term memory giữ thông tin được phép qua nhiều phiên, như tóm tắt hồ sơ đã được review, sở thích khách hàng và mẫu hình từ hồ sơ trước. Relationship memory kết nối khách hàng, hợp đồng bảo hiểm, phương tiện, đơn vị sửa chữa và các claim trước. Mỗi store cần giữ liên kết nguồn, có access control, retention, bảo vệ dữ liệu và audit ở cấp ứng dụng phù hợp.

Không nên xem memory là một store duy nhất để agent lưu mọi thứ. Short-term memory cần giới hạn trong tác vụ đang hoạt động và hết hạn khi workflow không còn cần. Long-term memory chỉ lưu thông tin hữu ích, được phép và đã được review. Trong nhiều trường hợp, nên lưu tóm tắt và tham chiếu thay cho dữ liệu nhạy cảm thô. Cách này giảm rủi ro privacy mà vẫn giữ được tính liên tục hữu ích.

Long-term memory có thể chia tiếp thành **semantic**, **episodic** và **procedural memory**. Semantic memory lưu sự kiện thực tế và tri thức, như quy tắc chính sách, tài liệu sản phẩm, runbook và thông tin service ownership. Episodic memory lưu sự kiện hoặc hồ sơ quá khứ như incident trước, lịch sử claim hoặc tương tác hỗ trợ. Procedural memory lưu cách thực hiện tác vụ, như bước troubleshooting được phê duyệt, quy trình review claim hoặc hướng dẫn onboarding.

Ví dụ, IT operations agent dùng semantic memory để biết ai phụ trách service, episodic memory để xem incident trước và procedural memory để thực hiện restart runbook. Trong bảo hiểm, semantic memory có thể chứa điều khoản hợp đồng; episodic memory chứa event của claim trước; procedural memory quy định cách kiểm tra tài liệu và chuyển phê duyệt. Mỗi loại có nhu cầu governance riêng: runbook cần versioning, lịch sử incident cần retention, sở thích khách hàng cần privacy control, dữ liệu ownership cần được cập nhật.

Solutions architect cần xác định ranh giới memory trước khi triển khai: agent được nhớ gì, vì sao cần nhớ, lưu ở đâu, ai được truy cập, giữ bao lâu và xóa thế nào. Cũng cần tách memory khỏi **system of record**. Nền tảng bồi thường vẫn là source of truth về claim status; hệ thống tài khoản khách hàng vẫn là source of truth về chi tiết hợp đồng. Agent memory hỗ trợ tính liên tục và suy luận, nhưng quyết định quan trọng vẫn phải được kiểm chứng qua hệ thống đáng tin cậy trước khi hành động.

## Shared memory hoặc blackboard pattern

**Blackboard pattern** cung cấp shared workspace để nhiều agent hoặc workflow component đọc và ghi thông tin tác vụ. Nó hữu ích khi nhiều agent đóng góp bằng chứng cho cùng hồ sơ. Shared memory cần có cấu trúc, versioning và governance.

Ví dụ, trong workflow bồi thường, intake agent lưu chi tiết claim, document agent lưu báo giá sửa chữa được trích xuất, fraud agent lưu tín hiệu rủi ro và approval agent lưu đề xuất cuối. Blackboard cho reviewer một nơi chung để xem hồ sơ và hiểu quyết định được hình thành thế nào.

Cần định nghĩa **field ownership**. Nếu mọi agent đều ghi đè mọi field, state có thể thiếu nhất quán. Cần lưu timestamp, tham chiếu nguồn, chỉ báo độ tin cậy và lịch sử thay đổi. Shared memory hỗ trợ cộng tác nhưng vẫn phải kiểm soát cập nhật.

## Context compaction pattern

**Context compaction** tóm tắt hoặc tổ chức lại context để agent tiếp tục làm việc mà không phải mang theo mọi chi tiết thô. Pattern hữu ích với workflow dài, tài liệu lớn hoặc context window của model có giới hạn.

Ví dụ, incident response agent xử lý hàng trăm dòng log và monitoring event. Thay vì gửi toàn bộ dữ liệu thô trong mỗi model call, hệ thống tạo tóm tắt có cấu trúc gồm tín hiệu chính, timestamp, service bị ảnh hưởng và liên kết đến bằng chứng thô. Trong workflow bồi thường, hệ thống tóm tắt tài liệu sửa chữa dài nhưng giữ liên kết file gốc.

Compaction phải bảo toàn bằng chứng. Tóm tắt cải thiện hiệu quả, nhưng hệ thống cần giữ tham chiếu dữ liệu gốc. Nếu quyết định bị chất vấn về sau, reviewer cần xem được bằng chứng nguồn. Cũng phải đánh giá độ chính xác của tóm tắt vì bản tóm tắt kém có thể khiến agent hiểu sai.

## Knowledge graph context pattern

**Knowledge graph pattern** biểu diễn entity và relationship có ý nghĩa với quyết định. Nó kết nối khách hàng, sản phẩm, ứng dụng, service, database, chính sách, người phụ trách, incident, claim, nhà cung cấp và dependency. Pattern hữu ích khi agent cần suy luận qua quan hệ thay vì chỉ truy xuất tài liệu.

Ví dụ, operations agent dùng knowledge graph để hiểu database cluster hỗ trợ payment service, payment service hỗ trợ checkout và checkout ảnh hưởng doanh thu. Trong bồi thường bảo hiểm, graph kết nối khách hàng, hợp đồng bảo hiểm, phương tiện, đơn vị sửa chữa, claim trước và tài liệu claim. Nhờ đó agent hiểu context và xác định thông tin thiếu hoặc mâu thuẫn.

Knowledge graph chỉ hữu ích khi được duy trì. Cần theo dõi nguồn dữ liệu, tần suất cập nhật, độ tin cậy và người chịu trách nhiệm. Graph lỗi thời có thể dẫn tới impact analysis sai hoặc đề xuất không chính xác. Solutions architect cần xem knowledge graph là **governed data product**, thay vì một database phụ dành cho agent.

---
[Trước: Multi-agent coordination](05-multi-agent.md) · [Mục lục chương](README.md)

[Tiếp: Tool, API, and agent protocol integration](07-tool-api-protocol.md), trang PDF 393.
