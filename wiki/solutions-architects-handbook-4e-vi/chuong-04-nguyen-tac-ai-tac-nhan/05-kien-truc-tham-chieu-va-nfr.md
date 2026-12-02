# Kiến trúc tham chiếu và yêu cầu phi chức năng

[Nội dung chương](README.md) · Trang PDF gốc 189–194

## Kiến trúc tham chiếu cho hệ thống AI tác nhân

Kiến trúc tham chiếu chuyển các nguyên tắc thành thành phần và ranh giới để nhóm triển khai, quản trị. Nó cho thấy hệ thống đặt mục tiêu, áp dụng chính sách, thực hiện công việc và kiểm tra, ghi nhận hành động ở đâu. Đây là điểm khởi đầu. Thành phần cần thiết phụ thuộc mục tiêu và tự chủ được phép.

### Tách lớp điều khiển khỏi lớp thực thi

Nền tảng production cần tách trách nhiệm điều khiển và thực thi. Lớp điều khiển quản lý mục tiêu, chính sách, kế hoạch, phê duyệt, kiểm toán và quản trị. Lớp thực thi chạy tác nhân, truy xuất bộ nhớ, gọi công cụ, tích hợp API và tương tác với dữ liệu.

![Hình 4.6 — Tách lớp điều khiển và lớp thực thi](assets/hinh-4.6.jpg)

*Hình 4.6 — Tách lớp điều khiển và lớp thực thi. [Bản dịch nhãn hình](CHU-TRONG-HINH.md#hình-46).*

Lớp điều khiển đặt quyền, cách đăng ký mục tiêu, chính sách cần áp dụng, điều kiện xin duyệt, cách kiểm toán. Lớp thực thi làm việc qua môi trường chạy tác nhân, bộ nhớ, cổng công cụ, API và nền tảng dữ liệu. Quyết định, chính sách, phê duyệt được quản lý bên ngoài mô hình nên dễ kiểm tra hơn. Ví dụ ngân hàng, lớp điều khiển xác định rà rủi ro khách cần người duyệt. Lớp thực thi truy xuất dữ liệu, kiểm tra hệ thống chính sách và chuẩn bị đề xuất. Cách này giúp dễ theo dõi, bảo vệ và cải tiến.

### Kiến trúc tác nhân theo lớp

Tách trách nhiệm để hệ thống dễ hiểu. Bộ lập kế hoạch hiểu mục tiêu và chia bước. Bộ thực thi gọi công cụ, API hoặc dịch vụ quy trình để làm hành động được phép. Lớp bộ nhớ giữ ngữ cảnh, lấy dữ liệu thích hợp, duy trì tính liên tục qua tác vụ. Bộ phản biện đánh giá kế hoạch, đầu ra và phát hiện suy luận yếu, hành động không an toàn, bằng chứng thiếu trước khi trả kết quả hoặc kích hoạt việc.

![Hình 4.7 — Kiến trúc tác nhân theo lớp](assets/hinh-4.7.jpg)

*Hình 4.7 — Kiến trúc tác nhân theo lớp. [Bản dịch nhãn hình](CHU-TRONG-HINH.md#hình-47).*

Mỗi thành phần có vai trò rõ để kiểm soát tốt hơn. Lớp bộ nhớ cung cấp ngữ cảnh đáng tin. Bộ phản biện kiểm tra kế hoạch, kết quả có an toàn, đầy đủ và có bằng chứng.

Ví dụ hỗ trợ CNTT, bộ lập kế hoạch xác định cần phân tích log, tra runbook, kiểm tra sức khỏe dịch vụ. Bộ thực thi gọi công cụ giám sát, API ticket và hệ thống cấu hình. Bộ nhớ cung cấp lịch sử sự cố, mẫu lỗi đã biết, runbook được phê duyệt. Bộ phản biện kiểm tra bằng chứng cho khắc phục và yêu cầu phê duyệt. Ngân hàng hoặc nhà cung cấp SaaS có thể giảm thời gian ứng phó nhưng vẫn cần người duyệt những việc rủi ro cao như khởi động lại dịch vụ production, đổi quy tắc tường lửa hoặc quay lui triển khai.

Tích hợp qua API, sự kiện, hàng đợi, hệ thống quy trình, cổng công cụ để giới hạn quyền vào cơ sở dữ liệu hoặc production. Dùng API khi cần kết quả, xác nhận ngay, chẳng hạn lấy số dư trước khi chuẩn bị phản hồi. Cách này phụ thuộc trực tiếp vào độ trễ, tính sẵn sàng của dịch vụ. Dùng sự kiện hoặc hàng đợi cho công việc dài, thay đổi trạng thái và tác vụ tiếp tục độc lập. Cách này tăng chống chịu, đồng thời cần xử lý nhất quán cuối cùng, thông điệp trùng hoặc sai thứ tự. Cả hai phải xác định quyền, kiểm tra đầu vào, ghi kết quả, thử lại an toàn. Hợp đồng có kiểu, cấp quyền, có thể quan sát và idempotent khi có thể. Cổng công cụ kiểm tra yêu cầu trước khi chạy, ghi kết quả sau thực thi.

Khả năng quan sát phải đo cả sức khỏe và hành vi. Bên cạnh độ trễ, tỷ lệ lỗi, thông lượng, theo dõi tỷ lệ thành công, tỷ lệ duyệt, tần suất chuyển cấp, vi phạm chính sách, mẫu gọi công cụ, chất lượng truy xuất, lỗi bộ đánh giá, sửa đổi của người dùng. Dùng phản hồi để cải thiện prompt, chính sách, truy xuất, công cụ và quy trình.

## Yêu cầu phi chức năng cho AI tác nhân

Các NFR vẫn như hệ thống doanh nghiệp khác, nhưng phạm vi rộng hơn. Độ tin cậy còn bao gồm giữ trạng thái, tránh lặp hành động nguy hiểm hoặc tiếp tục kế hoạch đã lỗi. Bảo mật bao gồm quyền công cụ, chống prompt injection, ngăn lộ dữ liệu và quản trị bộ nhớ. Hiệu năng còn gồm chi phí suy luận, độ trễ truy xuất và tiến độ người dùng nhìn thấy ở tác vụ dài.

| NFR | Vấn đề kiến trúc | Cách thiết kế |
|---|---|---|
| Độ tin cậy | Tác nhân lỗi giữa kế hoạch hoặc thử lại bước không an toàn. | Lưu bền trạng thái, dùng công cụ idempotent, định nghĩa thử lại và chuyển cấp. |
| Bảo mật | Tác nhân tiếp cận công cụ, dữ liệu, nội dung ngoài. | Đặc quyền tối thiểu, danh sách công cụ được phép, cô lập bí mật và chống prompt injection. |
| Hiệu năng | Suy luận, truy xuất làm tăng độ trễ. | Chuyển việc đơn giản sang dịch vụ xác định, cache ngữ cảnh, truyền tiến độ liên tục. |
| Chi phí | Suy luận nhiều bước tiêu tốn token và lần gọi công cụ. | Đặt ngân sách, định tuyến mô hình, tóm tắt bộ nhớ, dừng vòng lặp ít giá trị. |
| Tuân thủ | Quyết định tự chủ có thể cần bằng chứng kiểm toán. | Lưu mục tiêu, kế hoạch, bằng chứng, kiểm tra chính sách, phê duyệt, lần gọi công cụ và kết quả. |
| Khả năng bảo trì | Mô hình, công cụ, chính sách đổi thường xuyên. | Dịch vụ mô-đun, phiên bản prompt và chính sách, bộ kiểm thử hồi quy. |

*Bảng 4.3 — Yêu cầu phi chức năng của kiến trúc AI tác nhân.*

Xử lý từ thiết kế vì tác nhân suy luận, truy xuất, gọi công cụ và có thể hành động, tác động đồng thời nhiều thuộc tính. Điều đó hỗ trợ vận hành an toàn, quản trị và áp dụng thực tế.

### Độ tin cậy và khả năng chống chịu

Bắt đầu từ trạng thái rõ. Tác vụ dài phải tiếp tục được sau khi ứng dụng khởi động lại, lỗi mô hình, timeout mạng hoặc công cụ lỗi. Hệ thống phải biết bước nào xong, bước nào lỗi và thử lại có an toàn không. Điều phối quy trình và lập kế hoạch tách thực thi hỗ trợ giữ trạng thái ngoài mô hình.

Tính chống chịu cũng cần idempotency. Thử lại lời gọi công cụ cần tránh thanh toán trùng, mở nhiều ticket, gửi nhiều lần thông báo. Với hành động không đảo ngược hoặc bên ngoài nhìn thấy được, dùng khóa idempotency, token phê duyệt và kiểm chứng sau hành động.

### Bảo mật và quyền riêng tư

Giả định tác nhân đọc nội dung không đáng tin. Email, ticket, web, tài liệu và tin nhắn có thể chứa chỉ dẫn độc hại. Tách chỉ dẫn hệ thống, chính sách đáng tin khỏi nội dung truy xuất. Coi nội dung truy xuất là dữ liệu. Cổng công cụ vẫn kiểm tra hành động dù mô hình đề nghị đầy tự tin.

Kho bộ nhớ, chỉ mục vector, log, bộ dữ liệu đánh giá đều có thể giữ thông tin nhạy cảm. Tìm kiếm tương đồng thiếu bộ lọc có thể trả dữ liệu hạn chế hoặc để lộ sự tồn tại của hồ sơ nhạy cảm ngay cả khi người gọi không mở được tài liệu. Embedding thô có thể làm lộ phần nội dung gốc, gồm dữ liệu nhận dạng cá nhân (PII). Áp dụng bộ lọc quyền và tenant ngay lúc truy xuất, giới hạn truy cập embedding, loại PII không cần trước khi lập chỉ mục.

Giảm thiểu dữ liệu ở từng lớp. Chỉ cần phân khúc khách thì lưu phân khúc. Chỉ cần điều khoản chính sách thì lấy tài liệu liên quan. Tóm tắt có thông tin cá nhân vẫn phải tuân theo quy định lưu giữ.

### Hiệu năng và chi phí

Nhiều bước suy luận, truy xuất lặp, gọi công cụ, đánh giá và nhiều tác nhân làm tăng chi phí. Đặt số vòng lặp tối đa, định tuyến mô hình, cache ngữ cảnh, giới hạn truy xuất, ngân sách token. Mô hình nhỏ hoặc dịch vụ xác định có thể xử lý phân loại, trích xuất, kiểm tra đơn giản.

Thiết kế hiệu năng từ trải nghiệm người dùng. Một số luồng cần phản hồi ngay. Tác vụ dài cần hiện tiến độ, trạng thái trung gian, thời gian dự kiến. Streaming, tác vụ nền, thông báo và hàng đợi rà soát giúp người dùng biết hệ thống đang làm gì, kể cả khi chưa có kết quả cuối.

### Khả năng bảo trì và quản lý thay đổi

Mô hình, prompt, chính sách, schema công cụ, quy tắc nghiệp vụ thường đổi. Quản lý phiên bản prompt, chính sách, cấu hình truy xuất, quy tắc đánh giá. Khi có sự cố production, truy ngược được phiên bản tại thời điểm ra quyết định.

Kiểm thử hồi quy trước khi triển khai prompt, chính sách, mô hình, chỉ mục truy xuất mới. Phát lại kịch bản đại diện, so kết quả. Điều này đặc biệt quan trọng trong quy trình chịu quản lý vì thay đổi nhỏ có thể đổi cách ra quyết định.

[Tiếp theo — Kiểm thử và sẵn sàng vận hành](06-kiem-thu-va-van-hanh.md)
