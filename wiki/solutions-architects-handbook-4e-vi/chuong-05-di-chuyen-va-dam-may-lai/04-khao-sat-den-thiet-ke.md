# Khảo sát, phân tích, lập kế hoạch và thiết kế

[Mục lục chương](README.md) · Trang PDF 239–252

## Các bước di chuyển lên đám mây

Sách nhóm chiến lược thành 7R, gồm retain, retire, relocate, rehost, repurchase, replatform và refactor/reimagine. Khi có nhiều ứng dụng, lập **Cloud Center of Excellence (CoE)** với thành viên kỹ thuật và nghiệp vụ có kinh nghiệm. CoE xây năng lực nội bộ. **Cloud migration factory** chuẩn hóa quy trình, công cụ và các bước để nhiều nhóm có thể lặp lại cách làm.

![Hình 5.4 — Các bước di chuyển](assets/hinh-5.4.jpg)

*Hình 5.4 — Quy trình từ trung tâm dữ liệu tại chỗ đến đám mây công cộng. [Bản dịch nhãn](CHU-TRONG-HINH.md#hình-54).*

Quy trình gồm khảo sát, phân tích, lập kế hoạch, thiết kế, di chuyển, tích hợp, xác minh, vận hành và tối ưu. Đầu tiên cần kiểm kê để biết ứng dụng, máy chủ và đơn vị nào phù hợp, nên ưu tiên gì và dùng chiến lược nào.

### Khảo sát danh mục và workload

Xác định phạm vi, ứng dụng, máy chủ, phụ thuộc và đường cơ sở hiệu năng. Thu thập các nhóm dữ liệu sau.

| Nhóm | Ví dụ cần ghi |
|---|---|
| Lưu trữ | Dung lượng và loại tệp, cơ sở dữ liệu, ví dụ 1 TB block storage. |
| Mạng | Subnet, tường lửa, cân bằng tải và luồng giữa các subnet. |
| Bảo mật, tuân thủ | Chính sách, bảo vệ dữ liệu, nghĩa vụ như GDPR và mã hóa khi lưu. |
| Phát hành, DevOps | Hai tuần một lần, pipeline CI/CD Jenkins và mức tự động hóa. |
| Chuyển cấp | Đầu mối và quy trình khi có sự cố hoặc gián đoạn. |
| Hệ điều hành | Phiên bản, lịch bảo trì và vá. |
| Tài sản liên quan | Dịch vụ bên ngoài, tích hợp công cụ, ví dụ cổng thanh toán. |

Thu tình trạng hiện tại, chu kỳ làm mới, roadmap và mức quan trọng của từng tài nguyên với kinh doanh. Làm việc với nghiệp vụ, phát triển, trung tâm dữ liệu, mạng và tài chính. Xác minh phần đã chuyển, động lực, thời lượng chương trình và số đợt. Sau tăng trưởng hoặc sáp nhập, danh sách máy, CPU, RAM, đĩa, OS, số liệu sử dụng, phụ thuộc và cấu hình mạng có thể thiếu. Phân tích cả I/O và giao tiếp để nhận ra các ứng dụng phải đi cùng nhau.

Đầu ra giúp trả lời hệ thống nào đủ điều kiện, có rủi ro gì, ai phụ thuộc, thứ tự, chiến lược nào phù hợp và nên chấp nhận dừng hay di chuyển trực tiếp. Khảo sát cũng phục vụ kiến trúc đích, dự toán chi phí và xác định việc cần khắc phục trước khi chuyển.

- **Có agent trên máy.** Thu metric, phần mềm cài đặt, tiến trình, log và phụ thuộc chi tiết. Cần cài đặt, cấp quyền, kế hoạch triển khai và bảo trì agent.
- **Không cài agent trên từng máy.** Dựa vào công cụ đánh giá, giao diện quản trị, giao thức được phép, API, log và dữ liệu mạng. Khởi đầu nhanh, độ sâu tùy nguồn. Đối chiếu dữ liệu cổng và lưu lượng đã thu để hiểu dịch vụ, phụ thuộc và rủi ro. Công cụ khác nhau về độ chi tiết, nền tảng lưu trữ và báo cáo.
- **Có AI hỗ trợ.** Dùng CMDB, danh mục, bản đồ phụ thuộc, lịch sử sự cố, chỉ số hiệu năng và tài liệu để gợi ý gom đợt, tìm thông tin thiếu, soạn runbook và đề xuất ca xác minh. Kiến trúc sư, chủ ứng dụng, bảo mật và vận hành xác nhận trước khi chốt.

Thời gian đo phụ thuộc workload và chất lượng danh mục. Sách gợi ý thu ít nhất vài tuần để nhìn bao quát môi trường.

### Phân tích thông tin

Từ dữ liệu đã khảo sát, xác định khả năng tương thích, dịch vụ đích, phụ thuộc, rủi ro, năng lực cần cấp và chi phí. Dựa vào kết nối mạng, cổng, tiến trình và máy giao tiếp để phát hiện quan hệ. Dùng quy tắc tên máy, tag và metadata để xác định ứng dụng, tổ chức và workload liên quan.

Dùng số liệu thực tế để định cỡ đích. Máy cấp dư có thể thu nhỏ theo mức sử dụng. Máy thiếu tài nguyên có thể cần ưu tiên hơn. Kết hợp số liệu, nguồn lực nhóm và yêu cầu kinh doanh để xác định quy mô sprint. Chẳng hạn tải đơn giản chạy OS còn hỗ trợ có thể rehost. OS hết hỗ trợ cần phân tích thêm trước khi chọn.

### Lập kế hoạch di chuyển

Với mỗi ứng dụng hoặc máy chủ, chọn chiến lược, ghi động lực kinh doanh và gán mức ưu tiên. Gom các tài nguyên liên quan thành **migration wave**, triển khai theo thứ tự cho dev/test và production. Tạo backlog ứng dụng có thứ tự, tiêu chí thành công, định cỡ đích, mẫu áp dụng, checklist, lịch, đội thực hiện và công cụ. Sprint và backlog là khái niệm Agile/Scrum.

Xác định cấu trúc tài khoản đám mây, mạng đích và kết nối lai cho phần còn phụ thuộc tại chỗ. Chấm từng ứng dụng theo tiêu chí kinh doanh và kỹ thuật. Xác định phụ thuộc bắt buộc, liên kết chặt và liên kết lỏng. Gán trọng số theo mục tiêu của tổ chức. Nếu ưu tiên giảm rủi ro, tăng trọng số mức thiết yếu. Nếu ưu tiên dễ chuyển, ứng dụng có thể rehost thường lên sớm. Đầu ra là danh sách có thứ tự đủ để lập lịch.

### Thiết kế ứng dụng

Thiết kế đích phải đáp ứng tiêu chí thành công. Xác định chênh lệch giữa kiến trúc nguồn và đích. Ví dụ giữ yêu cầu mở rộng ngang bằng kho trạng thái phù hợp, hoặc kiểm thử session affinity theo tính sẵn sàng, cân bằng tải và failover. Có thể dùng tài khoản bảo mật chung để giám sát tài nguyên theo chính sách tổ chức.

Thiết kế lưu lượng vào, định tuyến trong và ngoài, firewall, cách ly Internet và ứng dụng nội bộ, tuân thủ và kiểm toán luồng mạng. Tách mạng production và non-production, giới hạn rủi ro theo dữ liệu và mức lộ ra người dùng, xét bảo vệ DDoS, truy cập SaaS đa khách thuê, ranh giới đơn vị, chi phí dịch vụ dùng chung và kết nối lai. Rà kiến trúc nền tảng về bảo mật, tin cậy, hiệu năng và chi phí trước khi chuyển.

Dùng vùng đám mây để đặt ứng dụng gần người dùng, tăng phục hồi và đáp ứng nơi lưu dữ liệu. Thiết kế để chịu tăng người dùng, lưu lượng và dữ liệu. Ưu tiên thành phần phi trạng thái khi phù hợp. Xử lý dữ liệu lớn có thể cần tính toán phân tán, đi cùng chi phí điều phối. Serverless có thể giảm công quản lý máy chủ và phí tài nguyên nhàn rỗi.

![Hình 5.5 — Kiến trúc tại chỗ](assets/hinh-5.5.jpg)

*Hình 5.5 — Cấu hình nhiều tầng tại chỗ. [Bản dịch nhãn](CHU-TRONG-HINH.md#hình-55).*

Lưu lượng Internet đi qua cân bằng tải đến cụm web phục vụ giao diện, rồi qua cân bằng tải đến cụm ứng dụng chạy nghiệp vụ và đọc ghi cơ sở dữ liệu. Cơ sở dữ liệu dự phòng hỗ trợ chuyển khi máy chính lỗi.

![Hình 5.6 — Ánh xạ sang AWS](assets/hinh-5.6.jpg)

*Hình 5.6 — Ánh xạ kiến trúc trên AWS. [Bản dịch nhãn](CHU-TRONG-HINH.md#hình-56).*

Ví dụ rehost tầng web, thêm tự co giãn và cân bằng tải, refactor tầng ứng dụng và chuyển dữ liệu sang Amazon RDS. Triển khai trên nhiều Availability Zone, có bản sao đọc và cơ sở dữ liệu standby ở vùng sẵn sàng khác. Sơ đồ cũng có Route 53, S3 và CloudFront.

Mỗi ứng dụng cần tài liệu thiết kế đích, gồm tài khoản người dùng chuyển, mạng, danh sách quyền người dùng/nhóm/ứng dụng, môi trường hosting, sao lưu, giấy phép, giám sát, bảo mật, tuân thủ, lịch bảo trì và vá. Kiểm chứng hạ tầng và chức năng ở giai đoạn xác minh.

[Tiếp theo — Thực thi, xác minh và cutover](05-thuc-thi-va-cutover.md)
