# Các loại kiến trúc AI tác nhân

[Nội dung chương](README.md) · Trang PDF gốc 168–177

## Các loại kiến trúc cho hệ thống AI tác nhân

Loại kiến trúc là quyết định thiết kế đầu tiên. Nó xác định mức tự chủ, vai trò con người, nơi lưu trạng thái quy trình, cách cung cấp công cụ và mức độ quản trị cần thiết. Kiến trúc quá đơn giản có thể thiếu tin cậy. Kiến trúc quá phức tạp có thể tăng chi phí, thời gian xử lý mà ít tạo thêm giá trị.

![Hình 4.1 — Các loại kiến trúc AI tác nhân](assets/hinh-4.1.jpg)

*Hình 4.1 — Các loại kiến trúc AI tác nhân. [Bản dịch nhãn hình](CHU-TRONG-HINH.md#hình-41).*

Hình 4.1 trình bày sự phát triển từ các dạng đơn giản đến phức tạp hơn.

- **Copilot hỗ trợ.** AI đề xuất hoặc tóm tắt. Con người rà soát và quyết định cuối.
- **Tác nhân dùng công cụ.** Một tác nhân thực hiện công việc có phạm vi hẹp bằng công cụ, API hoặc hệ thống doanh nghiệp đã được duyệt.
- **Tác nhân dựa trên RAG.** Tác nhân truy xuất thông tin đáng tin từ nguồn được phê duyệt trước khi trả lời hay đề xuất.
- **Tác nhân theo quy trình điều phối.** Tác nhân theo quy trình xác định trước. Trạng thái, phê duyệt và các bước được quản lý bên ngoài mô hình.
- **Kiến trúc lập kế hoạch và thực thi.** Một thành phần chia mục tiêu thành bước, thành phần khác thực thi hành động được phép.
- **Kiến trúc nhiều tác nhân.** Các tác nhân chuyên biệt phối hợp giải quyết nhiệm vụ phức tạp trải qua nhiều phạm vi hoặc trách nhiệm.

Hiểu bản chất bài toán kinh doanh trước khi chọn. Trong nhiều tình huống, copilot hoặc một tác nhân dùng công cụ đã đủ tăng năng suất, giảm việc thủ công.

| Loại kiến trúc | Phù hợp nhất | Điểm thiết kế chính |
|---|---|---|
| Copilot hỗ trợ | Tăng năng suất chuyên gia, quy trình rà soát | Giữ quyền kiểm soát cho con người và hiển thị nguồn. |
| Một tác nhân dùng công cụ | Tác vụ hẹp với API hoặc hành động được duyệt | Giới hạn công cụ, kiểm tra đầu vào trước thực thi. |
| Tác nhân dựa trên RAG | Công việc doanh nghiệp cần nhiều tri thức | Quản lý chất lượng truy xuất, độ mới, quyền. |
| Tác nhân theo quy trình điều phối | Quy trình lặp lại, chuyển trạng thái rõ | Lưu trạng thái bên ngoài mô hình. |
| Lập kế hoạch và thực thi | Công việc phức tạp, cần chia bước | Tách lập kế hoạch khỏi thực thi và đánh giá. |
| Nhiều tác nhân | Chuyên gia phối hợp qua nhiều miền nghiệp vụ | Định nghĩa hợp đồng giao tiếp, xử lý xung đột, trạng thái chung. |

*Bảng 4.1 — Ghép loại kiến trúc với nhu cầu doanh nghiệp.*

Chọn theo mức tự chủ, độ phức tạp quy trình, độ nhạy dữ liệu và yêu cầu quản trị. Hỗ trợ kỹ sư đọc log sự cố có thể chỉ cần copilot. Tự động hóa rà soát khoản vay có thể cần điều phối quy trình hoặc kiến trúc có người duyệt, quản lý rõ trạng thái, phê duyệt và dấu vết kiểm toán.

## Kiến trúc copilot hỗ trợ

Đây là dạng có mức tự chủ thấp nhất. Hệ thống hỗ trợ hiểu thông tin, chuẩn bị nội dung, so sánh phương án, đề xuất bước tiếp theo. Quyền thay đổi trạng thái nghiệp vụ thuộc về con người. Kiến trúc hữu ích cho chuyên viên phân tích, lập trình viên, kiến trúc sư, nhóm hỗ trợ, pháp lý và nhân sự tri thức muốn làm nhanh hơn mà vẫn giữ trách nhiệm.

Thành phần cốt lõi gồm giao diện, cơ chế bám nguồn hoặc truy xuất, dịch vụ mô hình, ghi rõ nguồn và thu phản hồi. Cho người dùng xem bằng chứng, chấp nhận, sửa hoặc bác đề xuất. Đây thường là bước khởi đầu phù hợp vì xây được niềm tin, thu phản hồi và tránh cấp tự chủ quá sớm.

Ví dụ, nhóm kiến trúc doanh nghiệp dùng copilot so sánh phương án, tóm tắt tài liệu dịch vụ đám mây, soạn bản nháp tài liệu kiến trúc và tìm yêu cầu phi chức năng còn thiếu. Kiến trúc sư làm nhanh hơn và vẫn quyết định nội dung thiết kế cuối.

Rủi ro chính là tin quá mức. Người dùng có thể chấp nhận câu trả lời tự tin nhưng thiếu dữ kiện nếu giao diện không chỉ ra nguồn, giả định và độ bất định. Cần có trích dẫn, dấu hiệu về độ tin cậy, nội dung sửa được, nút phản hồi. Hành động gợi ý tiếp tục ở mức đề xuất cho đến khi thiết kế chủ động chuyển sang mẫu dùng công cụ.

## Kiến trúc một tác nhân dùng công cụ

Một tác nhân được phép gọi công cụ đã duyệt để tìm cơ sở tri thức, truy vấn cơ sở dữ liệu, tạo ticket, gửi thông báo hoặc gọi API nghiệp vụ. Phạm vi hẹp, đủ tạo hành động hữu ích. Cách này phù hợp quy trình có giới hạn và bộ công cụ đã được hiểu rõ.

Trọng tâm là quản trị công cụ. Cung cấp qua giao diện có kiểu, schema đầu vào và đầu ra rõ, xác thực, phân quyền, giới hạn tốc độ, timeout và ghi log. Tách công cụ đọc với công cụ ghi. Hành động không thể đảo ngược cần kiểm tra chính sách hoặc phê duyệt.

Đặt cổng công cụ giữa tác nhân và hệ thống doanh nghiệp. Cổng cung cấp danh mục kiểm soát được, thực thi xác thực, phân quyền, kiểm tra schema, giới hạn tốc độ và ghi log kiểm toán. Tác nhân đề nghị gọi công cụ, nền tảng quyết định có cho phép hay không. Bảo mật và quản trị nằm ngoài mô hình.

Ví dụ, tác nhân hỗ trợ có thể được phép xem trạng thái đơn, tóm tắt lịch sử tài khoản, tạo hồ sơ hỗ trợ. Nó có thể hoàn tiền dưới ngưỡng khi bộ máy chính sách xác nhận đủ điều kiện. Khoản hoàn lớn, đóng tài khoản, khiếu nại pháp lý, hồ sơ gian lận được chuyển người duyệt. Đây là cách áp dụng tự chủ có kiểm soát.

## Kiến trúc tác nhân dựa trên RAG

Tác nhân dùng tri thức doanh nghiệp hỗ trợ quyết định và trả lời. Truy xuất giúp bám nguồn, còn độ chính xác cần được kiểm chứng. Kiểm tra tài liệu khi nạp, giữ chỉ mục mới, thi hành quyền lúc truy xuất, đánh giá truy vấn đại diện có lấy đúng bằng chứng. Đánh giá câu trả lời về tính đúng thực tế, trích dẫn và tuân thủ trước khi dùng trong production.

Thiết kế truy xuất bao gồm miền dữ liệu, người sở hữu tài liệu, độ mới, độ mật, cách cập nhật embedding, bộ lọc metadata, xếp hạng nguồn và yêu cầu trích dẫn. Vì truy xuất ảnh hưởng đến hành động, lấy sai dữ liệu có thể dẫn đến quyết định tệ. Lọc thông tin nhạy cảm theo vai trò và ngữ cảnh tác vụ.

Tách pipeline nạp tri thức khỏi đường truy xuất ở thời gian chạy. Nạp dữ liệu xử lý phân tích tài liệu, chia đoạn, làm giàu metadata, phân loại, tạo embedding, lập chỉ mục và kiểm tra chất lượng. Truy xuất khi chạy xử lý biến đổi truy vấn, lọc, xếp hạng, xếp hạng lại, ghép ngữ cảnh và ghi rõ nguồn. Tách trách nhiệm giúp dễ vận hành.

Tầng truy xuất phải tuân thủ chính sách doanh nghiệp. Tác nhân bán hàng chỉ lấy tài liệu kỹ thuật mật khi định danh và tác vụ được phép. Tác nhân y tế cần giới hạn hồ sơ bệnh nhân theo hồ sơ liên quan, kể cả khi hồ sơ khác giống về ngữ nghĩa. Thực thi kiểm tra định danh, đồng ý, vùng, phân loại dữ liệu và mục đích sử dụng.

## Kiến trúc tác nhân theo quy trình điều phối

Bộ máy quy trình hoặc máy trạng thái kiểm soát bước của tác nhân. Tác nhân tóm tắt, phân loại, suy luận, đề xuất trong từng bước. Quy trình quản lý chuyển trạng thái. Mẫu này phù hợp xử lý bồi thường, tiếp nhận đối tượng mới, quản lý sự cố, mua sắm, rà soát tuân thủ.

Lợi ích chính là khả năng dự đoán. Kiến trúc đổi một phần linh hoạt để lấy sự nhất quán. Quy trình lưu bước hiện tại, dữ liệu cần thiết, phê duyệt còn chờ và công việc kế tiếp. Mô hình suy luận trong phạm vi bước. Thêm đường đi cần cập nhật quy trình, trường hợp bất ngờ có thể chuyển người xử lý. Kiến trúc này thường phù hợp môi trường chịu quản lý vì hỗ trợ kiểm toán, quay lui, theo dõi vận hành.

Cách này hiệu quả khi tổ chức đã định nghĩa quy trình. Ví dụ, tiếp nhận nhà cung cấp có thể gồm thu tài liệu, kiểm tra thuế, sàng lọc cấm vận, xem hợp đồng, duyệt rủi ro và thiết lập ERP. Tác nhân hỗ trợ trích xuất, tóm tắt, kiểm tra và xử lý ngoại lệ. Bộ máy quy trình giữ bản ghi chính thức của trạng thái.

Nếu bước lỗi, bộ máy có thể thử lại, tạm dừng, chuyển cấp, quay lui theo quy tắc. Nếu mô hình phân loại thiếu chắc chắn, quy trình chuyển hồ sơ cho người duyệt. Quá trình vẫn quan sát được trong khi tác nhân tăng năng lực xử lý từng bước.

## Kiến trúc lập kế hoạch và thực thi

Mẫu này tách phân rã mục tiêu khỏi thực hiện hành động. Bộ lập kế hoạch phân tích mục tiêu, tạo chuỗi tác vụ. Bộ thực thi làm các tác vụ được duyệt qua công cụ hoặc quy trình. Bộ nhớ giữ ngữ cảnh, bộ phản biện hoặc đánh giá kiểm tra kế hoạch và kết quả. Mẫu hữu ích khi công việc đủ phức tạp để hệ thống phải quyết định bước kế tiếp.

![Hình 4.2 — Lập kế hoạch và thực thi](assets/hinh-4.2.jpg)

*Hình 4.2 — Kiến trúc lập kế hoạch và thực thi với bộ nhớ, cổng công cụ và bộ đánh giá. [Bản dịch nhãn hình](CHU-TRONG-HINH.md#hình-42).*

Hai trách nhiệm có mức rủi ro khác nhau. Sửa kế hoạch ít tốn kém. Hành động đã thực thi có thể đổi hồ sơ khách, kích hoạt thanh toán, sửa hạ tầng hoặc thông báo. Tách chúng cho phép lập kế hoạch linh hoạt hơn và thực thi dưới kiểm soát chặt hơn.

Tạo đối tượng kế hoạch rõ ràng với ID tác vụ, mô tả, phụ thuộc, hệ thống đích, cấp rủi ro, công cụ cần, yêu cầu phê duyệt, đầu ra mong đợi, điều kiện dừng. Bộ thực thi đọc đối tượng và chỉ thực hiện tác vụ được duyệt. Nhờ vậy có thể kiểm thử và người vận hành có thông tin tiến độ lưu bền.

Ví dụ phù hợp gồm phân tích di chuyển đám mây, điều tra sự cố nhiều bước, xem xét hợp đồng, nghiên cứu doanh nghiệp. Tác nhân phải quyết định cần thông tin gì, lấy ở đâu, gọi công cụ nào, lúc nào đủ kết quả. Bộ phản biện hoặc đánh giá nên rà kế hoạch trước khi thực hiện việc có tác động lớn.

## Kiến trúc tự rà soát và có bộ phản biện

Thêm lớp rà soát riêng để kiểm tra câu trả lời đầy đủ, hành động đúng chính sách, nguồn có hỗ trợ kết luận và quy trình có nên tiếp tục. Lớp này đặc biệt hữu ích khi đầu ra ảnh hưởng quyết định hoặc kích hoạt hành động.

Bộ phản biện có thể là dịch vụ kiểm tra xác định, bộ máy luật, mô hình nhỏ hơn hoặc nhiều kiểm tra kết hợp. Ví dụ, tác nhân hỗ trợ phê duyệt trước dịch vụ y tế có thể dùng mô hình đọc ghi chú lâm sàng, còn dịch vụ chính sách xác định kiểm tra quy tắc chi trả. Cách kết hợp tăng độ tin cậy, khả năng kiểm toán.

Có thể rà ở nhiều điểm. Trước thực thi, kiểm tra hành động được phép. Sau thực thi, kiểm tra kết quả đúng mục tiêu. Kiểm tra chất lượng rà trả lời có căn cứ, đầy đủ, rõ ràng. Kiểm tra an toàn tìm vi phạm chính sách hoặc lộ dữ liệu. Kiến trúc có thể dùng bộ phản biện khác nhau cho từng rủi ro.

Câu văn trôi chảy có thể che lấp suy luận yếu, thiếu bằng chứng, bỏ kiểm tra chính sách. Bộ phản biện buộc hệ thống rà có cấu trúc. Kế hoạch có đủ không? Nguồn có hợp lệ không? Hành động có được phép không? Kết quả có đáp ứng mục tiêu gốc không?

## Kiến trúc nhiều tác nhân

Các tác nhân chuyên biệt phối hợp. Một tác nhân tra cứu ngữ cảnh, một tác nhân đánh giá rủi ro, một tác nhân hành động và một tác nhân kiểm tra tuân thủ. Cách này hữu ích khi miền nghiệp vụ có vai trò chuyên biệt tự nhiên, hoặc một tác nhân lớn sẽ có phạm vi quá rộng, khó quản trị.

Phối hợp là thách thức chính. Cần định nghĩa vai trò, hợp đồng giao tiếp, trạng thái chung, cách giải quyết xung đột và đường chuyển cấp. Thiếu kiểm soát, các tác nhân dễ lặp việc, bất đồng mà hệ thống không ghi nhận, cho kết quả thiếu nhất quán. Đa số doanh nghiệp phù hợp mẫu giám sát hoặc điều phối lai hơn cộng tác phi tập trung hoàn toàn.

![Hình 4.3 — Điều phối nhiều tác nhân](assets/hinh-4.3.jpg)

*Hình 4.3 — Các mẫu điều phối nhiều tác nhân. [Bản dịch nhãn hình](CHU-TRONG-HINH.md#hình-43).*

Với giám sát tập trung, một tác nhân giám sát phân công, điều khiển luồng quyết định, rà kết quả, giúp quản trị và kiểm toán thuận lợi. Với nhóm phân cấp, tác nhân trưởng giao việc cho đầu mối chuyên môn và tác nhân thực thi. Cách này hữu ích khi có tầng trách nhiệm rõ như nghiệp vụ, vận hành, kỹ thuật. Với cộng tác ngang hàng, các tác nhân tương tác linh hoạt hơn qua trạng thái chung và kiểm tra chính sách. Cách này đòi hỏi giải quyết xung đột, bộ nhớ chung, giám sát chặt hơn để tránh kết quả mâu thuẫn.

Thiết kế theo năng lực nghiệp vụ. Trong ngân hàng, tác nhân có thể phụ trách nhận tài liệu, phân tích gian lận, rủi ro tín dụng, kiểm chứng tuân thủ, giao tiếp khách, chuyển người duyệt. Trong vận hành CNTT, vai trò có thể là theo dõi, phân tích log, lập bản đồ phụ thuộc, khắc phục, kiểm chứng, truyền thông.

Bộ điều phối hoặc kho tác vụ chung giữ mục tiêu, kế hoạch, quyết định, bằng chứng, câu hỏi còn mở, trạng thái hiện tại. Các tác nhân cùng dùng dữ liệu này. Xác định ai được cập nhật trường nào, xử lý xung đột ra sao.

## Kiến trúc vận hành tự chủ theo sự kiện

Hệ thống phản ứng với tín hiệu từ giám sát, hàng đợi, luồng sự kiện hoặc quy trình. Tác nhân ứng phó sự cố có thể nhận cảnh báo, lấy telemetry, so sánh sự cố tương tự, đề xuất khắc phục và thực hiện phục hồi rủi ro thấp. Tác nhân chuỗi cung ứng có thể phản ứng khi hàng giao trễ, tồn kho đổi, nhu cầu tăng đột biến.

Vì tác nhân có thể hoạt động khi không có prompt trực tiếp, cần hàng rào chặt. Lọc, ưu tiên sự kiện. Hành động nên idempotent nếu có thể. Xác định cách thử lại, khoảng thời gian chặn thông báo lặp, ngưỡng chuyển cấp, quy trình quay lui. Nhóm vận hành cần quan sát được căn cứ hệ thống hành động.

Trong SaaS, sự kiện suy giảm dịch vụ có thể kích hoạt thu log, tra sơ đồ hệ thống, phân tích lần triển khai gần nhất, tìm runbook và đề xuất khắc phục trước khi kỹ sư tham gia cầu sự cố. Hệ thống giảm thời gian trung bình để hiểu sự cố, dù hành động cuối vẫn có thể cần người duyệt.

Tác nhân phản ứng mọi tín hiệu có thể gây nhiễu. Hãy liên kết sự kiện, loại trùng, tính mức nghiêm trọng, áp dụng quy tắc chặn lặp. Ghi lý do bỏ qua, chuyển cấp hoặc hành động trên từng sự kiện.

## Kiến trúc có người duyệt cho quy trình chịu quản lý

Đây là lựa chọn thiết kế có chủ đích cho quy trình chịu quản lý, rủi ro cao hoặc cần nhiều phán đoán. Hệ thống chuẩn bị bằng chứng, soạn đề xuất, kiểm tra chính sách, chuyển hồ sơ cho người rà. Người này có thể duyệt, từ chối, sửa hoặc đòi thêm thông tin.

Mẫu thường gặp trong tài chính, y tế, pháp lý, khu vực công và bảo mật doanh nghiệp. Giao diện duyệt nên hiển thị mục tiêu, lịch sử tác vụ, bằng chứng truy xuất, hành động đề xuất, cấp rủi ro, kiểm tra chính sách, lần gọi công cụ và đầu ra mô hình. Quyết định con người cần quay lại quy trình đánh giá, quản trị.

Giao diện cần thuận tiện cho người duyệt. Một đề xuất cuối đơn lẻ thiếu dữ kiện để quyết định. Hiển thị bản giải thích ngắn theo nghiệp vụ dựa trên bằng chứng và chính sách, làm nổi điểm bất định, thông tin thiếu, tín hiệu mâu thuẫn và việc đã thực hiện. Phần giải thích này phục vụ rà soát nghiệp vụ. Chuỗi suy luận nội bộ của mô hình thuộc lớp riêng.

Thiết kế hỗ trợ lộ trình tăng tự chủ. Ban đầu mọi đề xuất có thể cần duyệt. Về sau, xử lý tự động trường hợp ít rủi ro, độ tin cậy cao và giữ người phụ trách các hồ sơ phức tạp. Thiết kế lộ trình ngay từ đầu.

[Tiếp theo — Chọn kiến trúc và ghi quyết định](03-chon-kien-truc-va-adr.md)
