# Lựa chọn cách tiếp cận AI và so sánh các mô hình ứng dụng

[Nội dung chương](README.md) · Trang PDF gốc 103–110

## AI tác nhân phù hợp ở đâu?

AI tác nhân phù hợp nhất với công việc có ngữ cảnh thay đổi, nhiều bước, thông tin chưa đầy đủ, cần sử dụng công cụ và phán đoán. Nếu quy tắc xác định đã giải quyết an toàn, hiệu quả, hãy chọn thiết kế đơn giản hơn.

Sơ đồ sau hướng dẫn quyết định từng bước. Hãy dùng cùng bảng kiểm bên dưới, vì lựa chọn phụ thuộc rủi ro, kiểm soát, chất lượng dữ liệu, mức trưởng thành vận hành.

![Hình 2.6 — Luồng quyết định sử dụng AI tác nhân](assets/hinh-2.6.png)

*Hình 2.6 — Luồng quyết định sử dụng AI tác nhân. Hình gốc từ sách, nằm trên trang PDF 104, chú thích trên trang 105. [Bản dịch chữ trong hình](CHU-TRONG-HINH.md).*

Theo luồng quyết định, dùng hệ thống truyền thống khi quy tắc có thể dự đoán. Khi quy tắc khó dự đoán nhưng tác vụ chưa cần hành động qua công cụ, ứng dụng GenAI có thể đáp ứng nhu cầu nội dung hoặc suy luận. Khi cần hành động bằng công cụ được phê duyệt cho mục tiêu hẹp, rõ ràng, tác nhân AI có thể phù hợp. Dùng AI tác nhân khi mục tiêu nhiều bước, cần thích ứng, lập kế hoạch, trạng thái, công cụ và kiểm soát quản trị. Đây là điểm khởi đầu, cần kiểm chứng lựa chọn dựa trên rủi ro, chất lượng dữ liệu, mức trưởng thành vận hành.

Trước khi chọn, hãy xác nhận tình huống thực sự cần GenAI, tác nhân AI hay AI tác nhân đầy đủ. Nhiều bài toán kinh doanh phù hợp tự động hóa xác định, quy tắc quy trình, tìm kiếm, phân tích hoặc logic ứng dụng thông thường. Bảng kiểm giúp chọn kiến trúc đơn giản nhất đáp ứng an toàn nhu cầu.

| Cách tiếp cận đề xuất | Khi phù hợp | Ví dụ |
|---|---|---|
| Tự động hóa bằng logic xác định | Quy tắc ổn định, đầu vào có cấu trúc, kết quả phải lặp lại được. | Tính thuế, kiểm tra điều kiện hợp lệ, định tuyến phê duyệt cố định. |
| GenAI | Cần tạo nội dung, tóm tắt, soạn thảo hoặc trợ giúp tri thức. | Tóm tắt chính sách, mô tả sản phẩm, trợ lý tri thức nội bộ. |
| Tác nhân AI | Các bước đã biết, cần truy cập có kiểm soát một hoặc nhiều công cụ. | Kiểm tra trạng thái đơn hàng, tạo ticket, cập nhật hồ sơ xử lý. |
| AI tác nhân | Quy trình nhiều bước, ngữ cảnh thay đổi, cần lập kế hoạch hoặc thích ứng trong quản trị. | Phân loại sự cố, đánh giá di chuyển hệ thống, xử lý ngoại lệ khách hàng phức tạp. |
| Chưa áp dụng AI tác nhân | Tổ chức thiếu giám sát, quản trị công cụ, chất lượng dữ liệu hoặc quy trình phê duyệt. | Thay đổi production, truy cập dữ liệu thuộc quản lý chuyên ngành, hành động tài chính khi thiếu kiểm soát. |

*Bảng 2.4 — Danh sách kiểm tra để chọn cách tiếp cận AI phù hợp.*

Hãy bắt đầu bằng tự động hóa xác định với quy trình có thể dự đoán, lặp lại. Dùng GenAI khi chủ yếu cần hỗ trợ nội dung, tri thức. Dùng tác nhân AI khi cần quyền công cụ được kiểm soát. Dùng AI tác nhân khi quy trình cần lập kế hoạch, trạng thái, ngữ cảnh, công cụ và quản trị. Cách tiếp cận này giúp giảm phức tạp không cần thiết, giữ rủi ro kinh doanh trong kiểm soát.

## So sánh GenAI, tác nhân AI và AI tác nhân

Kiến trúc sư thường giúp khách hàng quyết định công nghệ phù hợp bài toán kinh doanh. Sự phát triển nhanh của GenAI, AI tác nhân dễ làm mọi người nhầm thuật ngữ. Mỗi cách tiếp cận phục vụ mục đích khác nhau, có mức tự động hóa, kiểm soát khác nhau. Hiểu rõ giúp quyết định tốt, tránh phức tạp không cần thiết.

### GenAI

GenAI tập trung tạo nội dung. Bạn cung cấp prompt, nó tạo văn bản, hình ảnh, mã hoặc đầu ra sáng tạo khác. Nó phản ứng khi được yêu cầu. Các tác vụ gồm tóm tắt, hỏi đáp, phát triển ý tưởng, dịch thuật, hỗ trợ hội thoại.

Ví dụ thực tế là tự động hóa nội dung cho nhóm tiếp thị, tạo bài mạng xã hội, mô tả sản phẩm, bản nháp tài liệu kỹ thuật. Nhóm phần mềm dùng trợ lý mã để tăng tốc công việc thường ngày. Mô hình tạo đầu ra hữu ích, còn con người hoặc logic ứng dụng quyết định sử dụng ra sao.

Tương tác GenAI cơ bản là cách đơn giản nhất trong ba cách về tích hợp. Ứng dụng gọi API mô hình nền tảng, gửi prompt, nhận phản hồi. Ứng dụng kiểm soát cách sử dụng đầu ra, có người rà soát khi chất lượng hoặc rủi ro đòi hỏi.

### Tác nhân AI

Tác nhân AI có thể hành động bằng công cụ được kết nối như API, cơ sở dữ liệu, hệ thống nội bộ, dịch vụ ngoài. Tác nhân nhận prompt, quyết định công cụ và trả kết quả.

Có thể hiểu đây là GenAI có khả năng hành động. Tác nhân hỗ trợ khách hàng có thể tra cứu đơn, hủy một mặt hàng và gửi cập nhật cho người dùng, sử dụng các bước được xác định cùng logic cơ bản.

Ví dụ, khách hỏi đơn giao chậm. Tác nhân lấy dữ liệu đơn, kiểm tra trạng thái hãng vận chuyển, gửi cập nhật. Nó chỉ được gọi công cụ đã phê duyệt. Hành động rủi ro cao cần kiểm tra chính sách hoặc phê duyệt.

Về kiến trúc, cần thêm công cụ, bộ kết nối, điều phối và thường có bộ nhớ ngắn hạn. Con người giữ quyền kiểm soát, tác nhân thực hiện trong phạm vi được yêu cầu.

### AI tác nhân

AI tác nhân làm việc hướng một mục tiêu qua nhiều bước. Bạn cung cấp kết quả cần đạt, tác nhân lập kế hoạch, thực hiện, đánh giá, điều chỉnh đến khi hoàn thành. Nó có thể quyết định công cụ, thứ tự sử dụng, cách sửa sai.

Bạn có thể hình dung một nhân sự số tự lập đường đi trong các ranh giới, quyền và cơ chế quản trị xác định. Hệ thống có thể chủ động trong giới hạn đó.

Ví dụ, nhóm vận hành muốn giảm chi phí ổ đĩa lưu trữ đám mây chưa gắn với máy chủ. Họ yêu cầu tác nhân tìm các ổ chưa được gắn hơn 30 ngày. Tác nhân lập danh sách, kiểm tra chủ sở hữu, yêu cầu lưu giữ, ước lượng khoản tiết kiệm và chuẩn bị danh sách rà soát. Nó có thể tạo ticket dọn dẹp, nhưng chỉ xóa ổ sau khi chủ sở hữu phê duyệt, xác nhận có bản sao lưu có thể khôi phục. Sau đó, tác nhân ghi lại hành động, kiểm chứng ổ đã được xóa. Mục tiêu được giới hạn, quyết định có nguy cơ mất dữ liệu do con người kiểm soát.

Về kiến trúc, AI tác nhân tăng độ phức tạp. Cần bộ nhớ, mô-đun lập kế hoạch, quy trình, vòng phản hồi, log kiểm toán, điều phối công cụ, kiểm soát an toàn. Bạn phải thiết kế như các hệ thống tự chủ khác, có ranh giới chặt chẽ và giám sát để phòng hành động ngoài dự kiến.

Bảng sau giúp hướng dẫn khách hàng chọn cách tiếp cận.

| Thuộc tính | GenAI | Tác nhân AI | AI tác nhân |
|---|---|---|---|
| Mục đích chính | Tạo nội dung hoặc câu trả lời từ prompt. | Hoàn thành tác vụ xác định bằng công cụ được phê duyệt. | Hướng đến mục tiêu qua nhiều bước trong cơ chế quản trị. |
| Mức tự chủ | Thấp. Mô hình phản hồi, ứng dụng kiểm soát cách dùng đầu ra. | Trung bình. Tác nhân gọi công cụ cho tác vụ đã biết. | Tự chủ có giới hạn. Có thể lập kế hoạch, thích ứng trong phạm vi xác định. |
| Tác nhân kích hoạt | Prompt người dùng. | Yêu cầu thực hiện tác vụ từ người dùng. | Mục tiêu kinh doanh. |
| Khả năng lập kế hoạch | Có thể viết kế hoạch bằng văn bản; việc thực thi do ứng dụng, con người điều khiển. | Đi theo đường tác vụ đơn giản, dùng công cụ chọn sẵn. | Lập kế hoạch, thực hiện, quan sát, điều chỉnh các bước bằng công cụ, trạng thái quy trình. |
| Bộ nhớ | Prompt, ngữ cảnh hội thoại. | Ngữ cảnh tác vụ ngắn hạn. | Trạng thái quy trình, bộ nhớ, bằng chứng có quy tắc lưu giữ. |
| Sử dụng công cụ | Có thể chưa cần. | Có. | Có, tự lựa chọn trong quyền được cấp. |
| Độ phức tạp kiến trúc | Thấp đến trung bình. | Trung bình. | Cao hơn do lập kế hoạch, trạng thái, công cụ, an toàn, kiểm toán. |
| Rủi ro | Chất lượng, ảo giác, quyền riêng tư. | Dùng sai công cụ, quyền dữ liệu, kiểm chứng hành động. | Tự chủ, thực thi công cụ, bộ nhớ, chi phí, quản trị. |
| Tình huống phổ biến | Tóm tắt, nội dung, chat. | Hỗ trợ khách hàng, tra cứu đơn, lên lịch. | Tối ưu chi phí, tự động hóa quy trình, phân tích chuỗi cung ứng. |

*Bảng 2.8 — So sánh GenAI, tác nhân AI và AI tác nhân. Giữ số bảng 2.8 theo bản gốc.*

Bạn hướng dẫn khách hàng chọn mức thiết kế phù hợp độ phức tạp vấn đề. Khi cần tạo nội dung hoặc chatbot, đề xuất GenAI. Khi cần tự động hóa tác vụ đã biết bước, đề xuất tác nhân AI. Khi cần kết quả và các bước có thể thay đổi, cân nhắc AI tác nhân với bảo vệ chặt chẽ.

Bạn cũng xét mức trưởng thành vận hành. Khách hàng có giám sát, quản trị hạn chế nên bắt đầu từ GenAI hoặc tác nhân đơn giản. Nếu đã có công cụ tự động hóa, quy trình phê duyệt, khả năng quan sát tốt, có thể cân nhắc AI tác nhân có kiểm soát.

Hiểu khác biệt giúp bạn hướng khách hàng theo đường an toàn, hiệu quả, giảm chi phí, phức tạp không cần thiết và vẫn hỗ trợ đổi mới kinh doanh.

## Tổng kết chương

GenAI và AI tác nhân là vấn đề kiến trúc doanh nghiệp cùng với năng lực mô hình. Chương đã trình bày các họ mô hình chủ yếu gồm transformer, GAN, VAE, khuếch tán, chuỗi sang chuỗi, đa phương thức. Kiến trúc sư thường dùng qua dịch vụ được quản lý, nhưng cần hiểu sự đánh đổi về phương thức dữ liệu, độ trễ, chi phí, khả năng giải thích, tùy chỉnh, quản trị. Chương cũng trình bày khối thành phần ứng dụng production, tình huống RAG doanh nghiệp, các rủi ro và kiểm soát.

AI tác nhân được giới thiệu là AI hướng mục tiêu, có giới hạn, có thể lập kế hoạch, hành động, quan sát, tinh chỉnh kế hoạch hoặc trạng thái trong ràng buộc xác định. Bạn đã hiểu khác biệt với GenAI, tác nhân đơn giản, cùng lý do tính tự chủ phải đi kèm quản trị công cụ, phê duyệt, bằng chứng kiểm toán, kiểm soát vận hành.

AI tác nhân phù hợp nhất với quy trình nhiều bước, còn mơ hồ, đòi hỏi phán đoán. Hệ thống ổn định, dễ dự đoán thường nhận được ít giá trị bổ sung từ cách này. Nhiệm vụ kiến trúc sư là hướng khách hàng đến giải pháp đơn giản nhất đáp ứng nhu cầu, tránh phức tạp không cần thiết và nợ kỹ thuật dài hạn.

Chương tiếp theo trình bày các thuộc tính, nguyên tắc thiết kế kiến trúc giải pháp như khả năng mở rộng, chống chịu, hiệu năng, bảo trì và bảo mật.

[Trở về nội dung chương](README.md)
