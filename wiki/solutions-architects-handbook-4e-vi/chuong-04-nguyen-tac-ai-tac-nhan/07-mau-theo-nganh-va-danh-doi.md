# Mẫu thiết kế theo ngành và những sự đánh đổi

[Nội dung chương](README.md) · Trang PDF gốc 197–201

## Mẫu thiết kế AI tác nhân theo ngành

Bối cảnh ngành ảnh hưởng mạnh đến kiến trúc. Ngân hàng, y tế, khu vực công, pháp lý thường cần người giám sát, khả năng kiểm toán và kiểm soát chính sách chặt. Bán lẻ, vận hành SaaS và sản xuất có thể cho phép nhiều tự động hóa theo sự kiện hơn, đặc biệt với hành động có thể đảo ngược. Chuyển rủi ro ngành thành quyết định kiến trúc cụ thể.

| Ngành | Kiến trúc phù hợp | Ví dụ quy trình |
|---|---|---|
| Ngân hàng | Có người duyệt cho quy trình chịu quản lý, kết hợp lập kế hoạch và thực thi | Nhận hồ sơ vay, kiểm tra tài liệu, rà tín hiệu gian lận, chuyển duyệt. |
| Y tế | RAG kết hợp kiểm tra chính sách xác định | Hỗ trợ phê duyệt trước, điều phối chăm sóc, tóm tắt tài liệu lâm sàng. |
| Bán lẻ | Vận hành theo sự kiện, kết hợp điều phối nhiều tác nhân | Thay đổi nhu cầu kích hoạt tác nhân giá, bổ sung hàng, nhà cung cấp, logistics. |
| Vận hành SaaS | Vận hành tự chủ theo sự kiện | Phân loại cảnh báo, phân tích log, khắc phục có kiểm soát, thông tin sự cố. |
| Sản xuất | Điều phối quy trình cùng tác nhân dùng công cụ | Phân tích sai lệch chất lượng, lên lịch bảo trì, mua linh kiện. |
| Khu vực công | Copilot hỗ trợ, kết hợp quy trình ưu tiên kiểm toán | Hỗ trợ cán bộ xử lý hồ sơ bằng bằng chứng vững, minh bạch, con người quyết định. |

*Bảng 4.5 — Mẫu kiến trúc AI tác nhân theo ngành.*

Ghép kiến trúc với quy trình, kiểm soát bắt buộc và tác động nghiệp vụ của hành động. Ngân hàng thường cần phê duyệt, bằng chứng, chính sách. Vận hành SaaS có thể tập trung phân loại cảnh báo, log, khắc phục. Các ngành khác cũng khác nhau về rủi ro, quy định, độ nhạy dữ liệu, độ phức tạp nghiệp vụ.

### Xử lý khoản vay trong ngân hàng

Kết hợp kiến trúc có người duyệt cho quy trình chịu quản lý với mẫu lập kế hoạch và thực thi. Tác nhân có thể thu tài liệu, trích xuất, tìm bằng chứng còn thiếu, kiểm tra chính sách, tóm tắt rủi ro và chuẩn bị đề xuất. Quyết định cuối thuộc về người có thẩm quyền hoặc dịch vụ ra quyết định được quản trị, tùy quy định và chính sách ngân hàng. Giữ mọi điểm quyết định gồm hồ sơ đã nộp, kết quả trích xuất, phiên bản chính sách, cờ rủi ro, ý kiến người duyệt và quyết định cuối. Tách đề xuất khỏi phê duyệt để kiểm soát thẩm quyền.

### Hỗ trợ phê duyệt trước trong y tế

Trợ lý dùng RAG và kiểm tra chính sách xác định. Mô hình diễn giải ghi chú lâm sàng, tóm tắt lịch sử, xác định bằng chứng liên quan. Bộ máy luật hoặc dịch vụ chính sách kiểm tra tiêu chí chi trả. Người duyệt xử lý ngoại lệ, thiếu thông tin và khiếu nại. Cách này giảm công rà thủ công, vẫn giữ trách nhiệm giải trình. Mô hình nơ-ron đọc văn bản lâm sàng phi cấu trúc, kiểm tra xác định phù hợp cho ngưỡng chính sách và hồ sơ bắt buộc.

### Ứng phó sự cố trong vận hành SaaS

Kiến trúc theo sự kiện cho phép tín hiệu giám sát kích hoạt điều tra. Tác nhân thu metric, xem lần triển khai gần nhất, so sự cố tương tự, lấy runbook và đề xuất khắc phục. Có thể tự động hóa việc rủi ro thấp như thu log hoặc co giãn trong phạm vi an toàn. Việc rủi ro cao cần phê duyệt. Thiết kế quy tắc chặn lặp, giới hạn thử lại, chuyển cấp và truyền thông. Tác nhân phải biết lúc dừng, lúc gọi kỹ sư và cách ghi những bước đã thử để nhóm nắm được diễn biến sự cố.

## Sự đánh đổi khi thiết kế hệ thống AI tác nhân

Chọn thiết kế đạt kết quả kinh doanh với cân bằng phù hợp giữa năng lực, chi phí, khả năng dự đoán, an toàn và quản trị. Nhiều năng lực hơn có thể thêm rủi ro. Tự chủ, lưu ngữ cảnh, suy luận đa bước và phối hợp nhiều tác nhân đều ảnh hưởng đến kiểm soát, độ trễ, quyền riêng tư, chi phí và quản trị.

| Sự đánh đổi | Câu hỏi kiến trúc | Hướng thiết kế |
|---|---|---|
| Tự chủ và kiểm soát | Hệ thống cần bao nhiêu quyền tự quyết? | Tăng khi hành động quan sát được, đảo ngược được và có quản trị. |
| Linh hoạt và khả năng dự đoán | Tác nhân tự thích ứng hay theo trạng thái quy trình? | Dùng điều phối cho quy trình chịu quản lý, lập kế hoạch linh hoạt cho việc khám phá. |
| Chi phí suy luận và độ trễ | Mức suy luận nào đáng với thời gian chờ và chi phí? | Chuyển bước đơn giản sang dịch vụ xác định hoặc mô hình nhỏ. |
| Lưu bộ nhớ và quyền riêng tư | Hệ thống nên nhớ gì? | Chỉ lưu bộ nhớ hữu ích, được phép, có quy tắc lưu giữ và xóa. |
| Điều phối tập trung và phi tập trung | Ai giải quyết bất đồng và sở hữu trạng thái? | Ưu tiên bộ giám sát hoặc điều phối lai khi doanh nghiệp cần kiểm soát. |

*Bảng 4.6 — Các sự đánh đổi phổ biến trong thiết kế AI tác nhân.*

- **Tự chủ và kiểm soát.** Tự chủ giảm việc tay, tăng tốc, đồng thời tăng rủi ro hành động bất ngờ. Định nghĩa điều kiện cho phép tự động hóa. Tác vụ rủi ro thấp có thể tự chạy, rủi ro vừa có thể tự chạy kèm cảnh báo, rủi ro cao tạo đề xuất để duyệt.
- **Linh hoạt và khả năng dự đoán.** Tác nhân linh hoạt xử lý mơ hồ, tình huống bất ngờ. Quy trình xác định dễ kiểm toán, kiểm thử, vận hành. Chọn phần cần linh hoạt và phần cần kiểm soát chặt. Bộ lập kế hoạch có thể linh hoạt khi thu dữ liệu. Thực thi thay đổi trạng thái nghiệp vụ cần có thể dự đoán.
- **Chi phí suy luận và độ trễ.** Nhiều bước tăng năng lực, độ trễ và chi phí. Một số quy trình vốn kéo dài phút, giờ nên chịu được suy luận lâu hơn. Quy trình khác cần trả nhanh. Dùng định tuyến mô hình, cache, kiểm tra xác định và trạng thái quy trình.
- **Lưu bộ nhớ, quyền riêng tư và tuân thủ.** Bộ nhớ bền tăng cá nhân hóa, liên tục, đồng thời phát sinh nghĩa vụ. Chỉ lưu khi có mục đích rõ. Phân loại độ nhạy, áp dụng thời gian lưu và xóa, hỗ trợ kiểm tra, sửa và xóa khi cần.
- **Điều phối tập trung và phi tập trung.** Chọn bộ giám sát quản lý sở hữu tác vụ, trạng thái chung, giải quyết xung đột hoặc cho các tác nhân phối hợp trực tiếp. Tập trung có kiểm soát mạnh, trách nhiệm rõ, dễ kiểm toán. Phi tập trung tăng linh hoạt, khả năng mở rộng nhưng cần hợp đồng, quản lý trạng thái và quy tắc xử lý mâu thuẫn mạnh. Bộ giám sát hoặc lai thường an toàn hơn khi hành động ảnh hưởng khách hàng, hệ thống hoặc tuân thủ.

Từng tình huống cần cân bằng riêng. Trợ lý tri thức ít rủi ro có thể linh hoạt hơn. Luồng ngân hàng, y tế chịu quản lý cần kiểm soát chặt, phê duyệt rõ và bằng chứng mạnh. Ghi rõ quyết định đánh đổi để nhóm kinh doanh, bảo mật, vận hành và tuân thủ hiểu vì sao chọn kiến trúc và cần kiểm soát gì trước production.

[Tiếp theo — Các mẫu cần tránh và dịch vụ nền tảng](08-mau-can-tranh-va-nen-tang.md)
