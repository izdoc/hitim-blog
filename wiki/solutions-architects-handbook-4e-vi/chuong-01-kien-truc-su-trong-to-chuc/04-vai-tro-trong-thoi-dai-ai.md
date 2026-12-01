# Sự phát triển của vai trò kiến trúc sư trong thời đại AI tạo sinh

[Nội dung chương](README.md) · Trang PDF gốc 64–67

## Vai trò kiến trúc sư thay đổi cùng AI tạo sinh

AI tạo sinh đang thay đổi cách kiến trúc sư nghiên cứu, thiết kế, kiểm chứng và truyền đạt quyết định kiến trúc. Bạn có thể dùng GenAI để tóm tắt tài liệu, so sánh phương án kiến trúc, phác thảo thiết kế khác nhau, tạo mã POC và chuẩn bị câu hỏi cho các bên liên quan. GenAI hỗ trợ năng lực phán đoán của kiến trúc sư, còn trách nhiệm đánh giá vẫn thuộc về con người.

Ví dụ, bạn có thể yêu cầu trợ lý AI đề xuất ba phương án kiến trúc cho nền tảng thanh toán. Sau đó, bạn cần kiểm chứng chúng dựa trên yêu cầu phi chức năng, ràng buộc bảo mật, yêu cầu nơi lưu trú dữ liệu, mô hình chi phí, rủi ro vận hành, nhu cầu tuân thủ và kỹ năng của nhóm. Nhờ vậy, đầu ra AI có giá trị sử dụng, đồng thời kiến trúc sư vẫn chịu trách nhiệm cho đề xuất cuối cùng.

AI tác nhân bổ sung một lớp khả năng mới, cho phép tác nhân phần mềm lập kế hoạch công việc, gọi công cụ được phê duyệt, truy xuất ngữ cảnh và phối hợp các bước của quy trình. Trong hệ thống doanh nghiệp, tác nhân thường bổ sung cho các dịch vụ hiện có. Chúng có thể điều phối API, quy trình, nguồn dữ liệu và bước phê duyệt của con người. Các dịch vụ có logic thực thi xác định vẫn thiết yếu để đảm bảo độ tin cậy giao dịch và kiểm soát kiểm toán.

Khi vai trò phát triển, bạn cần xây dựng danh sách kiểm tra thực tế cho công việc kiến trúc có AI hỗ trợ. Danh sách bao gồm xác định kết quả kinh doanh, người dùng và quy trình, kiểm chứng NFR, đánh giá độ nhạy cảm dữ liệu, xác định quyền công cụ, ước lượng chi phí và độ trễ, lập kế hoạch quan sát hệ thống, xác định nơi cần con người rà soát. Khi AI tạo sinh tiếp tục thay đổi bối cảnh công nghệ, nhu cầu kiến trúc sư GenAI cũng tăng lên.

## Kiến trúc sư GenAI và AI tác nhân

AI tạo sinh và AI tác nhân tạo ra một hướng chuyên môn kiến trúc mới. Kiến trúc sư GenAI thiết kế hệ thống dùng mô hình nền tảng để tạo nội dung, tóm tắt thông tin, trả lời câu hỏi, viết mã hoặc hỗ trợ ra quyết định. Kiến trúc sư AI tác nhân thiết kế hệ thống trong đó tác nhân AI có thể lập kế hoạch, dùng công cụ được phê duyệt, truy xuất ngữ cảnh, gọi API và điều phối quy trình trong các cơ chế kiểm soát đã xác định.

Trong kiến trúc doanh nghiệp thực tế, tác nhân thường điều phối API, quy trình, nguồn dữ liệu, nền tảng SaaS và microservice hiện có. Hệ thống giao dịch vẫn cần dịch vụ tin cậy, tính nhất quán dữ liệu mạnh, kiểm soát bảo mật và khả năng thực thi có thể dự đoán. Tác nhân bổ sung lớp suy luận, điều phối xung quanh các hệ thống đó.

Ví dụ, trong thương mại điện tử, trợ lý AI tác nhân có thể giúp nhóm hỗ trợ tìm hiểu một đơn hàng giao chậm bằng cách kiểm tra trạng thái đơn, sự kiện vận chuyển, dữ liệu tồn kho, chính sách hoàn tiền và lịch sử khách hàng. Tác nhân có thể đề xuất bước tiếp theo, còn hoàn tiền hay ngoại lệ chính sách có thể vẫn cần người phê duyệt. Cách này giúp tự động hóa hữu ích, với quyền thực hiện hành động nghiệp vụ nhạy cảm được kiểm soát.

Kiến trúc sư GenAI và AI tác nhân cần thiết kế quyền truy cập mô hình, chất lượng truy xuất, quyền công cụ, quản lý prompt và chính sách, bộ nhớ, đánh giá, giám sát, chi phí và khả năng kiểm toán. Bạn còn cần quản lý các rủi ro như ảo giác, prompt injection, rò rỉ dữ liệu, thiên lệch, hành động thiếu an toàn và trách nhiệm không rõ ràng.

Chương 8 sẽ trình bày các mẫu kiến trúc GenAI và AI tác nhân. Ở đây, cần nhớ rằng những hệ thống này bổ sung cho kiến trúc hiện tại và đặt ra trách nhiệm mới về điều phối, quản trị, khả năng quan sát và an toàn.

Kiến thức kiến trúc hiện dễ tiếp cận hơn nhờ các tác nhân hội thoại như Gemini, Claude, ChatGPT và tác nhân kiến thức chuyên dụng. Vì vậy, kiến trúc sư giải pháp được kỳ vọng tạo ra giá trị cao hơn việc chuẩn bị slide, sơ đồ. Bạn cần giúp tổ chức đưa giải pháp AI tạo sinh từ POC lên production bằng cách kiểm chứng quyết định kiến trúc, quản lý rủi ro, thống nhất các bên liên quan và đảm bảo giải pháp vận hành an toàn, tin cậy. Kỳ vọng này làm tăng sự quan tâm đến mô hình kỹ sư triển khai trực tiếp cùng khách hàng, nơi chuyên gia kỹ thuật làm việc sát khách hàng, nhóm triển khai và vấn đề production thực tế.

## Kỹ sư triển khai trực tiếp cùng khách hàng, FDE

**Forward-Deployed Engineer — FDE** làm việc trực tiếp với khách hàng để triển khai giải pháp phức tạp ngay trong môi trường của họ, xử lý độ phức tạp của mã nguồn, hạ tầng và dữ liệu khách hàng. Việc này đi xa hơn trình diễn POC trong môi trường riêng vốn có thể chưa phản ánh các đặc điểm phức tạp của môi trường khách hàng. Kiến trúc sư giải pháp thiết kế hệ thống và xác định kiến trúc, còn FDE hỗ trợ triển khai, tùy chỉnh, đưa hệ thống vào vận hành trong hệ sinh thái của khách hàng. Tại nhiều công ty lấy AI làm trọng tâm như OpenAI, Anthropic và Palantir Technologies, FDE phối hợp với khách hàng doanh nghiệp để biến năng lực AI thành giải pháp kinh doanh hoạt động thực tế. Vai trò này đã tồn tại từ trước, chủ yếu trong một số nhóm ở nhà cung cấp phần mềm. Với GenAI, vai trò nổi bật hơn vì khách hàng muốn thấy giá trị được chứng minh trước khi đưa khối lượng công việc AI lên production.

Trong bối cảnh AI tạo sinh, vai trò càng quan trọng. Nhiều tổ chức thử nghiệm ChatGPT, Gemini, Claude. Để ứng dụng thực tế, doanh nghiệp cần tích hợp mô hình an toàn vào ứng dụng, kết nối dữ liệu nội bộ, quản lý hiệu năng, kiểm soát chi phí và đảm bảo tuân thủ. Tư duy FDE trở nên thiết yếu ở đây.

Ví dụ, một công ty bán lẻ muốn dùng AI tạo sinh để tự động viết mô tả sản phẩm và trả lời yêu cầu hỗ trợ. Kiến trúc sư giải pháp thiết kế kiến trúc, xác định API, kiểm soát bảo mật, chiến lược mở rộng và chi phí. Khi giải pháp tiến đến production, các vấn đề thực tế xuất hiện. Câu trả lời AI có thể lệch giọng thương hiệu, chi phí tăng vì dùng quá nhiều token, dữ liệu nhạy cảm có thể vô tình lộ trong prompt.

FDE tham gia tinh chỉnh prompt, triển khai **retrieval-augmented generation — RAG**, tạo sinh có tăng cường truy xuất, tối ưu lựa chọn mô hình, bổ sung cache và đảm bảo tích hợp an toàn với hệ thống doanh nghiệp. Họ làm sát nhóm kỹ sư khách hàng để giải quyết vấn đề thực tế nhanh chóng. Đây là công việc kỹ thuật trực tiếp, tập trung thực thi và gắn với mục tiêu kinh doanh.

Trước đây, vai trò của bạn chủ yếu tập trung vào tài liệu, rà soát thiết kế và chọn công nghệ. Trong thời đại AI tạo sinh, bạn còn được kỳ vọng kiểm chứng ý tưởng nhanh, làm POC, kiểm tra hành vi AI và hướng dẫn triển khai production. Ranh giới giữa kiến trúc sư giải pháp, kỹ sư AI và FDE ngày càng gần nhau.

> **Ghi chú trong sách.** Tư duy FDE củng cố kiến trúc giải pháp bằng cách giữ quyết định thiết kế sát với thực tế triển khai.

Với tư duy này, bạn phát triển từ người thiết kế hệ thống thành người tạo điều kiện cho đổi mới. Giải pháp có kiến trúc tốt, được kiểm thử, tối ưu và sẵn sàng tạo tác động trong thực tế.

Sau khi tìm hiểu các vai trò kiến trúc sư giải pháp, chúng ta xem xét kỹ hơn những trách nhiệm của họ.

[Tiếp theo — Trách nhiệm của kiến trúc sư](05-trach-nhiem-va-yeu-cau.md)
