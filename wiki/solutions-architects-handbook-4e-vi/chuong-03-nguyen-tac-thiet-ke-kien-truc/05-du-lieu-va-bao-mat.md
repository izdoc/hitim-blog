# Thiết kế dựa trên dữ liệu và bảo mật xuyên suốt

[Nội dung chương](README.md) · Trang PDF gốc 141–145

## Tư duy thiết kế dựa trên dữ liệu

Mọi hệ thống phần mềm xoay quanh dữ liệu. Ứng dụng thu thập, xử lý, lưu trữ, phân tích, bảo vệ thông tin. Với thương mại điện tử, ngân hàng hay AI, dữ liệu là tài sản cốt lõi tạo chức năng, giá trị kinh doanh.

Thương mại điện tử quản lý danh mục sản phẩm, hồ sơ khách, phương thức thanh toán, lịch sử giao dịch, tồn kho, hành vi. Ngân hàng xử lý hồ sơ tài chính nhạy cảm, log giao dịch, số dư, dữ liệu báo cáo quản lý. Kiến trúc phải lưu an toàn, truy cập hiệu quả, giữ toàn vẹn, nhất quán. Thiết kế dữ liệu kém gây khó mở rộng, rủi ro bảo mật, hoạt động thiếu hiệu quả.

Kiến trúc sư nên bắt đầu bằng việc hiểu dữ liệu.

- Hệ thống tạo loại dữ liệu gì?
- Dữ liệu được truy cập thường xuyên đến đâu?
- Dữ liệu tăng theo thời gian ra sao?
- Cần bảo đảm tính nhất quán ở mức nào?
- Áp dụng yêu cầu tuân thủ, quy định nào?

Đặc điểm dữ liệu ảnh hưởng lựa chọn cơ sở dữ liệu, kiến trúc lưu trữ, cache, sao chép, sao lưu. Hệ thống giao dịch có thể cần nhất quán mạnh; nền tảng phân tích có thể ưu tiên mở rộng, thông lượng.

Dùng các câu hỏi sau để định hướng kiến trúc.

- Ai sở hữu dữ liệu?
- Dữ liệu được phân loại thế nào?
- Quy tắc lưu giữ, quyền riêng tư nào áp dụng?
- Dữ liệu tăng nhanh đến đâu?
- Cần mức nhất quán nào?
- Cách truy cập nào chiếm ưu thế?
- Dữ liệu nào cần cache, sao chép, lưu trữ dài hạn, tìm kiếm, phân tích?
- Dữ liệu nào cung cấp cho truy xuất AI, báo cáo hoặc quyết định vận hành?

Câu trả lời ảnh hưởng lựa chọn cơ sở dữ liệu, tích hợp, quản trị, chi phí, hiệu năng. Vận hành xuất sắc cũng phụ thuộc dữ liệu. Hệ thống giám sát thu log, metric, trace để nhìn sức khỏe. Dashboard biến telemetry thô thành hiểu biết có thể hành động. Cảnh báo tự động giúp phản ứng nhanh trước bất thường. Khả năng quan sát dữ liệu cần thiết để duy trì hiệu năng, sẵn sàng, bảo mật hiệu quả.

Về kinh doanh, dữ liệu thúc đẩy quyết định, đổi mới. Phân tích hành vi khách, xu hướng giao dịch, mẫu sử dụng giúp tối ưu sản phẩm, tăng doanh thu. Kiến trúc sư cần thiết kế vừa bảo vệ dữ liệu vừa tạo điều kiện rút ra hiểu biết, cải tiến liên tục.

Với AI, AI tác nhân, chất lượng dữ liệu huấn luyện ảnh hưởng mô hình; dữ liệu truy xuất ảnh hưởng độ chính xác; kho bộ nhớ ảnh hưởng suy luận tác nhân. Pipeline dữ liệu, kiểm soát quản trị, vòng phản hồi quan trọng để giữ hệ thống đáng tin, hiệu quả. Xử lý dữ liệu kém có thể tạo đầu ra thiên lệch, rủi ro bảo mật, hiệu năng suy giảm.

Dữ liệu là tài sản kinh doanh chiến lược. Tư duy đặt dữ liệu lên trước giúp kiến trúc mở rộng thông minh, vận hành tin cậy, tạo giá trị đo được.

## Áp dụng bảo mật ở mọi nơi

Bảo mật là nguyên tắc nền tảng cần có ở mọi lớp kiến trúc ngay từ thiết kế. Khoảng trống bảo mật có thể gây thiệt hại kinh doanh, giảm niềm tin, rủi ro tuân thủ. Các quy định, khung bảo đảm thường gặp gồm **PCI DSS — Payment Card Industry Data Security Standard**, **HIPAA — Health Insurance Portability and Accountability Act**, **GDPR — General Data Protection Regulation**, báo cáo **SOC — System and Organization Controls**. Yêu cầu cụ thể phụ thuộc ngành, khu vực, dữ liệu liên quan.

Bảo mật ảnh hưởng lớn đến thiết kế nên phải hiểu nhu cầu trước khi bắt đầu. Cần đưa vào việc chuẩn bị nền tảng ở cấp phần cứng, phát triển ứng dụng ở cấp phần mềm.

Các khía cạnh cần xem trong giai đoạn thiết kế gồm những nội dung sau.

- **An ninh vật lý trung tâm dữ liệu.** Bảo vệ mọi tài nguyên CNTT trước tiếp cận trái phép.
- **Bảo mật mạng.** Bảo vệ mạng để ngăn truy cập máy chủ trái phép.
- **Quản lý định danh, truy cập — IAM.** Chỉ người đã xác thực được truy cập ứng dụng; phân quyền giới hạn hành động.
- **Dữ liệu khi truyền.** Bảo vệ dữ liệu đi qua mạng, internet.
- **Dữ liệu khi lưu.** Bảo vệ dữ liệu trong cơ sở dữ liệu, các kho khác.
- **Giám sát bảo mật.** Ghi nhận sự kiện, cảnh báo nhóm để hành động.

Thiết kế cần cân bằng yêu cầu như mã hóa với hiệu năng, độ trễ. Mã hóa thêm xử lý vì dữ liệu cần giải mã để dùng. Ứng dụng phải dự liệu phần xử lý bổ sung để giữ hiệu năng tổng thể. Xác định trường hợp cần mã hóa, chẳng hạn dữ liệu bí mật.

Cũng cần tuân thủ luật địa phương. Điều này thiết yếu trong ngành có quản lý như y tế, tài chính, cơ quan chính phủ liên bang. Từng loại tuân thủ có yêu cầu riêng, thường gồm bảo vệ dữ liệu, ghi lại hoạt động để kiểm toán. Thiết kế cần log, giám sát toàn diện phục vụ yêu cầu này.

Bảo mật còn là khía cạnh quan trọng của chống chịu. **DDoS — Distributed Denial of Service**, tấn công từ chối dịch vụ phân tán, đẩy lưu lượng giả làm người dùng thật khó truy cập. Phân đoạn mạng, giới hạn tốc độ, tường lửa ứng dụng web, lọc lưu lượng giúp giảm thiểu. Giảm phơi lộ công khai, giữ dịch vụ quan trọng trong mạng riêng giúp thu hẹp bề mặt tấn công.

Tự động hóa bảo mật giảm thời gian phản ứng, hỗ trợ khoanh vùng sự cố. Kiểm soát tự động hỗ trợ giám sát, phát hiện, phân tích, khắc phục liên tục, giúp nhóm ứng phó nhanh hơn lỗ hổng, xâm nhập.

Với AI, AI tác nhân, cần xét thêm các yếu tố sau.

- Tấn công prompt injection.
- Gọi công cụ trái phép.
- Rò rỉ dữ liệu qua đầu ra mô hình.
- Kiểm soát truy cập mô hình, lạm dụng API.
- Xử lý an toàn bộ nhớ, ngữ cảnh hội thoại.

Quy trình tác nhân phải thực thi phân quyền chặt khi gọi công cụ, hệ thống ngoài. Log, giám sát cần theo dõi cả hành vi suy luận, mẫu dùng công cụ. Bảo mật AI cần biện pháp kỹ thuật và chính sách quản trị.

Bắt đầu thiết kế bằng tư duy mô hình hóa đe dọa. Xác định tài sản, người dùng, ranh giới tin cậy, điểm vào, kịch bản lạm dụng, phạm vi ảnh hưởng. Sau đó gắn kiểm soát như IAM, đặc quyền tối thiểu, phân đoạn mạng, mã hóa, log kiểm toán, quản lý bí mật; với AI thêm cấp quyền công cụ, giảm thiểu prompt injection.

Bảo mật là thực hành kiến trúc liên tục bảo vệ hạ tầng, ứng dụng, dữ liệu, quy trình thông minh. Chương sau sẽ đào sâu kỹ thuật bảo mật. Hệ thống an toàn còn cần dễ dùng, dễ tiếp cận để thành công thực tế.

Sản phẩm nhiều tính năng sẽ thu hút rộng hơn khi người dùng dễ điều hướng, tiếp cận. Hai thuộc tính này có ảnh hưởng lớn đến thành công sản phẩm, được trình bày trong phần sau.

[Tiếp theo — Dễ dùng, dễ tiếp cận và tái sử dụng](06-de-dung-tiep-can-va-tai-su-dung.md)
