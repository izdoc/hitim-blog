# AI tác nhân và vòng lặp hoạt động

[Nội dung chương](README.md) · Trang PDF gốc 100–103

## AI tác nhân là gì?

Hệ thống AI hiện đại đang phát triển từ tạo câu trả lời sang hỗ trợ hoàn thành mục tiêu. AI tác nhân đưa kiến trúc từ hỏi–đáp sang hệ thống có mục tiêu, công cụ, bộ nhớ, trạng thái quy trình, chính sách, phê duyệt và khả năng quan sát.

AI tác nhân là hệ thống AI hướng mục tiêu, có giới hạn, có thể lập kế hoạch và hành động trong ràng buộc xác định. Từ “có giới hạn” rất quan trọng. Trong doanh nghiệp, mức tự chủ luôn cần giới hạn bằng định danh, chính sách, quyền công cụ, cấp độ rủi ro, quy trình phê duyệt, giám sát.

Trong phần lớn hệ thống doanh nghiệp, tác nhân cập nhật ngữ cảnh, trạng thái tác vụ, bộ nhớ hoặc kế hoạch. Trọng số mô hình nền bên dưới thường giữ nguyên, trừ khi một quy trình huấn luyện hay tinh chỉnh riêng được phê duyệt.

Ví dụ, công ty bán lẻ dùng tác nhân để cải thiện hỗ trợ khách hàng. Tác nhân có thể theo dõi ticket, phân loại vấn đề, truy xuất lịch sử khách hàng, đề xuất hành động, chuyển ngoại lệ. Nó có thể tự động thực hiện tác vụ rủi ro thấp, còn hoàn tiền, gian lận hoặc ngoại lệ chính sách vẫn cần cấp giám sát phê duyệt.

Trong ví dụ khác, doanh nghiệp dùng AI tác nhân hỗ trợ nhân viên mới. Tác nhân thu thập thông tin thiếu, chuẩn bị yêu cầu cấp quyền, kích hoạt quy trình trang bị thiết bị và theo dõi hoàn tất. Kiến trúc vẫn cần phê duyệt, log kiểm toán và đường quay lui vì tác nhân tương tác hệ thống định danh, doanh nghiệp.

Hệ thống thường chạy theo vòng lặp. Nó quan sát trạng thái hiện tại, lên kế hoạch một bước, hành động qua công cụ hoặc quy trình đã phê duyệt, đánh giá kết quả, tiếp tục đến khi hoàn thành mục tiêu hoặc đạt điều kiện dừng.

Trong doanh nghiệp, hệ thống có ranh giới, bước phê duyệt, giám sát rõ ràng để AI hành động an toàn, phù hợp yêu cầu nghiệp vụ, bảo mật, tuân thủ. Con người tham gia các quyết định quan trọng.

Sơ đồ dưới giúp hình dung kiến trúc này.

![Hình 2.5 — Vòng lặp AI tác nhân](assets/hinh-2.5.png)

*Hình 2.5 — Vòng lặp AI tác nhân. Hình gốc từ sách. [Bản dịch chữ trong hình](CHU-TRONG-HINH.md).*

Sơ đồ thể hiện vòng lặp liên tục, tự điều chỉnh để hệ thống thực hiện vai trò tác nhân tự chủ nhằm đạt kết quả cụ thể. Các bước gồm những nội dung sau.

1. **Đặt mục tiêu.** Bắt đầu bằng mục tiêu cấp cao. Tác nhân nhận kết quả cần đạt, chẳng hạn “Tìm hiểu và đặt chuyến bay tốt nhất trong ngân sách của tôi”, thay vì cần từng chỉ dẫn chi tiết.
2. **Lập kế hoạch.** AI chia mục tiêu thành tác vụ nhỏ có logic, xác định công cụ cần dùng và thứ tự thực hiện.
3. **Hành động.** Tác nhân thực hiện kế hoạch, có thể duyệt web, dùng API, viết mã hoặc tương tác phần mềm khác.
4. **Quan sát.** Sau hành động, tác nhân kiểm tra kết quả, tìm lỗi, thu thập dữ liệu mới từ môi trường, đánh giá hành động có đưa nó gần mục tiêu hơn không.
5. **Học hoặc tinh chỉnh.** Dựa trên quan sát, tác nhân cập nhật kế hoạch, ngữ cảnh, bộ nhớ hoặc trạng thái tác vụ. Trong phần lớn hệ thống doanh nghiệp, bước này cập nhật quá trình làm việc, còn việc huấn luyện lại FM là quy trình riêng.

Hiểu đúng bản chất giúp bạn thiết kế tác nhân phù hợp. AI tác nhân là phong cách kiến trúc dành cho quy trình hướng mục tiêu, đòi hỏi kiểm soát chặt hành động, trạng thái và trách nhiệm giải trình.

Đến đây, bạn đã tìm hiểu GenAI, tác nhân AI và AI tác nhân. Các thuật ngữ phục vụ mục đích khác nhau trong thiết kế giải pháp. Phần tiếp theo so sánh để bạn chọn theo yêu cầu khách hàng, mức tự động hóa mong muốn và nhu cầu kiểm soát.

[Tiếp theo — Lựa chọn cách tiếp cận và so sánh](05-lua-chon-va-so-sanh.md)
