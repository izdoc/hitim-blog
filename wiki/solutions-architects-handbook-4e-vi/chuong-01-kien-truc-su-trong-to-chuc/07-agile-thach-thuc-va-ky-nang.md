# Agile, những khó khăn và phát triển kỹ năng

[Nội dung chương](README.md) · Trang PDF gốc 79–83

## Kiến trúc sư giải pháp trong tổ chức Agile

Mô hình Agile ngày càng phổ biến, thể hiện thay đổi đáng kể so với phương pháp quản lý dự án truyền thống. Waterfall đi theo trình tự tuyến tính, còn Agile đề cao tính linh hoạt, phối hợp và thích ứng. Quá trình phát triển được chia thành các phần nhỏ, dễ quản lý, có thể thường xuyên đánh giá lại và điều chỉnh. Cách làm này khuyến khích phản hồi liên tục, sự tham gia của khách hàng xuyên suốt vòng đời dự án. Mô hình truyền thống có cấu trúc cứng hơn, thường tiếp nhận phản hồi ở những giai đoạn nhất định. Tính linh hoạt của Agile đặc biệt phù hợp khi yêu cầu dự kiến còn thay đổi hoặc chưa rõ hoàn toàn từ đầu.

Bạn nghĩ gì khi nói đến kiến trúc sư trong Agile? Có nhiều hiểu lầm, chẳng hạn kiến trúc giải pháp rất phức tạp nhưng Agile sẽ buộc bạn nộp thiết kế ngay hoặc ngay sprint kế tiếp. Một hiểu lầm khác là kiến trúc phát triển bằng Agile sẽ thiếu vững chắc hoặc khó kiểm thử.

Trong Agile, kiến trúc sư cần thiết kế theo vòng lặp, kiểm tra và điều chỉnh. Công việc bao gồm chọn giải pháp phù hợp doanh nghiệp, giao tiếp tốt, tiếp nhận phản hồi liên tục và mô hình hóa theo cách linh hoạt. Nhóm phát triển cần nền tảng kiến trúc vững chắc, khả năng đáp ứng yêu cầu thay đổi và sự hướng dẫn của kiến trúc sư.

Nền tảng kiến trúc Agile cần hướng đến giảm chi phí thay đổi, chất vấn yêu cầu để loại bớt phần không cần thiết, tạo cơ chế nhanh chóng đảo ngược những yêu cầu sai. Kiến trúc sư làm nguyên mẫu để giảm rủi ro, lên kế hoạch thay đổi bằng cách hiểu tác động của nó. Khi thiết kế nguyên mẫu, họ cân bằng nhu cầu các bên và tạo kiến trúc liên kết lỏng để dễ tích hợp mô-đun khác.

Kiến trúc Agile khuyến khích giao diện tách rời, có thể mở rộng, tự động hóa, triển khai nhanh và giám sát. Kiến trúc sư có thể thiết kế tách rời bằng microservice, triển khai nhanh bằng tự động hóa framework kiểm thử và pipeline triển khai liên tục. Chương 3, *Các nguyên tắc thiết kế kiến trúc giải pháp*, trình bày thêm các mẫu kiến trúc liên kết lỏng.

## Những khó khăn thường gặp

Đây là vị trí thú vị, năng động và có nhiều thách thức. Hiểu, xử lý những khó khăn này là điều thiết yếu để thành công.

- **Cân bằng yêu cầu nghiệp vụ và kỹ thuật.** Kiến trúc sư cần đáp ứng mục tiêu kinh doanh đồng thời đảm bảo tính khả thi kỹ thuật. Điều này đòi hỏi hiểu cả nhu cầu kinh doanh và năng lực công nghệ để tìm giải pháp tối ưu cho hai phía.
- **Quản lý độ phức tạp.** Hệ thống và công nghệ phức tạp thường khó hiểu, khó tích hợp. Kiến trúc sư phải xử lý bức tranh kỹ thuật nhiều tầng, tích hợp thành phần đa dạng, đảm bảo tương tác liền mạch.
- **Theo kịp tiến bộ công nghệ.** Công cụ, framework, phương pháp mới liên tục xuất hiện. Kiến trúc sư phải cập nhật tiến bộ và xu hướng ngành để đưa ra giải pháp đổi mới, hiệu quả.
- **Quản lý các bên liên quan.** Công việc trải từ lãnh đạo kinh doanh, lập trình viên, quản lý dự án đến người dùng cuối. Điều hòa kỳ vọng, yêu cầu, ưu tiên khác nhau đòi hỏi nhiều công sức. Giao tiếp, phối hợp, thương lượng hiệu quả là thiết yếu.
- **Đáp ứng khả năng mở rộng và hiệu năng.** Giải pháp phải xử lý lượng dữ liệu, tải người dùng tăng và yêu cầu kinh doanh thay đổi. Khả năng mở rộng, hiệu năng, độ tin cậy giúp đáp ứng tăng trưởng tương lai và duy trì hiệu quả.
- **Bảo mật và tuân thủ.** Bảo vệ dữ liệu, tuân thủ quy định là mối quan tâm lớn. Kiến trúc sư cần đưa biện pháp bảo mật vững chắc, kỹ thuật mã hóa và khung tuân thủ vào thiết kế để bảo vệ dữ liệu nhạy cảm, đáp ứng tiêu chuẩn ngành.
- **Giải quyết yêu cầu mâu thuẫn.** Các bên thường có yêu cầu, ưu tiên xung đột. Kiến trúc sư phải xử lý, xác định sự đánh đổi và tìm phương án thỏa hiệp tốt nhất cho mục tiêu chung.
- **Quản lý ràng buộc dự án.** Công việc diễn ra trong giới hạn ngân sách, tiến độ, nguồn lực. Cần quyết định có cơ sở, tối ưu phân bổ nguồn lực và thích ứng diễn biến dự án để triển khai thành công.
- **Ứng dụng công nghệ đám mây.** Khi đám mây phổ biến, khai thác hiệu quả nền tảng, dịch vụ là một thách thức. Kiến trúc sư cần hiểu chi tiết kiến trúc, mô hình triển khai và công cụ riêng của nhà cung cấp để thiết kế giải pháp có thể mở rộng, hiệu quả chi phí.
- **Học hỏi và phát triển kỹ năng liên tục.** Tốc độ thay đổi công nghệ đòi hỏi đầu tư học tập, tiếp nhận kiến thức mới, nâng chuyên môn và cập nhật cách làm tốt để duy trì hiệu quả trong công việc.

Nhận diện và chủ động giải quyết các khó khăn giúp kiến trúc sư xử lý sự phức tạp của vai trò, cung cấp giải pháp thành công, đáp ứng mục tiêu kinh doanh và yêu cầu kỹ thuật.

## Phát triển kỹ năng cho kiến trúc sư giải pháp

Để phát triển trong nghề, bạn cần xây dựng kỹ năng có hệ thống. Vai trò đòi hỏi kiến thức vượt ra ngoài một ngôn ngữ lập trình, nhà cung cấp đám mây hay mẫu kiến trúc. Bạn cần đủ sâu để hướng dẫn nhóm kỹ thuật, đủ rộng để kết nối thiết kế ứng dụng, hạ tầng, dữ liệu, bảo mật, vận hành và mục tiêu kinh doanh.

- **Nền tảng kỹ thuật.** Hiểu vững phát triển ứng dụng, API, cơ sở dữ liệu, mạng, hạ tầng, định danh, bảo mật, vận hành. Nền tảng này giúp đánh giá thiết kế có thể triển khai và vận hành tin cậy hay không.
- **Kiến trúc và thiết kế.** Học cách thiết kế hệ thống có thể mở rộng, an toàn, chống chịu và dễ bảo trì. Hiểu mẫu kiến trúc, phương pháp tích hợp, thiết kế dữ liệu, NFR, sự đánh đổi và kỹ thuật viết tài liệu.
- **Đám mây.** Hiểu các nền tảng lớn như AWS, Microsoft Azure, Google Cloud. Nắm dịch vụ cốt lõi, mô hình triển khai, dịch vụ được quản lý, bảo mật, tối ưu chi phí, tính sẵn sàng cao, khôi phục sau thảm họa và mẫu di chuyển.
- **AI và GenAI.** Hiểu mô hình nền tảng, RAG, embedding, kho vector, gọi công cụ, quy trình tác nhân, quản lý prompt và đánh giá mô hình phù hợp kiến trúc doanh nghiệp thực tế ra sao. Hiểu các rủi ro ảo giác, prompt injection, rò rỉ dữ liệu, độ trễ và chi phí tăng.
- **Kỹ năng mềm và lãnh đạo.** Phát triển giao tiếp, điều phối thảo luận, quản lý các bên liên quan, thương lượng, ra quyết định. Bạn thường phải giải thích thiết kế phức tạp cho người ngoài kỹ thuật và giúp các nhóm thống nhất sự đánh đổi khả thi.
- **Chứng chỉ và hồ sơ năng lực.** Chứng chỉ có thể xác nhận kiến thức, còn kinh nghiệm thực hành có giá trị lớn hơn. Hãy xây dựng dự án nhỏ, viết tài liệu kiến trúc, tạo sơ đồ, tham gia rà soát thiết kế và luyện giải thích rõ sự đánh đổi.

Kỹ năng đám mây và AI đã trở thành công cụ của kiến trúc sư hiện đại, dựa trên nền tảng kỹ thuật và kiến trúc vững chắc. Khi đề xuất dịch vụ mới, kiến trúc sư cần đánh giá khả năng cải thiện kết quả kinh doanh, giảm rủi ro và tổ chức có thể vận hành an toàn hay không.

Bạn có thể tìm hiểu thêm về phát triển nghề kiến trúc sư giải pháp trong sách *Solutions Architect's Interview: Winning strategies and effective tactics for interview success*. [Liên kết sách được dẫn trong bản gốc](https://www.amazon.com/gp/product/1806382970/)

## Tổng kết chương

Chương này trình bày vai trò kiến trúc sư giải pháp trong tổ chức, trách nhiệm, kỹ năng và khó khăn. Bạn đã tìm hiểu kiến trúc giải pháp bao gồm những gì, vai trò phát triển ra sao và cách kết nối quyết định kỹ thuật với mục tiêu kinh doanh. Chương cũng xem xét AI tạo sinh đang thay đổi kiến thức, công cụ mà kiến trúc sư cần có.

Chương giới thiệu các vai trò tổng quát, chuyên sâu, bao gồm kiến trúc sư tiền bán hàng đang ngày càng nổi bật. Bạn cũng đã tìm hiểu kiến trúc sư GenAI, AI tác nhân và mô hình FDE.

Các trách nhiệm được trình bày gồm phân tích yêu cầu người dùng, xác định NFR, phối hợp các bên liên quan, quản lý ràng buộc kiến trúc, chọn công nghệ, xây dựng POC, thiết kế, cung cấp giải pháp, đảm bảo vận hành và bảo trì sau ra mắt, truyền bá công nghệ.

Chương đề cập sự tham gia của kiến trúc sư trong nhóm Agile, nhấn mạnh phối hợp, thích ứng và cải tiến liên tục trong quá trình phát triển. Cuối cùng là những khó khăn thường gặp và nhu cầu phát triển kỹ năng liên tục, bao gồm kỹ năng AI tạo sinh.

Chương tiếp theo trình bày kiến trúc AI tạo sinh và AI tác nhân, gồm nguyên tắc, thành phần và các yếu tố định hình hệ thống này.

[Trở về nội dung chương](README.md)
