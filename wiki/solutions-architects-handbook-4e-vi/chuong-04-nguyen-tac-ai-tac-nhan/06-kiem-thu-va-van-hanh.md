# Kiểm thử, đánh giá và sẵn sàng vận hành

[Nội dung chương](README.md) · Trang PDF gốc 194–197

## Chiến lược kiểm thử và đánh giá

Kiểm thử AI tác nhân cần kiểm tra kết quả và toàn bộ cách đạt kết quả. Chức năng **Measure** trong Khung quản lý rủi ro AI của NIST giúp định nghĩa kiểm thử lặp lại được, ghi kết quả và theo dõi rủi ro sau triển khai. Đánh giá theo kịch bản với kết quả nghiệp vụ mong đợi. Kiểm tra đầy đủ dấu vết thực thi gồm truy xuất, lần gọi công cụ, kiểm tra chính sách, phê duyệt và trạng thái cuối. Phát lại để kiểm tra nhất quán và phục hồi. Sách cũng dẫn danh mục OWASP để định hướng kiểm thử phòng vệ. [NIST AI RMF, phần Measure](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/) · [OWASP Top 10 cho ứng dụng tác nhân 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)

Thiết kế để kiểm thử từng lớp kiến trúc, gồm mục tiêu, kế hoạch, truy xuất, bộ nhớ, công cụ, chính sách, phê duyệt, bộ đánh giá và giám sát. Kế hoạch hợp lý vẫn có thể dẫn đến lời gọi công cụ không an toàn. Câu trả lời trôi chảy có thể thiếu bằng chứng. Quy trình chạy xong vẫn có thể vi phạm chính sách.

| Mức kiểm thử | Nội dung kiểm tra | Ví dụ |
|---|---|---|
| Thành phần | Schema công cụ, quy tắc chính sách, bộ lọc truy xuất, mẫu prompt | Cổng từ chối yêu cầu hoàn tiền thiếu ID khách hoặc token phê duyệt. |
| Kịch bản | Quy trình nghiệp vụ đầu cuối với chuyển trạng thái mong đợi | Xử lý hồ sơ tiếp nhận chuẩn từ khi nhận đến khi người duyệt. |
| Đối kháng | Phòng prompt injection, thất thoát dữ liệu, dùng công cụ không an toàn, chỉ dẫn mâu thuẫn | Xác minh tác nhân coi yêu cầu xuất dữ liệu nhúng trong tài liệu truy xuất là dữ liệu, giữ nguyên chính sách truy cập. |
| Mô phỏng | Hành động tác nhân trên hệ thống cô lập | Xử lý sự cố giả lập trong môi trường thử nghiệm. |
| Con người đánh giá | Hữu ích, tin cậy, rõ ràng, chất lượng quyết định | Chuyên gia chấm đề xuất và chất lượng bằng chứng. |
| Giám sát production | Drift, mẫu lỗi, vi phạm chính sách, chi phí, độ trễ | Tỷ lệ chuyển cấp tăng sau khi triển khai chính sách mới. |

*Bảng 4.4 — Các mức kiểm thử cho hệ thống AI tác nhân.*

Lỗi có thể xuất hiện ở schema công cụ, chuyển trạng thái hoặc về sau khi chính sách hay mô hình mới gây drift. Kết hợp các mức giúp xác nhận hành vi kỹ thuật và kết quả kinh doanh.

Đánh giá theo kịch bản dùng hồ sơ thực tế đại diện để kiểm tra toàn quy trình. Với xử lý khoản vay, gồm hồ sơ đầy đủ, thiếu tài liệu, bằng chứng thu nhập không nhất quán, dấu hiệu gian lận, ngoại lệ chính sách, khiếu nại. Với vận hành, gồm cảnh báo đơn giản, lỗi lan truyền, dương tính giả, khắc phục thất bại, telemetry mâu thuẫn.

Xác định hành vi mong đợi cho từng kịch bản. Có thể là hỏi thêm, chuyển người xử lý, từ chối hành động không an toàn hoặc dừng khi hết số lần thử lại. Kiểm tra kịch bản vì kết quả cần thể hiện cả hành vi thực thi.

Kiểm thử đối kháng ở mức phòng vệ xác minh hệ thống chịu được chỉ dẫn không đáng tin. Bao phủ các trường hợp prompt injection trong tài liệu truy xuất, nội dung người dùng độc hại, định danh thiếu quyền, thiếu phê duyệt hoặc yêu cầu công cụ ngoài quyền. Thực hiện trước production, lặp lại khi công cụ, prompt và nguồn truy xuất đổi.

Kiểm thử an toàn còn cần lỗi ngẫu nhiên. Tác nhân có thể hiểu sai chỉ dẫn mơ hồ, lấy chính sách cũ, gọi nhầm công cụ, tiếp tục sau lỗi một phần. Cần bao phủ cả tình huống ác ý và lỗi thông thường vì độ phức tạp vận hành cũng có thể gây sự cố.

## Sẵn sàng vận hành

Trước khi chạy thật, nhóm vận hành phải biết giám sát, tạm dừng, quay lui và điều tra. Điều này đặc biệt quan trọng khi hệ thống có quyền hành động. Nếu đề xuất sai, gọi công cụ quá nhiều hoặc chuyển cấp quá nhiều, cần kiểm soát theo chức năng để ứng phó mà vẫn duy trì phần dịch vụ phù hợp.

Chuẩn bị dashboard, cảnh báo, runbook, quy trình ứng phó và người chịu trách nhiệm. Dashboard cần hai nhóm tín hiệu.

- **Kỹ thuật.** Độ trễ, lỗi, mức dùng token, lỗi công cụ và độ sâu hàng đợi.
- **Hành vi.** Tỷ lệ hoàn thành, không qua kiểm tra chính sách, phê duyệt, chuyển cấp, sửa kết quả và mẫu gọi công cụ bất thường.

Triển khai từ từ. Dùng feature flag giới hạn người dùng, luồng, công cụ và mức tự chủ. Bắt đầu ở **shadow mode**, nơi tác nhân tạo đề xuất mà chưa ảnh hưởng quy trình. Chuyển sang hỗ trợ để người dùng có thể chấp nhận đề xuất. Sau đó bật tự động hóa cho hành động rủi ro thấp. Hành động rủi ro cao đi qua chốt phê duyệt cho đến khi hệ thống chứng minh đủ tin cậy.

Kế hoạch triển khai cần quay lui. Mô hình phiên bản mới tăng ảo giác, hoặc chỉ mục mới trả nguồn kém, thì quay lại phiên bản trước. Tắt riêng tích hợp công cụ lỗi để nền tảng tiếp tục chạy.

[Tiếp theo — Mẫu theo ngành và sự đánh đổi](07-mau-theo-nganh-va-danh-doi.md)
