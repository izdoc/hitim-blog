# Đối soát sổ cái ngân hàng và rà soát kiến trúc

[Nội dung chương](README.md) · Trang PDF gốc 206–208

## Kiến trúc tác nhân cho đối soát sổ cái ngân hàng

Nhiều hệ thống nội bộ tạo bản ghi giao dịch cần đối soát để có một góc nhìn sổ cái thống nhất. Tự động hóa truyền thống xử lý giao dịch đơn giản bằng luật xác định. Khi có ngoại lệ, chuyên viên thường phải thu thập bằng chứng, so bản ghi, tìm bút toán thiếu, kiểm tra chính sách và chuyển hồ sơ cho tài chính hoặc rủi ro. Kiến trúc tác nhân hỗ trợ công việc này trong phạm vi thẩm quyền tài chính được xác định.

Bắt đầu bằng điều phối quy trình và con người rà soát. Bộ máy quy trình quản lý hồ sơ đối soát. Tác nhân RAG lấy chính sách, quy tắc tài khoản, mẫu ngoại lệ trước đây. Bộ lập kế hoạch chia hồ sơ thành thu bằng chứng, phân loại, đề xuất ghép, đánh giá rủi ro, chuyển người duyệt. Tác nhân dùng công cụ truy vấn hệ thống giao dịch qua API chỉ đọc. Bộ phản biện xem đề xuất có bằng chứng hỗ trợ hay không.

- **Rủi ro thấp.** Lỗi định dạng hoặc bản ghi nguồn trùng có bằng chứng rõ. Hệ thống có thể đề xuất cách giải quyết tự động.
- **Rủi ro trung bình.** Chuẩn bị hành động đề xuất cho người duyệt.
- **Rủi ro cao.** Chuyển chuyên gia khi có dấu hiệu gian lận, liên quan báo cáo quản lý hoặc có tác động tài chính trọng yếu.

Mức tự chủ gắn với rủi ro, chất lượng bằng chứng và chính sách. Tầng trải nghiệm có thể là dashboard đối soát để chuyên viên xem hồ sơ, bằng chứng, đề xuất và lịch sử phê duyệt. Lớp điều khiển có kho hồ sơ, bộ máy chính sách, quy trình duyệt và log kiểm toán. Môi trường chạy có bộ lập kế hoạch, thu bằng chứng, đề xuất ghép, phân loại rủi ro và phản biện. Tầng tri thức gồm tài liệu chính sách, quy tắc tài khoản, tóm tắt ngoại lệ trước đây và runbook. Tầng công cụ cung cấp quyền đọc hệ thống giao dịch, còn quyền ghi đi qua quy trình tài chính đã được duyệt.

Tình huống kết hợp RAG, điều phối quy trình, lập kế hoạch và thực thi, phản biện và phê duyệt của con người. Đây là hệ thống doanh nghiệp áp dụng năng lực tác nhân trong ranh giới rõ ràng.

Mọi đề xuất phải truy vết được. Lưu bản ghi nguồn, logic ghép, chính sách truy xuất, chỉ báo độ tin cậy, quyết định người duyệt và hành động cuối. Khi kiểm toán, tổ chức có thể dựng lại vì sao hệ thống đề nghị ghép hoặc chuyển cấp. Điều này đặc biệt quan trọng trong hệ thống tài chính cần giải thích và kiểm soát.

Xác định thời gian lưu dữ liệu. Có thể cần giữ bằng chứng giao dịch cho kiểm toán lâu hơn tóm tắt suy luận tạm. Che dữ liệu nhạy cảm trong log khi có thể. Kiểm soát lịch sử hồ sơ theo vai trò. Bộ nhớ chỉ giữ thông tin tài chính theo mục đích được duyệt.

## Danh sách kiểm tra khi rà soát kiến trúc

Trước khi phê duyệt, hội đồng rà giá trị kinh doanh và mức trưởng thành kiểm soát. Kiểm tra kiến trúc có phù hợp quy trình, giới hạn tự chủ, quản trị bộ nhớ, kiểm soát công cụ, đánh giá có ý nghĩa và nhóm vận hành có thể hỗ trợ.

![Hình 4.9 — Danh sách kiểm tra kiến trúc](assets/hinh-4.9.jpg)

*Hình 4.9 — Danh sách kiểm tra khi rà soát kiến trúc AI tác nhân. [Bản dịch nhãn hình](CHU-TRONG-HINH.md#hình-49).*

Xác định rủi ro còn lại, giao người sở hữu, quyết định có chấp nhận được không. Khi còn quá cao, giảm tự chủ, thu hẹp phạm vi, cải thiện kiểm soát hoặc giữ chế độ hỗ trợ.

[Tiếp theo — Triển khai, trách nhiệm và tổng kết](10-trien-khai-trach-nhiem-va-tong-ket.md)
