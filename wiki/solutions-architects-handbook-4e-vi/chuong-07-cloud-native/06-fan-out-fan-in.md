# Fan-out/fan-in pattern

> Nguồn: Chương 7, trang PDF 343–345.

**Fan-out/fan-in** là design pattern thường dùng trong hệ thống phân tán để xử lý request hiệu quả và tổng hợp dữ liệu từ nhiều nguồn. Nó hữu ích khi cần thu thập, xử lý và hợp nhất dữ liệu từ nhiều input stream hoặc nguồn dữ liệu. Tên gọi mô tả việc dữ liệu được phân ra để xử lý rồi gom lại để tổng hợp.

## Ví dụ phân tích mạng xã hội theo thời gian thực

Một hệ thống analytics cho nền tảng mạng xã hội có thể dùng pattern này để thu thập và xử lý dữ liệu từ nhiều hoạt động của người dùng:

- **Giai đoạn fan-out:** thu thập dữ liệu từ nhiều nguồn, gồm microservices, API và data stream. Mỗi nguồn gửi dữ liệu tới thành phần xử lý riêng. Bài đăng, bình luận, lượt thích, chia sẻ và người theo dõi tạo ra các data stream theo thời gian thực. Thành phần xử lý của từng nguồn hoạt động độc lập và đồng thời, giúp xử lý song song hiệu quả và giảm thời gian thu thập. Mỗi loại hoạt động có thành phần riêng để tính các thống kê như tỷ lệ tương tác, nội dung phổ biến và chủ đề thịnh hành.
- **Giai đoạn fan-in:** khi từng phần đã xử lý xong, kết quả được gom hoặc kết hợp lại; trong ví dụ này là tính các chỉ số tương tác của toàn nền tảng. Bước tổng hợp có thể gồm tính toán, tóm lược hoặc thao tác khác để tạo kết quả cuối cùng. Kết quả có thể là báo cáo duy nhất, bản phân tích tổng hợp hoặc dạng dữ liệu hợp nhất khác. Ở đây, quản trị viên xem dashboard về mức độ tương tác theo thời gian thực.

Pattern này giúp hệ thống analytics xử lý và hợp nhất hiệu quả dữ liệu từ nhiều hoạt động của người dùng, cung cấp thông tin tương tác theo thời gian thực cho quản trị viên.

## Lợi ích

Fan-out/fan-in hỗ trợ xử lý song song trong hệ thống phân tán, với các lợi ích chính:

- **Parallelism:** thu thập và tổng hợp dữ liệu từ nhiều nguồn nhanh hơn nhờ xử lý song song.
- **Efficiency:** xử lý đồng thời nhiều nguồn thay vì lần lượt từng nguồn, tối ưu thời gian xử lý.
- **Scalability:** xử lý độc lập từng nguồn, giúp hệ thống mở rộng hiệu quả khi số nguồn tăng.
- **Modularity:** tách giai đoạn thu thập — fan-out — khỏi giai đoạn tổng hợp — fan-in — giúp bảo trì và mở rộng chức năng dễ hơn.

Tuy nhiên, pattern cũng tạo ra các thách thức cần xử lý cẩn thận. Việc phối hợp nhiều task song song và tổng hợp kết quả làm tăng độ phức tạp. Error handling khó hơn vì phải tính đến lỗi ở bất kỳ fan-out task nào và có cơ chế phục hồi vững chắc để duy trì tính nhất quán dữ liệu.

Ví dụ, website du lịch có thể đồng thời hỏi giá vé từ nhiều hãng hàng không. Nếu một hãng không trả lời kịp, những kết quả đã nhận vẫn hữu ích, miễn là trang nói rõ kết quả chưa đầy đủ. Tổng tiền thanh toán hay báo cáo gửi cơ quan quản lý lại khác: thiếu kết quả có thể làm câu trả lời sai. Khi đó workflow nên retry hoặc báo thất bại, thay vì trả về tổng tiền chưa đủ. Yêu cầu nghiệp vụ quyết định có chấp nhận **partial response** hay không.

Pattern này cũng có thể tiêu tốn nhiều tài nguyên tính toán để quản lý các tiến trình song song, làm tăng chi phí vận hành và đòi hỏi chiến lược mở rộng tinh vi hơn. Bước tổng hợp có thể trở thành bottleneck, nhất là với lượng dữ liệu lớn, khiến toàn bộ quá trình chậm lại. Hệ thống có thể chỉ đạt eventual consistency, gây khó khăn cho ứng dụng cần xử lý thời gian thực. Tính phân tán còn khiến debugging và monitoring phức tạp hơn, cần công cụ đủ toàn diện để quan sát mọi task.

Dù vậy, nếu thiết kế và quản lý cẩn thận, fan-out/fan-in vẫn là chiến lược hiệu quả để cải thiện xử lý dữ liệu trong kiến trúc phân tán. Hãy dùng khi công việc độc lập có thể chạy song song và việc tổng hợp không tạo ra bottleneck vượt mức chấp nhận được.

Khi số microservice tăng lên, việc điều phối cần được chú ý hơn. Đây là lúc service mesh trở nên hữu ích.

---
[Trước: Saga](05-saga.md) · [Mục lục](README.md) · [Tiếp: Service mesh](07-service-mesh.md)
