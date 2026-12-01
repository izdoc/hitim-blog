# Các khối kiến trúc ứng dụng và những họ mô hình GenAI

[Nội dung chương](README.md) · Trang PDF gốc 90–95

## Những khối thành phần chính của kiến trúc ứng dụng GenAI

Kiến trúc sư cần hiểu kiến trúc ứng dụng bao quanh mô hình nền tảng, dù chưa cần nắm mọi chi tiết toán học bên trong. Hệ thống GenAI production là tập hợp các lớp quản lý trải nghiệm người dùng, ngữ cảnh, bảo mật, quyền truy cập mô hình, chi phí, đánh giá và vận hành.

Khi thiết kế AI cho doanh nghiệp, bạn chịu trách nhiệm tạo hệ thống có thể mở rộng, an toàn, phù hợp mục tiêu kinh doanh. Hình sau tập trung vào các lớp và trách nhiệm, còn phần dưới giải thích chi tiết.

![Hình 2.2 — Các khối thành phần của hệ thống GenAI](assets/hinh-2.2.png)

*Hình 2.2 — Các khối thành phần của hệ thống GenAI. Hình gốc từ sách. [Bản dịch chữ trong hình](CHU-TRONG-HINH.md).*

### Lớp hạ tầng và tính toán

Lớp này cung cấp tính toán, lưu trữ, mạng và khả năng chống chịu để chạy khối lượng công việc AI. Thành phần phổ biến gồm endpoint mô hình được quản lý, GPU hoặc phần cứng tăng tốc, hàm serverless, container, lưu trữ, kiểm soát mạng và lựa chọn khu vực triển khai.

Bạn quyết định suy luận chạy ở đâu, hệ thống mở rộng thế nào, quản lý độ trễ ra sao, chuyển đổi dự phòng khi có lỗi bằng cách nào và kiểm soát chi phí thế nào. Rủi ro chính gồm nghẽn năng lực xử lý, chi phí suy luận cao, thiết kế khu vực chưa tốt và kế hoạch chống chịu yếu.

### Lớp điều phối và quản trị

Lớp này kiểm soát cách áp dụng prompt, quy trình, chính sách và kiểm tra an toàn. Thành phần phổ biến gồm cổng truy cập mô hình, điều phối prompt, dịch vụ chính sách và hàng rào bảo vệ, bộ máy quy trình, log kiểm toán, định tuyến phê duyệt.

Bạn quyết định yêu cầu nào được phép, dữ liệu nào được sử dụng, khi nào cần rà soát câu trả lời và ghi lại quyết định ra sao. Rủi ro chính gồm prompt injection, truy cập dữ liệu trái phép, thiếu bằng chứng kiểm toán, thực thi chính sách yếu.

### Lớp ngữ cảnh và dữ liệu

Lớp này cung cấp ngữ cảnh doanh nghiệp đáng tin cậy. Thành phần gồm kho tài liệu, pipeline dữ liệu, metadata, cơ sở dữ liệu vector, chỉ mục tìm kiếm, dịch vụ truy xuất và bộ lọc quyền.

Bạn quyết định nguồn nào đáng tin, cách chia dữ liệu thành đoạn và đánh chỉ mục, quản lý độ mới và thực thi kiểm soát truy cập trong lúc truy xuất. Rủi ro gồm dữ liệu cũ, metadata kém, chất lượng truy xuất thấp, lộ thông tin người dùng chưa được phép xem.

### Lớp trí tuệ

Lớp này gồm mô hình nền tảng, cấu hình suy luận, mẫu prompt, logic đánh giá và định dạng câu trả lời. Bạn thường dùng mô hình qua dịch vụ được quản lý, nhưng vẫn cần hiểu phương thức dữ liệu, độ trễ, chi phí, cửa sổ ngữ cảnh, tùy chọn tùy chỉnh và yêu cầu quản trị.

Bạn quyết định họ mô hình phù hợp, sử dụng kỹ thuật prompt, RAG, tinh chỉnh hay định tuyến mô hình và cách kiểm thử chất lượng đầu ra. Rủi ro gồm ảo giác, chi phí token cao, sự trôi dạt của mô hình, khẳng định thiếu bằng chứng và khả năng giải thích kém.

### Lớp ứng dụng

Lớp này đưa năng lực AI đến người dùng, hệ thống. Thành phần gồm giao diện chat, cổng thông tin, API, hàng đợi quy trình, màn hình rà soát, thông báo, thu thập phản hồi.

Bạn quyết định cách người dùng gửi prompt, cách rà soát câu trả lời, xử lý lỗi và dùng phản hồi để cải thiện. Rủi ro gồm trải nghiệm kém, ranh giới tin cậy thiếu rõ ràng, thiếu phương án dự phòng và phụ thuộc quá mức vào nội dung được tạo.

Thiết kế theo các lớp đưa cuộc thảo luận từ chọn mô hình sang kiến trúc doanh nghiệp. Trợ lý chính sách ngân hàng cho thấy lựa chọn mô hình chỉ là một quyết định trong nhiều quyết định. Hạ tầng giữ dịch vụ sẵn sàng, lớp dữ liệu truy xuất chính sách hiện hành mà nhân viên được phép xem, lớp quản trị ghi lại cách câu trả lời được tạo và chuyển câu hỏi nhạy cảm cho người rà soát. Ứng dụng cần trình bày rõ câu trả lời, nguồn. Giao người phụ trách và cơ chế phát hiện lỗi cho từng lớp giúp trợ lý dễ bảo vệ, giám sát, cải tiến.

Tiếp theo là các kiến trúc mô hình tạo sinh chủ yếu.

## Những kiến trúc mô hình GenAI phổ biến

Mỗi kiến trúc mô hình phù hợp bài toán khác nhau. Hiểu sự đánh đổi giúp bạn hướng dẫn các bên lựa chọn có cơ sở. Kiến trúc sư thường dùng mô hình qua dịch vụ được quản lý, nhưng vẫn cần hiểu các họ chính vì chúng ảnh hưởng độ trễ, chi phí, phương thức dữ liệu, khả năng giải thích, tùy chỉnh, đánh giá và quản trị.

- **GAN — Generative Adversarial Network**, mạng đối sinh, sử dụng hai mạng nơ-ron gồm bộ sinh và bộ phân biệt. Bộ sinh tạo ví dụ tổng hợp, bộ phân biệt đánh giá chúng có giống thật không. GAN tạo được ảnh và dữ liệu tổng hợp chân thực, nhưng huấn luyện có thể thiếu ổn định. Vấn đề thường gặp là **mode collapse**, khi bộ sinh chỉ tạo được ít biến thể và thiếu đa dạng.
- **VAE — Variational Autoencoder**, bộ tự mã hóa biến phân, sử dụng kiến trúc mã hóa–giải mã. Bộ mã hóa ánh xạ đầu vào vào không gian tiềm ẩn được nén, bộ giải mã tái tạo hoặc sinh dữ liệu từ biểu diễn đó. VAE hữu ích cho phát hiện bất thường, mô phỏng, nén, khám phá mẫu. Chất lượng không gian tiềm ẩn ảnh hưởng mức hữu ích, chân thực của đầu ra.
- **Mô hình dựa trên transformer** sử dụng cơ chế attention để hiểu quan hệ giữa token trong ngữ cảnh. Đây là nền tảng của phần lớn LLM hiện đại dùng để tóm tắt, hỏi đáp, tạo mã, hội thoại. Cần chú ý kích thước cửa sổ ngữ cảnh, độ trễ suy luận, chi phí token, khả năng bám nguồn và kiểm chứng đầu ra.

Các họ khác gồm mô hình khuếch tán để tạo ảnh, video chất lượng cao; mô hình chuỗi sang chuỗi để dịch, tóm tắt; mô hình đa phương thức xử lý nhiều loại đầu vào. Nếu nhóm tinh chỉnh hoặc huấn luyện, cần xem xét siêu tham số như learning rate, batch size, số epoch, temperature khi sinh và kỹ thuật regularization để giảm overfitting.

Hai bảng sau so sánh các cách tiếp cận qua ví dụ doanh nghiệp. Những nhóm này có thể giao nhau. Mô hình chuỗi sang chuỗi hoặc đa phương thức cũng có thể sử dụng transformer.

| Cách tiếp cận | Mục đích chính | Ví dụ doanh nghiệp |
|---|---|---|
| GAN | Bộ sinh tạo mẫu, bộ phân biệt kiểm tra mức giống thật. | Nhà sản xuất tạo ảnh tổng hợp của lỗi hiếm để bổ sung tập ảnh đã được kiểm tra. |
| VAE | Bộ mã hóa học biểu diễn xác suất; bộ giải mã tái tạo hoặc sinh mẫu. | Nhà máy tìm hiểu mẫu cảm biến liên quan hành vi thiết bị bất thường. |
| Mô hình ngôn ngữ transformer | Dùng attention và ngữ cảnh token để tạo văn bản, mã. | Trợ lý chính sách ngân hàng soạn câu trả lời từ tài liệu được phê duyệt, truy xuất theo quyền nhân viên. |
| Mô hình khuếch tán | Sinh ảnh hoặc nội dung khác bằng cách học đảo ngược quá trình thêm nhiễu. | Nhà bán lẻ tạo bản nháp ảnh chiến dịch cho nhóm tiếp thị duyệt. |
| Mô hình chuỗi sang chuỗi | Chuyển chuỗi đầu vào thành chuỗi đầu ra, thường dùng thiết kế mã hóa–giải mã. | Công ty bảo hiểm dịch thư bồi thường tiêu chuẩn để rà soát trước khi gửi. |
| Mô hình đa phương thức | Xử lý hoặc tạo nhiều kiểu dữ liệu như văn bản, hình ảnh. | Trợ lý bảo hiểm xem ảnh thiệt hại cùng yêu cầu bồi thường bằng văn bản để hỗ trợ chuyên viên giám định. |

*Bảng 2.2a — Cách tiếp cận mô hình, mục đích và ví dụ doanh nghiệp.*

| Cách tiếp cận | Điểm mạnh và giới hạn | Hướng dẫn lựa chọn |
|---|---|---|
| GAN | Tạo mẫu chân thực, nhưng huấn luyện có thể thiếu ổn định hoặc bỏ sót một số biến thể. | Cân nhắc cho dữ liệu hình ảnh tổng hợp khi có thể kiểm chứng độ bao phủ, chất lượng, quyền riêng tư. |
| VAE | Hữu ích để học mẫu dữ liệu, nhưng ảnh sinh ra có thể kém sắc nét hơn cách khác. | Cân nhắc khi hiểu phân phối dữ liệu quan trọng hơn chi tiết hình ảnh. |
| Mô hình ngôn ngữ transformer | Năng lực ngôn ngữ linh hoạt, nhưng trả lời có thể sai và chi phí suy luận có thể tăng. | Dùng cho công việc thiên về ngôn ngữ; kiểm thử bám nguồn, quyền truy cập, độ trễ, chi phí. |
| Mô hình khuếch tán | Chất lượng hình ảnh cao, có thể có vấn đề về độ trễ, sở hữu trí tuệ, an toàn. | Dùng khi chất lượng hình ảnh quan trọng và có quy trình rà soát kiểm soát đầu ra. |
| Mô hình chuỗi sang chuỗi | Chuyển đổi xác định hiệu quả, vẫn cần kiểm tra ý nghĩa, thuật ngữ. | Dùng cho dịch, tóm tắt lặp lại, với thước đo chất lượng rõ ràng. |
| Mô hình đa phương thức | Kết hợp thông tin nhiều định dạng, tăng độ phức tạp dữ liệu, quyền, đánh giá. | Dùng khi tác vụ cần nhiều kiểu đầu vào, đầu ra và từng kiểu được quản trị. |

*Bảng 2.2b — Điểm mạnh của mô hình và hướng dẫn lựa chọn.*

Lựa chọn cần dựa vào khối lượng công việc. Quy trình doanh nghiệp thiên văn bản thường dùng transformer. Tạo ảnh có thể phù hợp mô hình khuếch tán hơn. GAN vẫn hữu ích cho hình ảnh tổng hợp. VAE hữu ích cho biểu diễn phục vụ phân tích hoặc phát hiện bất thường. Quyết định cần xét phương thức dữ liệu, độ trễ, chi phí, tùy chỉnh, khả năng giải thích, mức trưởng thành vận hành.

[Tiếp theo — RAG và quản lý rủi ro](03-rag-va-rui-ro.md)
