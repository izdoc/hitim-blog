# Phạm vi, mục tiêu và mức tự chủ của AI tác nhân

[Nội dung chương](README.md) · Trang PDF gốc 162–168

## Mở đầu

Chương 2 đã giới thiệu các khái niệm AI tạo sinh và AI tác nhân. Chương này bắt đầu từ góc nhìn kiến trúc. Năng lực suy luận và tạo nội dung hữu ích của tác nhân là một phần của bài toán. Kiến trúc sư giải pháp còn phải chọn loại kiến trúc phù hợp, xác định mức tự chủ, cách sử dụng công cụ và bộ nhớ, cách các tác nhân phối hợp, cũng như cơ chế bảo mật, quan sát và quản trị hệ thống.

Kiến trúc AI tác nhân thiết kế hệ thống theo đuổi mục tiêu bằng cách kết hợp có kiểm soát việc lập kế hoạch, suy luận, bộ nhớ, sử dụng công cụ, điều phối và phản hồi. Hệ thống production thường là một ứng dụng phân tán, nơi mô hình làm việc với kho trạng thái, dịch vụ chính sách, bộ máy quy trình, API, dịch vụ đánh giá, pipeline quan sát và cơ chế phê duyệt của con người. Ví dụ, tác nhân xử lý hồ sơ vay có thể lấy tài liệu từ kho an toàn, kiểm tra quy tắc cho vay qua dịch vụ chính sách và gọi API kiểm tra tín dụng đã được cấp quyền. Quy trình ghi lại từng bước, chuyển đề xuất cho cán bộ tín dụng xem xét và giữ bằng chứng cùng quyết định cuối trong log kiểm toán.

Quyết định thiết kế quan trọng nhất là chọn loại kiến trúc. Trợ lý nhân viên có rủi ro thấp có thể chỉ cần copilot bám nguồn tin cậy. Hệ thống xử lý khoản vay chịu quản lý có thể cần điều phối quy trình, chốt phê duyệt, dấu vết kiểm toán và tách chặt lập kế hoạch khỏi thực thi. Nền tảng tối ưu chuỗi cung ứng có thể cần nhiều tác nhân phối hợp dự báo nhu cầu, mua sắm, logistics và tài chính. Chương giới thiệu các loại kiến trúc trước, rồi trình bày những nguyên tắc cốt lõi.

Xây dựng các hệ thống này đòi hỏi tác nhân đủ năng lực, tin cậy, mở rộng được, an toàn và có quản trị. Khi nguyên tắc kiến trúc yếu, hệ thống dễ hành xử khó đoán, khó quản lý và gây rủi ro khi dùng trong doanh nghiệp.

Chương trình bày các chủ đề sau.

- Định nghĩa và phạm vi kiến trúc AI tác nhân.
- Mục tiêu thiết kế.
- Các loại kiến trúc và cách lựa chọn.
- Nguyên tắc kiến trúc cốt lõi.
- Yêu cầu phi chức năng.
- Chiến lược kiểm thử, đánh giá và mức sẵn sàng vận hành.
- Mẫu thiết kế theo ngành, các sự đánh đổi và mẫu thiết kế cần tránh.
- Dịch vụ nền tảng AI tác nhân doanh nghiệp.
- Kiến trúc đối soát sổ cái ngân hàng.
- Danh sách kiểm tra kiến trúc.
- Mô hình triển khai, vận hành và trách nhiệm của các nhóm.
- Những điểm kiến trúc sư giải pháp cần ghi nhớ.

Sau chương này, bạn có thể nhìn toàn bộ hệ thống thay vì chỉ nhìn từng mô hình, chọn thiết kế thực tế, mở rộng được và phù hợp nhu cầu doanh nghiệp. Mục tiêu là tự động hóa công việc hữu ích và tạo kết quả kinh doanh cụ thể.

## Định nghĩa và phạm vi kiến trúc AI tác nhân

Kiến trúc này xác định cách tổ chức và kiểm soát tác nhân thông minh trong hệ thống doanh nghiệp. Phạm vi gồm môi trường chạy tác nhân, quản lý mục tiêu và tác vụ, bộ nhớ, truy xuất, quyền công cụ, điều phối, giao tiếp, đánh giá, giám sát và quản trị. Thiết kế cũng xác định hành động bị cấm, quyết định cần con người phê duyệt, dữ liệu không được lưu và công cụ nằm ngoài quyền thực thi tự chủ.

Trọng tâm của chương là kiến trúc ứng dụng và giải pháp để triển khai AI tác nhân trong môi trường doanh nghiệp. Huấn luyện mô hình nền tảng và kỹ thuật viết prompt là các chuyên môn riêng. Góc nhìn kiến trúc quan trọng vì nhiều lỗi bắt nguồn từ ranh giới yếu, quản lý trạng thái mơ hồ, công cụ thiếu kiểm soát, thiếu quản trị hoặc tích hợp quy trình nghiệp vụ kém.

AI doanh nghiệp phát triển từ mô hình dự báo và giao diện chat sang hệ thống có thể hành động. Giai đoạn đầu tạo hiểu biết như dự báo khách rời bỏ, phân loại tài liệu, tạo tóm tắt. Giai đoạn tiếp theo hỗ trợ thực thi như soạn email, tóm tắt ticket, đề xuất hành động kế tiếp. AI tác nhân kết nối suy luận với công cụ, bộ nhớ và trạng thái quy trình.

Tính năng AI truyền thống thường có thể nhúng vào ứng dụng dưới dạng lời gọi dịch vụ. AI tác nhân cần cấu trúc vận hành chặt hơn vì có thể tác động quy trình nghiệp vụ theo thời gian. Tác nhân có thể mở ticket, gọi API, lấy hồ sơ, cập nhật hệ thống, thông báo người dùng, yêu cầu phê duyệt hoặc phối hợp với tác nhân khác. Kiến trúc phải quản lý cả năng lực suy luận và hành động.

## Mục tiêu thiết kế AI tác nhân

Trước khi chọn loại kiến trúc, cần biết vì sao xây hệ thống, bài toán kinh doanh nào cần giải quyết và mức tự chủ phù hợp. Hệ thống phải suy luận dựa trên ngữ cảnh, dùng công cụ an toàn, tuân thủ quy tắc nghiệp vụ và vận hành trong cơ chế quản trị rõ.

Mục tiêu chính là giúp người dùng làm việc phức tạp với ít thao tác tay hơn, vẫn giữ độ tin cậy và quyền kiểm soát. Doanh nghiệp cần hệ thống hiểu mục tiêu, thu thập đúng thông tin, chia việc thành bước, đề xuất hoặc thực hiện hành động và giải thích việc đã làm. Tại nền tảng hỗ trợ SaaS, tác nhân có thể rà soát vấn đề của khách, tìm tài liệu sản phẩm, xem lịch sử sự cố, chuẩn bị phản hồi và tạo việc theo dõi cho nhóm kỹ thuật.

Mục tiêu khác là cải thiện chất lượng và sự nhất quán của quyết định. Các nhóm có mức hiểu biết, kinh nghiệm, thời gian khác nhau. Hệ thống giúp chuẩn hóa cách lấy thông tin, kiểm tra chính sách và đề xuất hành động. Trong ngân hàng, tác nhân hỗ trợ quản lý quan hệ khách hàng bằng tóm tắt lịch sử, kiểm tra chỉ báo rủi ro và đề xuất bước tiếp theo. Quyết định cuối có thể vẫn thuộc về con người, còn hệ thống giảm thời gian nghiên cứu và giúp họ có góc nhìn đầy đủ hơn.

### Động lực áp dụng AI tác nhân

Doanh nghiệp cân nhắc AI tác nhân khi công việc vượt ra ngoài hỏi đáp hoặc tạo nội dung. Thông tin thường phân tán ở nhiều hệ thống, nhóm, chính sách và quy trình. AI tác nhân hữu ích khi kết nối được những phần đó để giảm thao tác thủ công, xử lý nhanh và nhất quán hơn.

- **Độ phức tạp của quy trình.** Công việc trải qua CRM, ERP, ticket, cơ sở tri thức, nền tảng dữ liệu và công cụ quy trình. AI tác nhân có thể kết nối ngữ cảnh, công cụ và các bước thành một trải nghiệm có hướng dẫn.
- **Kỳ vọng của khách hàng.** Người dùng muốn phản hồi nhanh, dịch vụ cá nhân hóa và ít phải chuyển nhóm. Trong thương mại điện tử, tác nhân kiểm tra tình trạng giao hàng, chính sách hoàn tiền, chuẩn bị phản hồi và chuyển ngoại lệ đến đúng nhóm.
- **Quy mô công việc chuyên môn.** Nhiều tổ chức dựa vào chuyên viên bảo mật, người duyệt yêu cầu bồi thường, kỹ sư giải pháp, chuyên viên pháp lý và kiến trúc sư đám mây. Tác nhân có thể hỗ trợ tra cứu, tóm tắt, kiểm tra chính sách và làm tài liệu để chuyên gia tập trung phán đoán, xử lý ngoại lệ.
- **Tốc độ vận hành.** Nhóm CNTT phải phản ứng nhanh với sự cố, cảnh báo, yêu cầu dịch vụ. Tác nhân vận hành có thể rà soát cảnh báo, kiểm tra triển khai gần đây, tìm runbook, nêu nguyên nhân khả dĩ và đề xuất khắc phục.
- **Tự động hóa có quản trị.** Định nghĩa phê duyệt, quyền công cụ, log kiểm toán và điều kiện dừng rõ ràng để kiểm soát tự động hóa.

Các động lực này phản ánh nhu cầu kinh doanh về tốc độ vận hành, trải nghiệm khách hàng, khả năng mở rộng công việc chuyên gia và tự động hóa an toàn. Kiến trúc sư cần gắn từng động lực với kết quả kinh doanh và mô hình kiểm soát cụ thể để hệ thống hữu ích, quản lý được trong production.

Theo Chương 2, cách đơn giản hơn phù hợp khi đã đáp ứng nhu cầu. Bộ máy luật xác định phù hợp quy tắc ổn định, minh bạch như kiểm tra biểu mẫu, tính thuế. Với dự báo đơn lẻ từ dữ liệu có cấu trúc như dự báo nhu cầu hằng ngày, mô hình học máy truyền thống có thể dễ kiểm thử, vận hành và quản trị hơn.

### Triết lý thiết kế

Chọn mức tự chủ phù hợp rủi ro. Trợ lý tri thức nội bộ rủi ro thấp có thể chỉ cần truy xuất, tóm tắt. Tác nhân hỗ trợ khách hàng có thể cần công cụ kèm quy tắc phê duyệt. Trong tài chính, y tế, hành động không thể đảo ngược có thể cần con người duyệt chặt.

Định nghĩa rõ quyền làm, hành động bị cấm và thời điểm phải dừng. Thực thi ranh giới qua chính sách, luồng duyệt, quyền công cụ, quy tắc dữ liệu và log kiểm toán. Điều này đặc biệt quan trọng khi tác nhân hành động qua API, bộ máy quy trình. Quyền đọc hồ sơ khách hàng rất khác quyền đổi gói tính phí hoặc hoàn tiền.

Xây dựng hệ thống dựa trên ngữ cảnh đáng tin. Tác nhân hữu ích hơn khi lấy thông tin mới từ nguồn đã duyệt như tài liệu sản phẩm, cơ sở tri thức, hồ sơ khách, chính sách và runbook. Thiết kế truy xuất cần xét độ mới, kiểm soát truy cập, chất lượng nguồn và cách tác nhân giải thích thông tin đã dùng.

Triết lý thiết kế còn gồm khả năng quan sát và cải tiến liên tục. Theo dõi tác nhân làm gì, gọi công cụ nào, lấy dữ liệu gì, thời gian từng bước và điểm lỗi. Điều đó hỗ trợ tăng chính xác, giảm chi phí, phát hiện hành vi thiếu an toàn. Hãy vận hành AI tác nhân như workload doanh nghiệp khác, có giám sát, ứng phó sự cố, quay lui, rà soát bảo mật và đánh giá định kỳ.

Kiến trúc sư cân bằng giá trị với kiểm soát, giúp tổ chức tăng tốc trong phạm vi rủi ro quản lý được. Mục tiêu, động lực áp dụng và triết lý thực tế tạo nền tảng để chọn mẫu kiến trúc phù hợp và vận hành an toàn.

### Thiết kế để tăng dần mức tự chủ

Phần lớn hệ thống nên bắt đầu ở mức hỗ trợ hoặc có giám sát. Tác nhân đề xuất, tóm tắt, soạn thảo, chuẩn bị hành động trong khi con người giữ quyền kiểm soát. Khi chất lượng và hành vi an toàn đã được chứng minh, có thể tự động hóa bước rủi ro thấp, rồi tăng dần tự chủ trong ranh giới xác định.

Tiến trình này giảm rủi ro tổ chức, giúp thu thập dữ liệu thực, đánh giá tình huống lỗi, cải thiện truy xuất, điều chỉnh kiểm tra chính sách và xây dựng niềm tin. Lãnh đạo có thể nhận ra việc nào phù hợp tự động hóa, việc nào nên do con người phụ trách. Thiết kế mức tự chủ có thể cấu hình theo loại tác vụ, cấp rủi ro, vai trò người dùng và độ tin cậy.

[Tiếp theo — Các loại kiến trúc AI tác nhân](02-cac-loai-kien-truc.md)
