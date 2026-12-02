# Chọn kiến trúc, xác định thành phần và ghi quyết định

[Nội dung chương](README.md) · Trang PDF gốc 177–181

## Cách chọn loại kiến trúc phù hợp

Đánh giá rủi ro kinh doanh, mức biến động của quy trình, độ nhạy dữ liệu, tác động của công cụ và yêu cầu kiểm toán. Tình huống ít rủi ro, cần tăng năng suất có thể khởi đầu bằng copilot hỗ trợ. Quy trình có bước chuyển trạng thái lặp lại thường phù hợp với bộ điều phối quy trình. Công việc cần lập kế hoạch mở có thể cần kiến trúc lập kế hoạch và thực thi, sau khi xác định rõ ranh giới kiểm soát.

Kiến trúc nhiều tác nhân tăng năng lực nhưng cũng đặt thêm bài toán điều phối, xử lý bất đồng và quan sát. Nếu một tác nhân chuyên biệt giải quyết an toàn, dùng thiết kế đơn giản đó. Khi quy trình thực sự cần nhiều miền như mua sắm, tài chính, rủi ro và logistics, điều phối nhiều tác nhân phù hợp hơn.

| Yếu tố | Lựa chọn ít phức tạp | Lựa chọn phức tạp hơn |
|---|---|---|
| Rủi ro kinh doanh | Copilot hỗ trợ hoặc có phê duyệt | Kiến trúc có người duyệt cho quy trình chịu quản lý |
| Độ biến động của quy trình | Tác nhân theo quy trình điều phối | Lập kế hoạch và thực thi hoặc nhiều tác nhân |
| Nhu cầu tri thức doanh nghiệp | Tác nhân dựa trên RAG | RAG kết hợp bộ nhớ và dịch vụ đánh giá |
| Tác động của công cụ | Tác nhân dùng công cụ chỉ đọc | Cổng công cụ có phê duyệt và quay lui |
| Công việc qua nhiều miền | Một tác nhân chuyên biệt | Nhiều tác nhân dưới một bộ giám sát |
| Nhu cầu kiểm toán | Log cơ bản và hiển thị nguồn | Lớp điều khiển với lịch sử tác vụ có thể phát lại |

*Bảng 4.2 — Ma trận chọn kiến trúc AI tác nhân.*

Cân nhắc mức trưởng thành của tổ chức. Khi quản trị API, khả năng quan sát, định danh hoặc ứng phó sự cố còn yếu, khởi đầu bằng hệ thống hiển thị đề xuất và thu phản hồi. Khi đánh giá, ghi log và phê duyệt ổn định, thiết kế có thể tiến dần đến thực thi có kiểm soát.

### Áp dụng mẫu kiến trúc phù hợp

Dự án thực tế thường kết hợp nhiều mẫu. Hệ thống production có thể dùng giao diện copilot, RAG bám nguồn, điều phối quy trình để quản lý trạng thái, thành phần lập kế hoạch và thực thi cho nhiệm vụ phức tạp, bộ phản biện để đánh giá. Tên các mẫu giúp kiến trúc sư chủ động đặt từng trách nhiệm vào đúng thành phần.

Ví dụ, người dùng yêu cầu trợ lý mua sắm tiếp nhận nhà cung cấp mới. Copilot nhận yêu cầu, trình bày tiến độ. RAG lấy chính sách mua sắm, biểu mẫu thuế, yêu cầu bảo mật, mẫu hợp đồng. Tầng quy trình quản lý các giai đoạn. Bộ lập kế hoạch chia mục tiêu thành thu tài liệu, sàng lọc rủi ro, rà hợp đồng, thiết lập ERP, phê duyệt. Tác nhân chuyên biệt hỗ trợ tuân thủ, tài chính và bảo mật. Con người giữ quyền phê duyệt cuối.

Trong thiết kế kết hợp, đặt trạng thái vào bộ máy quy trình hoặc kho tác vụ, thiết kế pipeline tri thức cho truy xuất, cung cấp công cụ qua cổng, định nghĩa hợp đồng giao tiếp khi các tác nhân phối hợp và thiết kế giao diện rà soát khi con người phê duyệt. Hãy làm rõ từng trách nhiệm trong kiến trúc.

### Các khối thành phần của kiến trúc tác nhân

Phần lớn hệ thống dùng chung các thành phần sau. Mỗi thành phần có thể triển khai bằng sản phẩm, framework khác nhau, với trách nhiệm được xác định rõ.

![Hình 4.4 — Các khối thành phần](assets/hinh-4.4.jpg)

*Hình 4.4 — Các khối thành phần phổ biến trong kiến trúc AI tác nhân. [Bản dịch nhãn hình](CHU-TRONG-HINH.md#hình-44).*

- **Tầng trải nghiệm.** Người dùng gửi mục tiêu, xem kế hoạch, duyệt hành động và phản hồi qua giao diện chat, trợ lý nhúng, bảng điều khiển quy trình, hàng đợi rà soát hoặc thông báo.
- **Lớp điều khiển.** Quản lý chính sách, mục tiêu, trạng thái tác vụ, phê duyệt, kiểm toán. Xác định tác nhân được làm gì, lúc nào phải dừng, ghi quyết định ra sao.
- **Môi trường chạy tác nhân.** Gồm bộ lập kế hoạch, bộ thực thi, bộ phản biện, bộ định tuyến và cổng mô hình, giúp hệ thống lập kế hoạch, định tuyến, thực hiện và đánh giá.
- **Tri thức và bộ nhớ.** Cung cấp ngữ cảnh đáng tin qua kho vector, chỉ mục tài liệu, bộ nhớ theo sự kiện, tóm tắt và metadata.
- **Tầng công cụ và tích hợp.** Kết nối với API, bộ máy quy trình, sự kiện và hệ thống doanh nghiệp.
- **Tầng vận hành.** Theo dõi hành vi, đánh giá chất lượng, ứng phó sự cố, quản lý chi phí và cải tiến.

Duy trì khả năng kiểm soát, quan sát và trách nhiệm rõ ràng ở mọi tầng, từ trải nghiệm người dùng đến vận hành.

### Bản ghi quyết định kiến trúc cho AI tác nhân

Ghi lựa chọn quan trọng vào **ADR — Architecture Decision Record**. Tác nhân có thể lấy tri thức doanh nghiệp, gọi công cụ, thực hiện bước quy trình, cập nhật bộ nhớ, kích hoạt hành động kinh doanh và phối hợp với tác nhân khác. Các quyết định này ảnh hưởng bảo mật, độ tin cậy, chi phí, tuân thủ và niềm tin người dùng.

Bắt đầu ADR bằng mục tiêu kinh doanh, lý do cần tác nhân, kết quả cần hỗ trợ. Ghi loại kiến trúc, chẳng hạn copilot, tác nhân dựa trên RAG, tác nhân theo quy trình điều phối, lập kế hoạch và thực thi, hoặc hệ thống nhiều tác nhân. Ghi mức tự chủ vì thiết kế thay đổi đáng kể khi chuyển từ đề xuất sang thực thi.

Ghi các quyết định kiểm soát trong cùng bản ghi. Nêu quyền hành động, điều kiện dừng và xin duyệt, công cụ được gọi, dữ liệu được truy xuất, cách quản lý bộ nhớ, cách đánh giá trong production. Ví dụ, tác nhân ngân hàng có thể tóm tắt hồ sơ vay. Phê duyệt khoản vay cần con người rà soát và xác nhận theo chính sách.

Cập nhật ADR khi đổi mô hình, chính sách, thêm công cụ, cập nhật nguồn dữ liệu hoặc tăng tự chủ. Việc này giữ kiến trúc dễ giải thích, kiểm toán, quản trị khi chuyển từ thử nghiệm sang production.

[Tiếp theo — Nguyên tắc kiến trúc cốt lõi](04-nguyen-tac-cot-loi.md)
