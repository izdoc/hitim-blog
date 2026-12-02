# Xử lý cơ sở dữ liệu trong kiến trúc ứng dụng

[Chương 6](README.md) · Trang PDF 313–316

Thu thập, lưu trữ, xử lý và trình bày dữ liệu là công việc trung tâm của nhiều ứng dụng. Khi dữ liệu tăng, cách tổ chức truy cập ảnh hưởng trực tiếp đến độ trễ và hiệu năng. Ở phần trước, ta đã đặt memcached hoặc Redis trước cơ sở dữ liệu để giảm số lần truy vấn lặp lại.

Khi số người dùng tăng, cơ sở dữ liệu quan hệ có thể cần thêm dung lượng lưu trữ, RAM hoặc CPU. Tăng tài nguyên trên một máy là mở rộng theo chiều dọc. Việc mở rộng theo chiều ngang thường phức tạp hơn. Với ứng dụng đọc nhiều, có thể tạo **bản sao phục vụ đọc** (*read replica*). Các truy vấn đọc phù hợp được chuyển sang bản sao. Nút chính tiếp tục nhận lệnh ghi và cập nhật. Dữ liệu thường được sao chép bất đồng bộ, vì vậy bản sao có thể chậm hơn nút chính. Sách lấy ví dụ ứng dụng có thể chấp nhận dữ liệu trên bản sao chậm hơn vài mili giây. Con số này minh họa mức trễ ứng dụng chịu được. Truy vấn báo cáo là ví dụ có thể tách ra để giảm tải cho nút chính.

Để tăng năng lực ghi theo chiều ngang, có thể chia dữ liệu thành nhiều **phân mảnh** (*shard*). Các máy chủ lưu những phần dữ liệu khác nhau với cấu trúc tương ứng. Một hoặc nhiều cột làm khóa để xác định yêu cầu ghi phải đi đến mảnh nào. Như vậy, nhiều nút có thể cùng nhận ghi, mỗi nút cho phần dữ liệu mình phụ trách.

![Hình 6.16 – Phân mảnh cơ sở dữ liệu quan hệ](hinh/6-16.jpg)

**Đọc hình.** Phần mềm phân mảnh trên EC2 phân phối dữ liệu theo chữ cái đầu của tên riêng (first name). Ba nhóm A–I, J–R và S–Z tương ứng với ba phân mảnh RDS chạy MySQL.

Ban đầu, tên của tất cả người dùng nằm trong một phân vùng. Trong hình, khách hàng có tên bắt đầu từ A đến I nằm ở cơ sở dữ liệu thứ nhất, J đến R ở cơ sở thứ hai, S đến Z ở cơ sở thứ ba. Phân mảnh phù hợp có thể cải thiện hiệu năng và hiệu quả vận hành. Trong ví dụ Amazon RDS, một máy EC2 chạy phần mềm MySQL cùng storage engine Spider để phân phối yêu cầu đến nhiều cơ sở dữ liệu RDS phía sau.

## Mẫu cơ sở dữ liệu có độ sẵn sàng cao

Cơ sở dữ liệu phải tiếp tục phục vụ khi nút chính hỏng. Vì việc mở rộng ngang hệ quản trị quan hệ có những khó khăn riêng, một phương án là duy trì **nút dự phòng** (*standby*) của nút chính.

![Hình 6.17 – Nút chính, nút dự phòng khác vùng sẵn sàng và bản sao đọc](hinh/6-17.jpg)

**Đọc hình.** M là nút chính ở vùng sẵn sàng 1. Đường liền nối M với S, nút dự phòng ở vùng 2. Hai đường nét đứt nối M với hai nút R phục vụ đọc, mỗi vùng có một nút.

Khi nút chính gặp sự cố, ứng dụng chuyển sang nút dự phòng. Nút dự phòng và nút chính nằm ở hai vùng sẵn sàng khác nhau để hệ thống còn đường phục vụ nếu cả một vùng ngừng hoạt động. Bản sao đọc đảm nhận một vai trò khác là chia tải truy vấn. Cấu hình dự phòng cũng hỗ trợ mục tiêu duy trì dịch vụ liên tục, kể cả trong cửa sổ bảo trì. Khi nút chính phải dừng, hệ thống có thể chuyển sang nút phụ để tiếp tục nhận yêu cầu.

Kế hoạch sao lưu và lưu trữ dài hạn phải dựa trên hai mục tiêu khôi phục, được trình bày kỹ hơn ở Chương 11.

- **RPO (recovery point objective)** cho biết có thể chấp nhận mất bao nhiêu dữ liệu tính theo thời gian. Ví dụ, RPO 30 phút nghĩa là chỉ chấp nhận mất tối đa 30 phút dữ liệu. Sách minh họa bằng việc sao lưu mỗi nửa giờ. Hãy xác định cả thời hạn cần giữ bản sao để trả lời yêu cầu của khách hàng, chẳng hạn giữ sáu tháng ở kho có thể truy cập ngay rồi chuyển sang kho lưu trữ theo yêu cầu tuân thủ.
- **RTO (recovery time objective)** cho biết phải khôi phục dịch vụ trong bao lâu. Nếu RTO là 60 phút, đường truyền phải đủ băng thông để lấy bản sao và hoàn tất khôi phục trong thời gian đó. Cần chọn kiểu kết nối phù hợp và xác định phạm vi snapshot là toàn bộ hệ thống hay các ổ lưu trữ gắn với hệ thống.

Hãy phân loại dữ liệu. Email, địa chỉ và thông tin định danh cá nhân của khách hàng cần chiến lược mã hóa phù hợp. Chương 10 trình bày sâu hơn về bảo mật dữ liệu.

Tùy tốc độ tăng trưởng và độ phức tạp, có thể cân nhắc chuyển từ hệ quản trị quan hệ sang NoSQL. Với nhu cầu phù hợp, NoSQL có thể mang lại lợi ích về khả năng mở rộng, quản lý, hiệu năng và độ tin cậy. Quá trình chuyển đổi có thể tốn nhiều thời gian và công sức. Ngoài dữ liệu giao dịch còn có lượt nhấp, nhật ký ứng dụng, điểm đánh giá, bài nhận xét và dữ liệu mạng xã hội. Phân tích chúng có thể giúp doanh nghiệp hiểu và phát triển hoạt động kinh doanh. Chương 15 sẽ đi sâu vào các tình huống và mẫu kỹ thuật dữ liệu này.

[Đọc tiếp: Kiến trúc sạch, các lỗi thiết kế thường gặp và AI](09-kien-truc-sach-va-ai.md)
