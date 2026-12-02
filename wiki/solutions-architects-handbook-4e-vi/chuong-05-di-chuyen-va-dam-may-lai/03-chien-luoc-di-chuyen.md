# Xây dựng và chọn chiến lược di chuyển

[Mục lục chương](README.md) · Trang PDF 225–239

## Xây dựng chiến lược di chuyển lên đám mây

Ưu tiên ứng dụng dựa trên giá trị, rủi ro, chi phí và mức sẵn sàng. Gắn từng động lực với kết quả đo được như rút thời gian đưa tính năng ra thị trường, giảm công vận hành, tăng khả năng phục hồi hoặc mở rộng.

- Hạ tầng cũ, sắp hết hợp đồng thuê, thiếu lưu trữ hay năng lực tính toán là lý do xem lại trung tâm dữ liệu.
- Nhu cầu hiện đại hóa gồm mở rộng, tin cậy, bảo trì, phát hành nhanh, container, serverless, microservice và xử lý theo sự kiện.
- Đổi mới có thể đến từ trải nghiệm số, GenAI, AI tác nhân, phân tích, ML, tìm kiếm thông minh, cá nhân hóa và IoT.
- Cải thiện chi phí và vận hành bằng cách giảm đầu tư ban đầu, tối ưu tài nguyên, giảm bảo trì và trả theo sử dụng.
- Tăng khả năng phục hồi và phục vụ toàn cầu với DR, liên tục kinh doanh, CDN và dịch vụ biên.
- Cải thiện năng suất bằng tự động hóa, tự phục vụ, vận hành có AI hỗ trợ và pipeline lặp lại được.

Dev/test, website và tài sản số là các điểm bắt đầu phổ biến. Nền tảng đám mây cung cấp backend co giãn, CDN, định danh, API và tích hợp để tiếp cận cả web, điện thoại và máy tính bảng. Thu thập, lưu trữ, phân tích và chia sẻ dữ liệu ở quy mô lớn cũng là động lực quan trọng.

GenAI có thể tóm tắt, đề xuất, viết mô tả sản phẩm và phản hồi hỗ trợ. AI tác nhân có thể hỗ trợ onboarding, phân loại sự cố, xử lý bồi thường hoặc các quy trình nhiều bước. Cân nhắc dữ liệu, an toàn, độ tin cậy, đánh giá và chi phí trước khi dùng. Chẳng hạn quy tắc có thể xử lý trả hàng trong 30 ngày dựa vào ngày mua và trạng thái đơn. Với tranh chấp, tác nhân có thể thu thập tin nhắn, điều khoản bảo hành và hồ sơ giao hàng, rồi chuyển đề xuất cho người duyệt. Hoàn tiền vẫn theo chính sách và quyền quyết định của nhà bán lẻ.

Di chuyển còn là thay đổi con người, quy trình và văn hóa. Thống nhất tầm nhìn với lãnh đạo, nâng kỹ năng và xây cam kết trong các nhóm. Một chương trình thường kết hợp nhiều chiến lược và công cụ. Lựa chọn ảnh hưởng thời gian và cách gom ứng dụng thành đợt.

![Hình 5.3 — Chiến lược di chuyển](assets/hinh-5.3.jpg)

*Hình 5.3 — Các lựa chọn di chuyển và hiện đại hóa. [Bản dịch nhãn](CHU-TRONG-HINH.md#hình-53).*

Bắt đầu bằng kiểm kê ứng dụng, phụ thuộc, luồng dữ liệu, hạ tầng, mức thiết yếu, tuân thủ và rủi ro. Có thể di chuyển nhanh với relocate, rehost hoặc replatform, hiện đại hóa bằng cloud-native, refactor, reimagine hoặc repurchase, hoặc giữ lại hay ngừng. Ví dụ, hệ điều hành hết hỗ trợ có thể nâng cấp khi chuyển. CRM cũ có thể thay bằng SaaS. Ứng dụng nguyên khối chậm phát hành có thể tách các dịch vụ phù hợp. Chọn theo mục tiêu kinh doanh.

### Di chuyển ít thay đổi ứng dụng

Nhóm lift-and-shift ưu tiên tốc độ, thoát trung tâm dữ liệu hoặc giữ liên tục vận hành. Lợi ích cloud-native thường đến ở giai đoạn tối ưu sau đó.

#### Rehost — chuyển gần như nguyên trạng

Di chuyển máy hoặc ứng dụng lên hạ tầng đám mây với ít thay đổi. Nhanh, dễ dự đoán và lặp lại. Phù hợp môi trường dev/test tạm, phần mềm đóng gói như SAP hoặc SharePoint, hay ứng dụng không có lộ trình cải tiến tích cực. Có thể tối ưu sau khi chạy ổn định. Nếu nền tảng cần nâng cấp, cân nhắc replatform.

#### Replatform — đổi nền tảng có chọn lọc

Nâng hệ điều hành, engine cơ sở dữ liệu hoặc phiên bản phần mềm, hay dùng lưu trữ, cơ sở dữ liệu, triển khai và giám sát quản lý sẵn. Ví dụ sách nêu nâng Windows Server 2016 lên 2025, chuyển sang Oracle Database 23ai hoặc cơ sở dữ liệu quản lý. Kiến trúc ứng dụng cốt lõi được giữ phần lớn. Có thể phải cài lại phần mềm trên đích và kiểm thử kỹ tương thích, bảo mật và hiệu năng sau chuyển.

#### Relocate — di chuyển cả nền tảng

Chuyển workload đã chạy dưới VMware hoặc container lên môi trường tương thích với ít sửa đổi ở cấp ứng dụng. Kiểm kê cấu hình hiện có và chọn công cụ theo nền tảng. Sách nêu VMware vMotion cho di chuyển máy ảo giữa các host đang hoạt động, và Docker cho workload container. Tốc độ thực tế phụ thuộc kết nối, phụ thuộc, quy mô và quy trình kiểm chứng.

### Hiện đại hóa theo hướng cloud-native

Cách này thường đòi hỏi nhiều kỹ thuật ban đầu. Đổi lại, ứng dụng có thể tận dụng container, serverless, quản lý sẵn, quan sát và tự động hóa để cải thiện tốc độ phát hành và tối ưu chi phí theo tải.

#### Refactor — tái cấu trúc ứng dụng

Giữ năng lực nghiệp vụ chính, đổi cách xây, triển khai, mở rộng, bảo vệ và vận hành. Tách thành phần nguyên khối, đưa trạng thái ra ngoài máy ứng dụng, thay middleware tự quản bằng dịch vụ quản lý, dùng container hoặc thiết kế lại lớp dữ liệu. Ví dụ thương mại điện tử tách danh mục, giỏ hàng, thanh toán và giao hàng. Ngân hàng có thể chỉ chuyển thông báo khách hàng sang sự kiện, giữ phần giao dịch cốt lõi.

Các lựa chọn gồm thay runtime, hiện đại hóa kho dữ liệu, lập trình lại thành phần rủi ro cao và dùng hàm serverless cho luồng phù hợp. Cân nhắc kỹ năng, kiểm thử, phụ thuộc, nhất quán dữ liệu, mạng, bảo mật, tuân thủ và năng lực vận hành. Có thể ưu tiên thành phần gây khó khăn lớn nhất.

#### Reimagine — thiết kế lại năng lực nghiệp vụ

Xem lại trải nghiệm, quy trình, cách dùng dữ liệu và tự động hóa. Ví dụ thay cổng hỗ trợ cũ bằng nền tảng tự phục vụ có GenAI, phân loại ca bằng tác nhân, truy xuất bài đã duyệt, phân tích cảm xúc, định tuyến và phê duyệt các hành động nhạy cảm. Trong y tế, có thể kết hợp đọc tài liệu, kiểm tra chính sách lâm sàng và hướng dẫn người duyệt. Những cơ hội khác gồm cá nhân hóa, ra quyết định dựa trên phân tích và hành trình khách hàng theo sự kiện.

Cần mời chủ sản phẩm, nhóm kinh doanh, bảo mật, tuân thủ, vận hành và người dùng sớm. Quản lý phạm vi, quyền sở hữu và quản trị. Giá trị kỳ vọng có thể là trải nghiệm tốt, quy trình nhanh, năng lực số mới hoặc cách vận hành tốt hơn.

#### Repurchase — mua hoặc thay sản phẩm

Kiểm tra giấy phép tại chỗ có hiệu lực khi chạy trên đám mây. Có thể mua giấy phép hoặc phiên bản phù hợp, hay thay hệ thống hiện tại bằng SaaS cùng loại hoặc sản phẩm quản lý. So sánh ROI với phương án tự hiện đại hóa, gồm cả tích hợp và vận hành.

> **Hợp lý hóa danh mục workload.** Rà lại dịch vụ để quyết định giữ, cập nhật, ngừng hoặc hợp nhất. Ví dụ gom nhiều CRM thành một hệ thống để giảm trùng lặp, đơn giản hóa vận hành và gắn tài nguyên với mục tiêu kinh doanh.

### Giữ lại hoặc ngừng hệ thống

#### Retain — giữ lại

Ứng dụng thiết yếu có thể phải ở lại vì nền tảng chưa hỗ trợ, giấy phép, độ trễ, quy định hoặc phụ thuộc hệ thống cũ. Đánh giá khả năng chuyển và lý do giữ. Duy trì kết nối lai nếu phần giữ lại cần giao tiếp với ứng dụng đã chuyển. Có thể xem lại sau khi ràng buộc được tháo gỡ.

#### Retire — ngừng sử dụng

Rà ứng dụng ít dùng, dư thừa, sắp ngừng, tiêu tốn dung lượng hoặc thiếu giá trị di chuyển. Ví dụ gồm tài nguyên trùng sau sáp nhập, máy chủ DR cũ, host dự phòng đã có khả năng thay thế, công cụ bên thứ ba có chức năng tích hợp tương ứng. Kiểm kê để phát hiện cả máy chủ chưa có chủ sở hữu rõ.

## Chọn chiến lược di chuyển

| Chiến lược | Mô tả | Thời gian và chi phí | Cơ hội |
|---|---|---|---|
| Retire hoặc retain | Ngừng hệ thống ít giá trị hoặc giữ workload tại chỗ | Thấp | Đơn giản danh mục |
| Relocate | Dời nền tảng, ít đổi ứng dụng | Thấp đến vừa | Tối ưu sau di chuyển |
| Rehost | Dời workload với ít sửa đổi | Thấp đến vừa | Tối ưu sau di chuyển |
| Replatform | Đổi có chọn lọc để dùng dịch vụ quản lý | Vừa | Tận dụng dịch vụ quản lý |
| Refactor | Thiết kế lại dịch vụ, dữ liệu và tích hợp | Cao | Mở rộng theo hướng cloud-native |
| Reimagine | Thiết kế lại nghiệp vụ, trải nghiệm và mô hình có AI hỗ trợ | Rất cao | Năng lực số mới |
| Repurchase | Thay bằng SaaS hoặc sản phẩm quản lý | Vừa | Tận dụng dịch vụ quản lý |

*Bảng 5.1 — So sánh các chiến lược di chuyển.*

Đánh giá ngân sách, nhân lực, thời gian và kỹ năng. Kiểm soát rủi ro mất hoặc lộ dữ liệu bằng bảo vệ đường truyền và kiểm chứng tính toàn vẹn. Chia theo đợt và chọn giờ thấp điểm để giảm gián đoạn. Lập ngân sách rõ để tránh vượt chi phí. Kiểm thử tương thích, hiệu năng và tích hợp. Đào tạo hoặc bổ sung chuyên gia khi thiếu năng lực. Xác định yêu cầu tuân thủ và khả năng chuyển nhà cung cấp khi phụ thuộc dịch vụ độc quyền.

Có thể chuyển ứng dụng trước, rồi chuyển SQL Server sang nền tảng cơ sở dữ liệu đích như Aurora hoặc Azure SQL sau khi xác minh tương thích và ứng dụng ổn định, rồi tối ưu theo hướng serverless khi phù hợp. Quy hoạch để các nhóm làm việc độc lập. Cân nhắc nội bộ hay thuê ngoài, tăng phối hợp phát triển và vận hành theo DevOps. Khảo sát ban đầu đôi khi phát hiện cơ hội tối ưu và siết bảo mật ngay ở môi trường hiện tại.

[Tiếp theo — Khảo sát, phân tích, lập kế hoạch và thiết kế](04-khao-sat-den-thiet-ke.md)
