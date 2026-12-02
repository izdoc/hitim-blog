# Thực thi, xác minh và cutover

[Mục lục chương](README.md) · Trang PDF 252–261

### Thực thi di chuyển ứng dụng

Ghi cụ thể bước và cấu hình có thể lặp từ dev/test lên production. Trước khi chạy, xác nhận kế hoạch, đội, lịch từng đợt, backlog ưu tiên và thông báo vai trò cho các bên. Chuẩn bị landing zone, mạng, firewall, định danh, phân quyền và tài khoản. Tùy ứng dụng, có thể cần sao lưu, đồng bộ, tắt máy hoặc tháo ổ trước. Kiểm tra truy cập tới máy chủ, cân bằng tải, cơ sở dữ liệu, định danh. Bật log và giám sát để so hiệu năng với đường cơ sở.

Ước tính thời gian truyền dựa trên dung lượng, băng thông và độ ổn định kết nối. Chọn công cụ phù hợp workload, thời gian dừng, bảo mật và kỹ năng đội. Có thể chuyển cả máy, ứng dụng và dữ liệu, hoặc chỉ chuyển dữ liệu. Rehost thường rút ngắn thời gian chuyển, sau đó có thể tối ưu trên đám mây.

#### Di chuyển dữ liệu

Có thể chuyển một lần trước khi bật ứng dụng mới, hoặc duy trì môi trường lai rồi đưa dần kho dữ liệu cũ lên. Chọn theo dung lượng, băng thông, phân loại (sao lưu, trọng yếu, kho phân tích, lưu trữ lâu dài), bảo vệ và thời gian. Với kho lớn, cân nhắc kết nối riêng hoặc phương tiện vận chuyển dữ liệu vật lý. Với nhiều nguồn ngoài đám mây hay chuyển theo giai đoạn, có thể dùng dịch vụ tích hợp phần mềm sao lưu, phục hồi hoặc SAN.

| Phương án | Trình tự và điều kiện |
|---|---|
| Một bước | Dừng ứng dụng, xuất toàn bộ, nhập đích, so với nguồn, rồi chuyển lưu lượng. Thích hợp cơ sở dữ liệu nhỏ và cửa sổ bảo trì đủ. |
| Hai bước | Nạp dữ liệu ban đầu khi nguồn đang phục vụ, sau đó dùng **CDC — Change Data Capture** để truyền thay đổi. Kiểm thử chức năng, hiệu năng và tích hợp ở đích. Khi cutover, có thể dừng ghi trong thời gian ngắn để đồng bộ phần còn lại, kiểm chứng rồi đổi đích kết nối. |
| Mục tiêu không gián đoạn | Sao chép liên tục, phối hợp ứng dụng, chuyển quyền ghi, kiểm chứng nhất quán và chuẩn bị rollback. Kiểm tra độ trễ sao chép và ràng buộc tải thực để đánh giá có đạt mục tiêu hay không. |

Sao chép đồng bộ có thể tăng độ trễ nguồn vì phải chờ xác nhận sao chép. Sao chép bất đồng bộ giảm phần chờ đó, cần theo dõi độ trễ và đồng bộ cuối. Sách nêu DataSync, GoldenGate và SnapMirror như ví dụ công cụ truyền/sao chép ở các tầng khác nhau. Chọn cơ chế đúng loại dữ liệu và workload, đặc biệt khi cần CDC ở cấp giao dịch cơ sở dữ liệu.

### Di chuyển máy chủ

| Cách | Dữ liệu chuyển |
|---|---|
| Clone host hoặc OS | Agent chụp ảnh hệ điều hành trên nguồn và gửi snapshot sang đích, thường dùng chuyển một lần. |
| Sao chép OS | Sao chép tệp hệ điều hành, cần hiểu môi trường nguồn và tương thích đích. |
| Sao chép kiểu DR | Agent sao chép ở cấp tệp hoặc khối, có thể liên tục vào volume đích. |
| Sao chép volume | Chuyển nguyên ổ, nhập thành volume và gắn vào máy đám mây. |
| Sao chép máy ảo | Xuất image VMware hoặc OpenStack, nhập thành image cloud nếu tương thích, có thể khởi tạo máy nhiều lần. |
| Chuyển dữ liệu ứng dụng | Xuất, ánh xạ, nhập dữ liệu mà không mang OS hay runtime, thường cùng repurchase, replatform hoặc refactor. |
| Đóng gói container | Đóng gói binary và đưa dữ liệu cần thiết vào môi trường đích để chạy trên container runtime. |

Khi chỉ chuyển dữ liệu hệ thống đơn hàng, giữ quan hệ giữa ID khách, đơn hàng, dòng hàng và trạng thái thanh toán. Dữ liệu cần tương thích với ứng dụng đích dù phương pháp không lệ thuộc OS nguồn. Sách nêu AWS Application Migration Service cho rehost máy chủ và AWS Database Migration Service cho dữ liệu, Azure Migrate và Google Cloud Migration Center cho khảo sát, đánh giá, lập kế hoạch. Công cụ bên thứ ba như NetApp, Dynatrace hoặc OpenText phục vụ các phần việc khác nhau.

### Tích hợp, kiểm chứng và chuyển lưu lượng

Thực hiện kiểm chứng liên tục trong quá trình tích hợp.

#### Kiểm chứng

Kiểm tra vùng triển khai, mạng, luồng lưu lượng, khả năng khởi động/dừng máy và cấu hình CPU, RAM, đĩa. Dùng hiểu biết về ứng dụng để xác nhận các chức năng cơ bản trước khi thử phụ thuộc.

#### Tích hợp

Thử Active Directory, CRM, máy quản lý bản vá hoặc cấu hình, dịch vụ dùng chung và API của đối tác. Ví dụ xác nhận nhà cung cấp nhận feed khi có đơn mua. Chạy unit test, smoke test và UAT theo phạm vi. Dùng kết quả để chủ ứng dụng và chủ nghiệp vụ duyệt cutover.

#### Quy trình cutover

Đổi lưu lượng từ nguồn sang đích. Xem thời gian dừng chấp nhận được, tần suất cập nhật, mẫu đọc/ghi, đồng bộ và sao lưu, DNS, khung giờ, mức quan trọng dữ liệu và phê duyệt thay đổi. Trình tự phụ thuộc chọn di chuyển một bước, hai bước hoặc mục tiêu không gián đoạn.

![Hình 5.7 — Cutover blue-green](assets/hinh-5.7.jpg)

*Hình 5.7 — Chuyển lưu lượng trực tiếp với blue-green. [Bản dịch nhãn](CHU-TRONG-HINH.md#hình-57).*

Trong ví dụ, **blue** là production hiện tại ở Ireland. **Green** là đích AWS ở Bắc Virginia, gồm cụm EC2 cho web, cụm EC2 ứng dụng và RDS. Route 53 phân lưu lượng, hình chụp một thời điểm 20% vào blue và 80% vào green. Dữ liệu sao chép từ cơ sở dữ liệu tại chỗ lên RDS, đồng thời nhóm kiểm thử đích. Khi kết quả ổn định, tăng dần đến 100% vào green. Giữ blue sẵn để quay lui, rồi ngừng hoặc tái sử dụng khi điều kiện kết thúc đã đạt. Chương 14 trình bày thêm blue-green.

Kiểm tra chiến lược đồng bộ và quyền ghi trước khi vận hành song song. Việc chuyển DNS không tự bảo toàn các giao dịch ghi ở green khi quay về blue. Với cửa sổ bảo trì, có thể dừng lưu lượng, ngắt ứng dụng, đồng bộ CDC lần cuối, chạy smoke test nhanh rồi chuyển người dùng sang đích. Sách nêu AWS DMS và Oracle GoldenGate cho di chuyển cơ sở dữ liệu và truyền thay đổi.

### Vận hành ứng dụng trên đám mây

Đưa ứng dụng về mức dịch vụ đã thống nhất với nghiệp vụ. So sánh quy trình tại chỗ với nhu cầu đích để cập nhật quy trình và đào tạo. Phân công vá máy, log ứng dụng và dịch vụ, giám sát, quản lý sự kiện, vận hành bảo mật, cấu hình, tài sản, thay đổi, DR và sẵn sàng cao.

ITSM tổ chức hoạt động lập kế hoạch, tạo, vận hành và hỗ trợ dịch vụ CNTT. ITIL cung cấp thực hành để triển khai ITSM. Điều chỉnh quy trình để dùng được độ linh hoạt, bảo mật và cách tính chi phí của đám mây. Vận hành đi tiếp với tối ưu liên tục.

[Tiếp theo — AI hỗ trợ di chuyển và tối ưu](06-ai-va-toi-uu.md)
