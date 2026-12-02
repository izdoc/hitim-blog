# MVC và thiết kế hướng miền nghiệp vụ

[Chương 6](README.md) · Trang PDF 296–302

## Kiến trúc Model–View–Controller

MVC chia ứng dụng thành ba thành phần có liên hệ với nhau. Việc phân chia này giúp các nhóm phát triển, kiểm thử và bảo trì từng phần.

**Model (mô hình)** biểu diễn trạng thái bên trong ứng dụng, dữ liệu và các quy tắc xử lý dữ liệu đó. Model độc lập với View và Controller nên cách xử lý dữ liệu không bị ràng buộc vào một màn hình cụ thể. Nó giữ dữ liệu nhất quán giữa các phần của ứng dụng. Model phụ trách truy xuất dữ liệu từ cơ sở dữ liệu hay API, áp dụng quy tắc nghiệp vụ như tính toán hoặc chuyển đổi dữ liệu, và thông báo thay đổi cho các View hoặc Controller liên quan để chúng cập nhật.

**View (giao diện hiển thị)** quyết định người dùng nhìn thấy dữ liệu của Model như thế nào. Khi dữ liệu thay đổi, View cập nhật để hiển thị trạng thái mới. Một Model có thể phục vụ nhiều View, chẳng hạn bảng, biểu đồ và màn hình chi tiết. View trình bày dữ liệu sao cho dễ hiểu và phụ trách các thành phần giao diện như ô nhập liệu, nút bấm và màn hình.

**Controller (bộ điều khiển)** nối thao tác trên View với hành động của Model. Nó tiếp nhận và diễn giải lệnh của người dùng, gửi lệnh đến Model khi cần đổi dữ liệu, rồi điều khiển nội dung xuất hiện trên View theo kết quả. Tập trung xử lý tương tác ở đây giúp Model và View thể hiện cùng một trạng thái.

MVC mang lại bốn lợi ích. Việc tách dữ liệu, giao diện và xử lý yêu cầu giúp phát triển theo mô-đun. Các thành phần có thể được dùng lại trong ứng dụng hoặc giữa nhiều ứng dụng. Nhóm dễ sửa đổi, kiểm thử và tìm lỗi ở từng phần. Thiết kế cũng linh hoạt hơn, chẳng hạn có thể đổi giao diện mà giữ nguyên cách xử lý dữ liệu.

### Áp dụng MVC cho nhà sách trực tuyến

Model quản lý sách, tác giả, thể loại và nhận xét của khách hàng. Nó có thể lấy thông tin một cuốn sách, cập nhật tồn kho sau khi mua hoặc thêm đầu sách mới vào danh mục.

View có thể là trang danh sách hiển thị tên, bìa và giá sách. Trang chi tiết trình bày tác giả, mô tả và đánh giá. Trang giỏ hàng cho phép khách xem, thêm hoặc bỏ sách. Controller phối hợp ba luồng tiêu biểu sau.

1. **Tìm sách.** Khách nhập từ khóa. Controller yêu cầu Model tìm sách phù hợp rồi cập nhật View để hiển thị kết quả.
2. **Thêm vào giỏ.** Khách bấm nút thêm sách. Controller yêu cầu Model cập nhật giỏ, sau đó View hiển thị giỏ hàng mới.
3. **Thanh toán.** Khi khách xác nhận mua, Controller xử lý giao dịch, cập nhật Model, kể cả số lượng tồn kho, rồi chuyển đến màn hình xác nhận.

Nhờ trách nhiệm rõ ràng, nhà sách có thể mở rộng tính năng, bảo trì và kiểm thử từng phần dễ hơn.

## Áp dụng thiết kế hướng miền nghiệp vụ

Thiết kế hướng miền (*Domain-Driven Design*, DDD) là phương pháp cùng các thực hành giúp hiểu và giải quyết độ phức tạp nằm ở chính nghiệp vụ. Mô hình phần mềm dựa trên khái niệm và quy tắc cốt lõi của lĩnh vực đó. Khi cùng dùng một ngôn ngữ và thống nhất ranh giới từng ngữ cảnh, nhóm có thể hiểu vấn đề sâu hơn và thiết kế sát với hoạt động thực tế. Cách làm này đặc biệt có giá trị trong các lĩnh vực phức tạp.

Hãy xét hệ thống quản lý y tế (HMS) xử lý hồ sơ bệnh nhân, lịch hẹn, điều trị, viện phí, kiểm tra bảo hiểm và trao đổi thông tin lâm sàng. DDD giúp nhóm tránh dồn những trách nhiệm khác nhau vào một dịch vụ hay mô hình dữ liệu khổng lồ.

- **Miền nghiệp vụ (domain).** Đây là phạm vi vấn đề mà phần mềm cần giải quyết. Ví dụ, quản lý bệnh nhân gồm cả ngoại trú và nội trú. Một lượt khám ngoại trú có thể có lịch hẹn, chỉ số sinh tồn, xét nghiệm và kết quả, ghi chú của bác sĩ, thuốc, hồ sơ yêu cầu bảo hiểm, bản giải thích quyền lợi bảo hiểm (EOB) và thanh toán. Điều trị nội trú còn liên quan đến nhập viện, phân phòng, bác sĩ và nhân viên hỗ trợ, vật tư y tế và vật tư khác, điều trị, xuất viện và bảo hiểm. Hiểu luồng công việc giúp kiến trúc sư thiết kế theo cách bệnh viện thực sự vận hành.
- **Ngôn ngữ chung (ubiquitous language).** Nhân viên y tế và nhóm phát triển thống nhất cách dùng những từ như *bệnh nhân*, *lịch hẹn*, *điều trị* và *nhân viên y tế*. Nhờ vậy một thuật ngữ có cùng ý nghĩa với cả chuyên gia nghiệp vụ lẫn người viết phần mềm.
- **Ngữ cảnh có ranh giới (bounded context).** Mỗi ngữ cảnh bao trọn thuật ngữ, định nghĩa và logic cho một trách nhiệm cụ thể. Quản lý bệnh nhân phụ trách hồ sơ, thông tin cá nhân và tiền sử. Xếp lịch phụ trách đặt, hủy và đổi lịch. Thanh toán phụ trách tiền phải thu, bảo hiểm và hóa đơn. Cần nói rõ việc nào nằm trong và ngoài mỗi ranh giới.
- **Thực thể (entity).** Đối tượng có danh tính riêng qua thời gian dù trạng thái thay đổi. Bệnh nhân có mã định danh. Nhân viên y tế có thông tin định danh nghề nghiệp riêng.
- **Đối tượng giá trị (value object).** Đối tượng mô tả một đặc điểm, không có danh tính riêng. Nó bất biến và có thể được thay bằng giá trị mới. Ví dụ của sách gồm địa chỉ, ngày sinh và thông tin tiền sử khi được mô hình hóa theo giá trị.
- **Cụm đối tượng (aggregate).** Các đối tượng liên quan tạo thành một đơn vị khi thay đổi dữ liệu. Bên ngoài chỉ tham chiếu qua thực thể gốc để bảo toàn quy tắc. Ví dụ, một lịch hẹn xác định bệnh nhân nào, nhân viên y tế nào phụ trách, phòng nào và khung giờ nào. Muốn đổi phòng, đổi giờ hay đổi người phụ trách cho lần hẹn, ta thao tác qua gốc *Lịch hẹn*. Nhờ vậy hệ thống kiểm tra được các quy tắc cho toàn bộ lịch hẹn.
- **Kho truy xuất (repository).** Repository che giấu cách lưu trữ bên dưới và cung cấp cách truy xuất phù hợp với mô hình nghiệp vụ. Kho bệnh nhân tìm và quản lý các thực thể bệnh nhân. Kho lịch hẹn lấy và lưu cả cụm lịch hẹn.
- **Bộ tạo đối tượng (factory).** Factory tập trung logic dựng đối tượng hoặc cụm phức tạp để chúng hợp lệ ngay khi được tạo. Factory bệnh nhân thiết lập trạng thái ban đầu. Factory lịch hẹn yêu cầu đủ chi tiết cần thiết để lập lịch.
- **Dịch vụ miền (domain service).** Nếu một thao tác nghiệp vụ không thuộc tự nhiên về một thực thể hay đối tượng giá trị, có thể đặt nó trong dịch vụ miền. Ví dụ, dịch vụ tính viện phí cộng các khoản thu, áp dụng mức giảm theo bảo hiểm và lập hóa đơn.
- **Sự kiện miền (domain event).** Sự kiện ghi nhận một việc có ý nghĩa đã xảy ra và có thể kích hoạt xử lý trong hoặc ngoài hệ thống. *Đã đặt lịch hẹn* có thể kích hoạt việc thông báo cho nhân viên phụ trách. *Đã xử lý thanh toán* có thể khởi động quy trình lập biên nhận.
- **Lớp chuyển đổi bảo vệ mô hình (anti-corruption layer).** Khi hai hệ thống dùng ngôn ngữ hoặc mô hình khác nhau, lớp này dịch giữa hai bên và xử lý khác biệt để mỗi bên giữ được mô hình riêng. Chẳng hạn hệ thống viện phí dùng lớp chuyển đổi khi làm việc với cổng thanh toán của bên thứ ba.

Trong HMS, chuyên gia y tế và lập trình viên cùng xây dựng ngôn ngữ và mô hình. Các ngữ cảnh, thực thể và cụm đối tượng vì thế phản ánh hoạt động của bệnh viện. Khi nhiều dịch vụ phối hợp, kiến trúc sư còn phải xử lý tình huống một dịch vụ phụ thuộc bị lỗi để tránh ảnh hưởng cả hệ thống.

[Đọc tiếp: Ngắt mạch, phân khoang và IP di động](06-kha-nang-chiu-loi.md)
