# AI hỗ trợ di chuyển và tối ưu ứng dụng

[Mục lục chương](README.md) · Trang PDF 261–264

## Dùng GenAI và AI tác nhân khi di chuyển

Chương trình có thể có hàng trăm ứng dụng, tài liệu thiếu, sơ đồ cũ, lịch sử thay đổi, runbook và log giám sát. AI có thể rút thông tin, chỉ ra khoảng trống và chuẩn bị câu hỏi cho chủ ứng dụng.

Trong khảo sát, xem cấu hình, mã, CMDB, metric và hồ sơ kiến trúc để gợi ý phụ thuộc, đánh dấu giao diện chưa biết và gom đợt. Ví dụ, danh mục sản phẩm, checkout, cổng thanh toán, tồn kho và cơ sở dữ liệu đơn hàng có quan hệ cần phân tích để biết thành phần nào phải chuyển cùng nhau, phần nào có thể hiện đại hóa riêng.

Trong lập kế hoạch, dùng GenAI soạn runbook, checklist cutover, ca kiểm thử và tóm tắt rủi ro. Tác nhân có thể gọi công cụ đã duyệt để lấy danh mục, phân tích mã, ánh xạ phụ thuộc, so cấu hình đích, kiểm tra chính sách và cập nhật trạng thái công việc. Ghi hành động và đặt chốt duyệt cho bước quan trọng.

Sách nêu AWS Transform với tác nhân chuyên biệt cho Windows, mainframe, VMware và mã tùy biến, hỗ trợ đánh giá, phân tích, ánh xạ phụ thuộc, tái cấu trúc, phân rã, xác minh và lên kế hoạch. Amazon Bedrock có thể dùng cho trợ lý phân tích tài liệu và tự động hóa có quản trị. Azure Migrate và Google Cloud Migration Center hỗ trợ các giai đoạn khảo sát và lập kế hoạch tương ứng.

Kiến trúc sư xác minh độ trễ, giấy phép, nơi lưu dữ liệu, tích hợp, bảo mật và vận hành khi AI đề xuất rehost. Kế hoạch cutover do AI soạn cần theo quy trình quản lý thay đổi, rollback và phê duyệt nghiệp vụ trước khi thực thi production.

## Tối ưu ứng dụng trên đám mây

| Khía cạnh | Trọng tâm |
|---|---|
| Hiệu năng | Đo hiệu quả theo tài nguyên tính toán, dữ liệu, lưu trữ, thời gian và dung lượng. Chương 9. |
| Bảo mật | Rà liên tục chính sách và quy trình để bảo vệ tài sản và dữ liệu. Chương 10. |
| Độ tin cậy | Thiết kế theo mục tiêu sẵn sàng, phục hồi, chịu tăng tải và gián đoạn. Chương 11. |
| Vận hành xuất sắc | Quan sát, cải thiện quy trình và năng lực vận hành để phục vụ nghiệp vụ. Chương 12. |
| Chi phí | Tối ưu sử dụng và kiểm soát chi phí khi nhu cầu thay đổi. Chương 13. |

Biết tài nguyên nào đang chạy và chi phí từng loại. Dùng báo cáo thanh toán chi tiết, cảnh báo và định cỡ theo dữ liệu. Tự co giãn để trả ít khi tải giảm. Thử so nhiều instance nhỏ với ít instance lớn dựa trên hiệu năng và chi phí.

Cache ảnh, JavaScript hoặc cả trang để cải thiện phản hồi. Thiết kế nhiều tầng và hướng dịch vụ để mở rộng độc lập. Với AI tác nhân, tách kế hoạch, thực thi, bộ nhớ, công cụ, chính sách, đánh giá và người duyệt để dễ bảo vệ, kiểm thử, theo dõi, cải tiến. Chương 6 và 8 trình bày các mẫu tương ứng.

Khi chuyển theo giai đoạn hoặc khi giấy phép, độ phức tạp buộc phần ứng dụng ở lại, thiết kế kết nối lai để các thành phần trao đổi an toàn.

[Tiếp theo — Đám mây lai và đa đám mây](07-dam-may-lai-va-da-dam-may.md)
