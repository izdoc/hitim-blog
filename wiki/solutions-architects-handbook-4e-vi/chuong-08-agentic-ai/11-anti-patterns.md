# Các anti-pattern phổ biến trong kiến trúc Agentic AI

[Mục lục chương](README.md) · Trang PDF 411–413, đến trước mục “Putting the patterns together”.

Các **anti-pattern** giúp bạn nhận ra những thiết kế thoạt nhìn có vẻ đơn giản nhưng tiềm ẩn rủi ro lâu dài khi đưa vào production. Nhiều sự cố trong hệ thống Agentic AI xảy ra vì kiến trúc giao quá nhiều trách nhiệm cho model, trong khi thiếu cơ chế kiểm soát state, tool, memory, evaluation và governance. Chất lượng của foundation model chỉ là một phần của vấn đề. Là solutions architect, bạn cần nhận diện các anti-pattern này sớm, đặc biệt trước khi cho agent truy cập dữ liệu thật của khách hàng, hệ thống doanh nghiệp hoặc workflow nghiệp vụ.

## Prompt-only agent

**Prompt-only agent** chủ yếu dựa vào chỉ dẫn trong prompt. Cách này có thể hoạt động tốt trong bản demo vì phạm vi tác vụ hẹp, dữ liệu đơn giản và câu trả lời dự kiến dễ kiểm tra. Workflow doanh nghiệp còn đòi hỏi agent truy xuất context đáng tin cậy, tuân thủ policy, gọi tool, lưu state hoặc tạo bằng chứng kiểm toán.

Một agent hỗ trợ khách hàng chỉ dựa vào prompt có thể giải thích chính sách hoàn tiền rất tự tin, dù chưa biết phiên bản mới nhất của chính sách, khách hàng có đủ điều kiện hay không, những dấu hiệu gian lận hoặc quy tắc phê duyệt. Hãy bổ sung retrieval để lấy tri thức đã được phê duyệt, workflow state để kiểm soát quy trình, tool gateway để giới hạn hành động được phép và observability để giám sát. Prompt vẫn quan trọng và là một phần của kiến trúc tổng thể.

## One giant agent

**One giant agent** cố xử lý mọi tác vụ, domain, tool, policy và workflow. Ban đầu, thiết kế này có vẻ tiện vì chỉ cần xây dựng một agent. Tuy nhiên, nó nhanh chóng trở nên khó kiểm thử, bảo mật, giám sát và cải tiến. Một thay đổi nhỏ ở một nơi có thể ảnh hưởng đến các workflow không liên quan, làm phạm vi ảnh hưởng (**blast radius**) quá lớn.

Hãy hình dung một agent IT doanh nghiệp xử lý cả đặt lại mật khẩu, phân loại sự cố (incident triage), phê duyệt quyền truy cập, rà soát triển khai và điều tra bảo mật. Agent này sẽ khó quản trị. Hãy tách các chức năng lập kế hoạch, thực thi, retrieval, memory, policy checks, evaluation và truy cập tool. Chỉ bổ sung agent chuyên trách khi việc tách domain mang lại lợi ích rõ ràng, chẳng hạn tách rà soát bảo mật khỏi ứng phó sự cố, hoặc tách hỗ trợ thanh toán khỏi điều tra gian lận.

## Truy cập trực tiếp hệ thống doanh nghiệp (Direct access to enterprise systems)

Truy cập trực tiếp là khi agent có thể gọi database, API, nền tảng SaaS hoặc hệ thống vận hành mà thiếu một lớp kiểm soát truy cập. Cách này có thể bỏ qua bảo mật ứng dụng, kiểm tra quy tắc nghiệp vụ, workflow phê duyệt và cơ chế kiểm toán. Khi đó, cũng khó chứng minh agent đã làm gì và vì sao.

Agent tài chính cần tránh cập nhật trực tiếp bản ghi thanh toán hoặc thông tin ngân hàng của nhà cung cấp. Hãy cung cấp các hành động có phạm vi hẹp và đã được phê duyệt qua tool gateway hoặc API gateway có kiểm soát, chẳng hạn “tra cứu trạng thái hóa đơn”, “chuẩn bị hồ sơ ngoại lệ thanh toán” hoặc “gửi yêu cầu phê duyệt”. Kiểm tra dữ liệu đầu vào, kiểm soát quyền (authorization), che các trường nhạy cảm, áp dụng rate limit và ghi log mọi lời gọi.

## Memory thiếu quản trị (Unmanaged memory)

**Unmanaged memory** lưu thông tin mà thiếu quy định rõ về mục đích, thời hạn lưu giữ, quyền truy cập hoặc cách xóa. Điều này có thể gây rủi ro về quyền riêng tư, khiến context lỗi thời và dẫn đến quyết định sai. Hãy kiểm soát memory để nó không trở thành một cơ sở dữ liệu ngoài tầm quản lý (**shadow database**) bên cạnh các hệ thống lưu bản ghi chính thức (**systems of record**).

Giả sử một agent phụ trách customer success ghi nhớ rằng một khách hàng có nguy cơ không gia hạn trong quý trước. Nếu tình hình đã thay đổi, memory lỗi thời có thể khiến agent đề xuất cách tương tác không phù hợp. Hãy phân loại thông tin theo mục đích, phân biệt session state, long-term memory, bản tóm tắt, tham chiếu nguồn và systems of record. Áp dụng quy định về lưu giữ, quyền truy cập, rà soát và xóa.

## Thiếu vòng lặp đánh giá (No evaluation loop)

Hệ thống thiếu **evaluation loop** có thể chạy tốt hôm nay nhưng gặp lỗi ngày mai khi prompt, model, nội dung truy xuất, policy hoặc tool thay đổi. Đây là một trong những rủi ro production phổ biến nhất của Agentic AI vì hành vi của hệ thống có thể thay đổi ngay cả khi mã ứng dụng gần như giữ nguyên.

Khi thêm chính sách hoàn tiền mới vào knowledge base, hãy kiểm thử agent hỗ trợ cả trước và sau khi phát hành. Quy trình phát hành cần tích hợp kiểm thử theo kịch bản (**scenario tests**), kiểm thử đối kháng (**adversarial tests**), kiểm tra chất lượng retrieval, xác thực tool call, human review, giám sát production và kiểm tra hồi quy.

## Trao đổi giữa các agent thiếu kiểm soát (Uncontrolled multi-agent chat)

**Uncontrolled multi-agent chat** cho phép các agent trao đổi với nhau khi vai trò, ngân sách, quy tắc dừng, yêu cầu về bằng chứng hoặc trách nhiệm ra quyết định chưa được xác định rõ. Cách này có thể tốn kém, chậm và khó debug. Nó cũng có thể tạo cảm giác rằng quyết định đã được xem xét, vì các agent có vẻ đang “thảo luận” nhưng không lưu bằng chứng để giải trình.

Một nhóm agent có thể tranh luận về mức độ an toàn của một thay đổi trên production. Nếu thiếu bằng chứng và chưa xác định agent nào có thẩm quyền quyết định cuối cùng, kết quả sẽ khó tin cậy. Hãy dùng các pattern có cấu trúc như **supervisor-worker**, **handoff**, **mediator** hoặc **agent council**. Xác định rõ input contract, output schema, timeout, giới hạn lượt trao đổi, yêu cầu về bằng chứng và quy tắc chuyển cấp (**escalation**).

## Agent phát triển tràn lan (Agent sprawl)

**Agent sprawl** xảy ra khi nhiều team tạo agent mà thiếu registry dùng chung, mô hình phân định trách nhiệm (**ownership model**), danh mục tool, khung policy hoặc quy trình quản lý vòng đời. Theo thời gian, tổ chức có thể mất dấu những agent đang tồn tại, dữ liệu nào chúng truy cập, tool nào chúng có thể gọi và ai chịu trách nhiệm về hành vi của chúng.

Ví dụ, các team hỗ trợ khách hàng, tài chính, mua sắm và IT đều có thể tạo agent gọi cùng một hệ thống ticketing hoặc hệ thống quản lý quan hệ khách hàng (**CRM**) theo những cách khác nhau. Điều này làm tăng rủi ro bảo mật và khiến vận hành phức tạp hơn. Mô hình agent platform có thể cung cấp registry, phân công owner, duy trì danh mục tool được phê duyệt, quản lý policy, đặt tiêu chuẩn evaluation, hỗ trợ observability, versioning và có quy trình ngừng sử dụng agent.

Kiến trúc Agentic AI cần có ranh giới rõ ràng, tool được kiểm soát, memory được quản trị, workflow state, evaluation và người chịu trách nhiệm vận hành. Tránh các anti-pattern ngay từ đầu giúp bạn tiến nhanh hơn về sau, vì hệ thống dễ kiểm thử, bảo mật, giám sát và cải tiến hơn.

Phần tiếp theo kết hợp các pattern cốt lõi của chương thành một kiến trúc hoàn chỉnh từ đầu đến cuối.

---

[Phần trước — Ứng dụng Agentic AI theo từng ngành](10-industry-use-cases.md) · [Mục lục chương](README.md)

[Tiếp — Kết hợp các pattern](12-putting-patterns-together.md), trang PDF 413.
