# Khả năng tương tác, chuyển đổi môi trường và tự động hóa

[Nội dung chương](README.md) · Trang PDF gốc 151–155

## Đảm bảo khả năng tương tác, chuyển đổi môi trường

Đây là những thuộc tính thiết yếu trong hệ thống phân tán. Tổ chức hiếm khi hoạt động độc lập. Ứng dụng cần giao tiếp hệ thống nội bộ, đối tác ngoài, nền tảng bên thứ ba, dịch vụ đám mây. Thiết kế có xét hai thuộc tính giúp linh hoạt dài hạn, giảm phụ thuộc nhà cung cấp hoặc công nghệ.

### Xây dựng khả năng tương tác

Khả năng tương tác là việc ứng dụng làm việc với ứng dụng khác qua định dạng, giao thức chuẩn. Ứng dụng thường nhận dữ liệu từ các hệ thống phía trước, cung cấp cho hệ thống phía sau nên cần thiết lập giao tiếp liền mạch.

Ví dụ thương mại điện tử cần kết nối hệ sinh thái quản lý chuỗi cung ứng, gồm ERP ghi giao dịch, quản lý vòng đời vận tải, công ty giao hàng, quản lý đơn, kho, nhân lực.

Các hệ thống cần trao đổi thuận lợi để tạo chức năng đầu cuối từ đặt đến giao hàng. Những tình huống tương tự có ở y tế, sản xuất, viễn thông.

Để tương tác, kiến trúc sư cần các việc sau.

- Xác định mọi phụ thuộc hệ thống sớm trong thiết kế.
- Định nghĩa giao thức giao tiếp, hợp đồng dữ liệu rõ ràng.
- Dùng tiêu chuẩn trao đổi được áp dụng rộng rãi.
- Thiết kế API có tính tương thích ngược.

Kiến trúc hiện đại thường dùng RESTful API với JSON hoặc XML. Hệ thống hướng sự kiện có thể dùng message broker, schema sự kiện chuẩn. Tiêu chuẩn chuyên ngành cũng có thể áp dụng theo quy định, miền nghiệp vụ.

Giao diện chuẩn giảm chi phí, phức tạp tích hợp; kết nối mới dễ hơn, ít rủi ro hơn. Điều này quan trọng với doanh nghiệp lớn, mô hình kinh doanh dựa trên hệ sinh thái.

Với AI tác nhân, tác nhân có thể cần quyền kiểm soát đến CRM, ticket, cơ sở tri thức, phân tích, bộ máy quy trình, API doanh nghiệp. Thiết kế dựa trên hợp đồng ổn định, quyền giới hạn phạm vi, log kiểm toán, giới hạn tốc độ, người sở hữu rõ. **MCP — Model Context Protocol** là tiêu chuẩn mở kết nối ứng dụng AI với dữ liệu ngoài, công cụ, quy trình. Khi dùng MCP hoặc giao thức tương tự, tập trung hợp đồng, xác thực, phân quyền, phiên bản, log, quyền công cụ, quản trị dữ liệu, xử lý lỗi.

### Xây dựng khả năng chuyển đổi môi trường

Portability cho phép ứng dụng chạy ở môi trường khác với mức sửa đổi tối thiểu. Hệ thống có thể linh hoạt trước hệ điều hành, phần cứng, nhà cung cấp đám mây, môi trường thực thi. Điều đó bảo vệ trước khóa chặt nhà cung cấp, giúp kiến trúc phát triển cùng công nghệ.

Ngôn ngữ, framework, hệ điều hành liên tục có phiên bản mới. Kiến trúc cần thích ứng, hạn chế thiết kế lại toàn bộ. Ứng dụng cũng thường trải trên trình duyệt, di động, hệ thống tại chỗ, đám mây.

Ứng dụng di động cần hỗ trợ iOS, Android. Framework đa nền tảng, chẳng hạn dựa trên JavaScript, giúp giảm công việc trùng lặp, đơn giản bảo trì. Chọn ngôn ngữ, runtime được hỗ trợ rộng giúp bảo trì dài hạn, linh hoạt triển khai.

Portability còn bao gồm các nội dung sau.

- Chạy nhất quán giữa môi trường phát triển, staging, production.
- Chuyển tải giữa hạ tầng tại chỗ và đám mây công cộng.
- Triển khai container trên các nhà cung cấp đám mây khác nhau.
- Trừu tượng hóa hạ tầng bằng IaC.

Container và runtime chuẩn đóng gói ứng dụng cùng phụ thuộc, giúp hành vi nhất quán giữa nền tảng. IaC giúp tái tạo môi trường tin cậy trên nhiều vùng, nhà cung cấp.

Với AI, AI tác nhân, tính chuyển đổi có ý nghĩa chiến lược. Bạn có thể cần đổi nhà cung cấp mô hình, nền tảng suy luận, cơ sở dữ liệu vector mà giữ nghiệp vụ cốt lõi. Trừu tượng quanh gọi mô hình, tích hợp công cụ hỗ trợ việc này. Gắn chặt dịch vụ AI độc quyền có thể làm di chuyển sau này tốn kém, phức tạp.

Khả năng tương tác giúp hệ thống giao tiếp hiệu quả, portability giúp di chuyển và thích ứng công nghệ. Cả hai giảm chi phí dài hạn, nợ kỹ thuật, rủi ro kiến trúc. Tự động hóa giúp giữ portability, nhất quán môi trường, được trình bày tiếp theo.

## Tự động hóa xuyên suốt

Công việc thủ công lặp lại dễ sai sót. Tự động hóa tăng nhất quán, năng suất, hiệu quả chi phí, giúp nhóm tập trung giải quyết vấn đề, công việc giá trị cao.

Khi thiết kế, xem xét tự động hóa các hoạt động lặp lại sau.

- **Kiểm thử ứng dụng.** Kiểm thử mỗi thay đổi để phát hiện lỗi trước phát hành. Tự động hóa test lặp lại, chạy ở quy mô production khi phù hợp. Canary release đưa thay đổi cho nhóm nhỏ trước triển khai rộng. A/B test so sánh phản ứng người dùng giữa hai trải nghiệm.
- **Hạ tầng CNTT.** Dùng IaC như Ansible, Terraform, Amazon CloudFormation. Tạo môi trường có thể rút từ ngày xuống phút. IaC giúp tránh sai cấu hình, tạo bản sao môi trường.
- **Log, giám sát, cảnh báo.** Giám sát liên tục các phần ứng dụng để chủ động sửa lỗi. Tự động hóa là cách theo dõi hệ thống lớn, hoạt động, log nhằm đảm bảo vận hành đúng mong muốn. Từ dữ liệu giám sát, tự tăng quy mô hoặc cảnh báo nhóm hành động.
- **Triển khai.** Pipeline CI/CD giúp phát hành thay đổi nhỏ, tăng dần, thường xuyên, nhất quán.
- **Bảo mật.** Tự động theo dõi lưu lượng, cảnh báo hoạt động đáng ngờ, phản ứng phù hợp để phát hiện, khoanh vùng tấn công nhanh.

Với AI tác nhân, tự động hóa mở rộng sang vòng đời mô hình, quy trình tác nhân. Quản lý phiên bản mô hình, pipeline kiểm chứng, kích hoạt huấn luyện lại, thực thi hàng rào bảo vệ cần được tự động hóa. Vòng suy luận có thể cần giám sát tự động phát hiện bất thường, tiêu thụ quá nhiều tài nguyên.

Tự động hóa đem lại ổn định, tốc độ, sự tin cậy trong hệ thống phức tạp, chuyển môi trường quản lý thủ công thành hệ thống có khả năng tự điều chỉnh.

Khi hệ thống phân tán, thông minh hơn, tự động hóa trở thành trọng tâm vận hành xuất sắc. Chương 12 trình bày sâu hơn.

[Tiếp theo — Vận hành, ràng buộc và MVP](08-van-hanh-rang-buoc-va-mvp.md)
