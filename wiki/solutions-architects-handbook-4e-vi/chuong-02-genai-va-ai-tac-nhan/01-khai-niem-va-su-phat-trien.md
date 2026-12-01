# Khái niệm AI tạo sinh và quá trình phát triển của hệ thống AI

[Nội dung chương](README.md) · Trang PDF gốc 84–89

## Mở đầu

Khi thiết kế ứng dụng doanh nghiệp hiện đại, bạn cần xem AI tạo sinh là một phần của kiến trúc ứng dụng. Bạn phải quyết định cách hệ thống nhận prompt, truy xuất ngữ cảnh doanh nghiệp, bảo vệ dữ liệu nhạy cảm, kiểm soát quyền truy cập mô hình, kiểm chứng câu trả lời, giám sát sử dụng, quản lý chi phí và đưa con người vào quy trình khi đầu ra ảnh hưởng quyết định kinh doanh.

Kiến trúc sư cần thiết kế hệ thống có thể tạo nội dung, truy xuất ngữ cảnh đáng tin cậy, sử dụng công cụ và hoạt động an toàn trong các ràng buộc quản trị. Chương này tập trung vào bài toán kiến trúc đó. Bạn sẽ xem xét AI tạo sinh và AI tác nhân từ góc nhìn kiến trúc sư giải pháp, tập trung vào thiết kế ứng dụng doanh nghiệp.

Chương xây dựng nền tảng về **AI tạo sinh — Generative AI, GenAI** và **AI tác nhân — Agentic AI**. Bạn sẽ hiểu AI tác nhân khác ứng dụng GenAI đơn giản hay tác nhân AI cơ bản như thế nào. Mục tiêu là giúp bạn quyết định khi nào hệ thống hỏi–đáp đơn giản đã đủ, khi nào tự động hóa bằng công cụ hữu ích và khi nào cần hành vi tác nhân vì quy trình có mục tiêu, lập kế hoạch, trạng thái, bộ nhớ, quyền công cụ, phê duyệt của con người.

Hãy đọc chương này như cầu nối giữa khái niệm AI với kiến trúc giải pháp. Trọng tâm là thiết kế hệ thống doanh nghiệp sử dụng mô hình nền tảng một cách an toàn, tin cậy, hiệu quả chi phí. Các chương sau sẽ đi sâu vào nguyên tắc kiến trúc AI tác nhân, mẫu thiết kế, bảo mật, độ tin cậy, vận hành và tối ưu chi phí.

Các chủ đề của chương gồm các nội dung sau.

- AI tạo sinh là gì?
- Quá trình phát triển của hệ thống AI.
- Những khối thành phần chính của kiến trúc ứng dụng GenAI.
- Các kiến trúc mô hình GenAI phổ biến.
- Tình huống doanh nghiệp tạo nội dung, tri thức bằng RAG.
- Rủi ro GenAI và biện pháp giảm thiểu trong kiến trúc.
- AI tác nhân là gì?
- So sánh GenAI, tác nhân AI và AI tác nhân.

Chúng ta bắt đầu với nền tảng kiến trúc để thiết kế hệ thống GenAI, AI tác nhân có trách nhiệm.

## AI tạo sinh là gì?

GenAI đã có mặt trong nhiều công cụ số. Kiến trúc sư cần hiểu cách prompt, token, suy luận mô hình, ngữ cảnh, bảo mật và xử lý câu trả lời kết hợp trong kiến trúc doanh nghiệp, bên cạnh trải nghiệm người dùng.

Dù công cụ đã phổ biến, bạn đã từng dừng lại để nghĩ AI tạo sinh thực sự là gì, hoạt động thế nào ở mức cơ bản chưa?

AI tạo sinh là các hệ thống AI tạo nội dung mới như văn bản, hình ảnh, mã nguồn, âm thanh, video hoặc câu trả lời có cấu trúc. Hệ thống học máy truyền thống thường phân loại, dự đoán hoặc phát hiện mẫu cho một tác vụ cụ thể. GenAI có thể tạo đầu ra mới dựa trên prompt và ngữ cảnh nhận được.

Bạn sẽ thường nghe **LLM — Large Language Model**, mô hình ngôn ngữ lớn, và **FM — Foundation Model**, mô hình nền tảng. LLM thường là một loại FM tập trung vào ngôn ngữ. FM là mô hình được huấn luyện trước trên dữ liệu rộng, có thể thích ứng với nhiều tác vụ. Một số FM chỉ xử lý văn bản, số khác đa phương thức, có thể xử lý hình ảnh, âm thanh, video hoặc đầu vào có cấu trúc tùy cách huấn luyện và cách nhà cung cấp cho phép sử dụng.

| Khía cạnh | Mô hình ngôn ngữ lớn, LLM | Mô hình nền tảng, FM |
|---|---|---|
| Định nghĩa | Mô hình lớn được huấn luyện chủ yếu để hiểu, tạo ngôn ngữ. | Mô hình cơ sở lớn, được huấn luyện trên dữ liệu rộng và có thể thích ứng với nhiều tác vụ tiếp theo. |
| Trọng tâm chính | Tác vụ ngôn ngữ như tạo văn bản, tóm tắt, hỏi đáp. | Khả năng đa dụng trên nhiều lĩnh vực và tác vụ. |
| Loại dữ liệu | Chủ yếu văn bản và mã nguồn. | Văn bản và trong nhiều trường hợp cả hình ảnh, âm thanh, video. |
| Đầu vào, đầu ra | Chủ yếu văn bản vào, văn bản ra. | Có thể hỗ trợ nhiều loại đầu vào, đầu ra tùy mô hình. |
| Ứng dụng doanh nghiệp điển hình | Chatbot, tóm tắt tài liệu, soạn email, hỗ trợ viết mã. | Các ứng dụng LLM cùng tình huống đa phương thức như phân tích ảnh, xử lý lời nói, hiểu video. |
| Quan hệ | Thường là một loại FM tập trung ngôn ngữ. | Nhóm bao quát, gồm LLM và các mô hình lớn được huấn luyện trước khác. |
| Tác động kiến trúc | Tích hợp đơn giản hơn, thường qua API văn bản. | Cần xem xét rộng hơn về dữ liệu, xử lý đa phương thức. |
| Điều cần nhớ với kiến trúc sư | Dùng khi giải pháp chủ yếu cần xử lý văn bản thông minh như chat, tóm tắt, hỗ trợ mã, với tích hợp và kiến trúc đơn giản hơn. | Dùng khi cần nền tảng hỗ trợ nhiều kiểu dữ liệu, phạm vi ứng dụng rộng hơn, phát triển lên hệ thống đa phương thức hoặc tác nhân. |

*Bảng 2.1 — So sánh LLM và FM.*

Khi thiết kế, cần xem cách GenAI tương tác với người dùng, hệ thống. Hệ thống GenAI phản hồi linh hoạt theo prompt, ngữ cảnh, lịch sử hội thoại. Nhờ vậy, chúng thích ứng tốt và phù hợp nhiều tình huống doanh nghiệp.

Ở góc độ kiến trúc, hãy xem GenAI là năng lực của nền tảng. Giải pháp production thường gồm quyền truy cập mô hình, điều phối prompt, truy xuất, kiểm soát bảo mật, đánh giá, khả năng quan sát và quản lý chi phí.

Nói đơn giản, GenAI đưa hệ thống từ khả năng “phân tích thông tin” sang “tạo thông tin”. Thay đổi này là nền tảng cho nhiều trải nghiệm số hiện đại, khiến GenAI trở thành chủ đề quan trọng đối với kiến trúc sư giải pháp.

## Vì sao GenAI quan trọng với kiến trúc sư giải pháp?

Bạn cần chuyển sự quan tâm của doanh nghiệp thành lựa chọn thiết kế thực tế. Giá trị đến từ kết nối mô hình với đúng dữ liệu, quy trình, trải nghiệm người dùng, cơ chế quản trị, cùng năng lực của mô hình.

Ví dụ, ngân hàng muốn có trợ lý chính sách cần truy cập tài liệu đã phê duyệt, lọc theo định danh, log kiểm toán, con người rà soát câu trả lời thuộc phạm vi quản lý. Công ty thương mại điện tử muốn nội dung sản phẩm cá nhân hóa phải thiết kế cho tốc độ phản hồi, an toàn thương hiệu, độ mới danh mục và chi phí mỗi lần tạo nội dung.

Mỗi động lực kinh doanh cần gắn với quyết định kiến trúc. Nếu mục tiêu là năng suất nhân viên, bạn có thể cần RAG, tìm kiếm doanh nghiệp, truy cập tài liệu và lọc quyền. Nếu mục tiêu là trải nghiệm khách hàng, cần thiết kế độ trễ, phương án dự phòng, chất lượng phản hồi và chuyển cấp xử lý. Nếu mục tiêu là tự động hóa, cần quyền công cụ, trạng thái quy trình và kiểm soát phê duyệt. Nếu mục tiêu là hiệu quả chi phí, cần kiểm soát token, cache, định tuyến mô hình và theo dõi sử dụng.

Trước khi thiết kế ứng dụng, hãy hiểu điều xảy ra giữa prompt người dùng và câu trả lời cuối. Ứng dụng chuẩn bị prompt theo dạng mô hình xử lý được, cung cấp ngữ cảnh có sẵn, áp dụng kiểm soát trước khi trả kết quả. Mỗi bước tạo ra quyết định kiến trúc ảnh hưởng chi phí, độ trễ, chất lượng, an toàn và quản trị.

![Hình 2.1 — Luồng suy luận GenAI cơ bản](assets/hinh-2.1.png)

*Hình 2.1 — Luồng suy luận GenAI cơ bản. Hình gốc từ sách. [Bản dịch chữ trong hình](CHU-TRONG-HINH.md).*

Ứng dụng gửi prompt tới mô hình. Đầu vào được tách thành token, chuyển thành biểu diễn nội bộ để mô hình xử lý ngữ cảnh, sinh các token tiếp theo trong câu trả lời. Ngữ cảnh có thể bao gồm chỉ dẫn hệ thống, lịch sử hội thoại, thông tin doanh nghiệp truy xuất được và yêu cầu định dạng. Trước khi trả kết quả, ứng dụng có thể áp dụng hàng rào bảo vệ, trích nguồn, quy tắc kiểm chứng hoặc định tuyến công cụ. Kiến trúc sư cần chú ý vì số token ảnh hưởng chi phí, độ trễ; ngữ cảnh ảnh hưởng chất lượng; các kiểm soát hỗ trợ an toàn, tin cậy.

GenAI chuyển cuộc thảo luận thiết kế sang hệ thống đầy đủ có dữ liệu, bảo mật, tích hợp, vận hành, quản trị. Công nghệ tạo cơ hội mới, còn kiến trúc quyết định cơ hội đó có an toàn, tin cậy, được quản lý chi phí và hữu ích trong production hay không.

## Quá trình phát triển của hệ thống AI

Để hiểu vì sao AI tác nhân xuất hiện lúc này, cần nhìn lại quá trình phát triển hệ thống AI. Kiến trúc sư sẽ hiểu cách tiếp cận trước đây giải quyết tốt vấn đề đơn giản nhưng có giới hạn trước nhu cầu doanh nghiệp hiện đại, phức tạp.

Hệ thống tự động thời kỳ đầu chủ yếu dựa trên luật do con người viết, hành xử có thể dự đoán. Chúng dễ kiểm soát nhưng khó mở rộng, thích ứng. Thay đổi hành vi cần chỉnh luật thủ công nên khó phù hợp môi trường biến động.

Giai đoạn tiếp theo là AI phản ứng, gồm chatbot truyền thống. Chúng phản hồi đầu vào trong phạm vi hạn chế, dựa trên ý định định sẵn, từ khóa hoặc cây quyết định. Chúng trả lời tốt câu hỏi đơn giản, thường gặp nhưng thiếu khả năng suy luận, lập kế hoạch, xử lý tình huống ngoài dự kiến.

GenAI làm hệ thống linh hoạt hơn. Trợ lý có thể hiểu ngôn ngữ tự nhiên, tạo câu trả lời giống con người, điều chỉnh theo ngữ cảnh. Tuy vậy, chúng vẫn chủ yếu phản ứng khi được hỏi, tập trung tạo đầu ra và chưa tự theo đuổi mục tiêu hay hành động vượt ra ngoài việc tạo nội dung.

AI tác nhân là bước tiếp theo. Hệ thống có thể làm việc hướng đến mục tiêu xác định, phân tích mục tiêu, chia thành việc nhỏ, quyết định hành động và điều chỉnh theo phản hồi. Nhờ vậy, AI tham gia quy trình chủ động hơn.

Ở doanh nghiệp, quá trình này mở ra khả năng mới. Thay vì chatbot trả lời câu hỏi về sức khỏe hệ thống, hệ thống tác nhân có thể theo dõi chỉ số, phát hiện bất thường, điều tra nguyên nhân gốc và kích hoạt khắc phục. Điều đó giảm thời gian phản ứng, nâng hiệu quả vận hành.

Những cách tiếp cận trước vẫn có tình huống sử dụng phù hợp. Hệ thống dựa trên luật xác định, chatbot phản ứng và trợ lý GenAI đều có giá trị. Kiến trúc sư cần biết khi nào cần tính tự chủ, chọn mức độ thông minh và tự chủ phù hợp rủi ro kinh doanh, độ phức tạp, yêu cầu kiểm soát.

Mỗi bước tiến làm tăng tự chủ, độ phức tạp tích hợp và yêu cầu quản trị. Hệ thống dựa trên luật cần logic xác định. Trợ lý GenAI cần ngữ cảnh đáng tin, kiểm soát đầu ra. Hệ thống AI tác nhân cần trạng thái quy trình, quản trị công cụ, ranh giới phê duyệt, bộ nhớ, khả năng quan sát và trách nhiệm giải trình chặt chẽ hơn.

[Tiếp theo — Kiến trúc ứng dụng và các họ mô hình](02-kien-truc-va-cac-ho-mo-hinh.md)
