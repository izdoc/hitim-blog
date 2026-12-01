# Duy trì hoạt động kinh doanh và thiết kế hiệu năng

[Nội dung chương](README.md) · Trang PDF gốc 129–133

## Lập kế hoạch duy trì hoạt động kinh doanh

Có thể cả vùng đặt trung tâm dữ liệu ngừng vì mất điện diện rộng, động đất, lũ lụt hoặc tấn công mạng. Hoạt động kinh doanh toàn cầu vẫn cần tiếp tục. Kế hoạch khôi phục sau thảm họa chuẩn bị đủ tài nguyên CNTT ở vùng hoàn toàn khác, có thể khác châu lục, quốc gia, để nhanh chóng hoạt động lại hoặc duy trì liên tục.

Kiến trúc sư phải hiểu RTO, RPO của tổ chức. **RTO** đo thời gian ngừng chấp nhận được trước khi tác động đáng kể. **RPO** chỉ mức mất dữ liệu có thể chấp nhận. Giảm hai chỉ số làm tăng chi phí, nên phải xác định công việc có tối quan trọng, cần thời gian khôi phục rất ngắn hay không. Ứng dụng giao dịch cổ phiếu cần bảo toàn dữ liệu giao dịch, ứng dụng tín hiệu đường sắt có yêu cầu sẵn sàng gắn với an toàn.

Hình 3.7 minh họa khôi phục nhiều địa điểm theo mô hình lai. Trung tâm chính tại chỗ ở Ireland, trung tâm dự phòng ở AWS US East, Bắc Virginia. Khi nơi chính lỗi, doanh nghiệp tiếp tục vận hành. Mô hình nhiều địa điểm có thể giảm RTO, RPO; mục tiêu thực tế đạt được phụ thuộc thiết kế sao chép, failover.

![Hình 3.7 — Kiến trúc khôi phục nhiều địa điểm theo mô hình lai](assets/hinh-3.7.jpg)

*Hình 3.7 — Kiến trúc khôi phục sau thảm họa nhiều địa điểm theo mô hình lai. [Bản dịch nhãn hình](CHU-TRONG-HINH.md).*

Các phương án phổ biến được trình bày thêm ở Chương 11 gồm những nội dung sau.

- **Backup and restore — Sao lưu và khôi phục.** Chi phí thấp nhất, RTO và RPO lớn nhất. Lưu image máy chủ, snapshot cơ sở dữ liệu ở nơi dự phòng. Khi thảm họa, nhóm khôi phục từ bản sao lưu.
- **Pilot light.** Lưu image dưới dạng sao lưu, duy trì máy cơ sở dữ liệu nhỏ tại nơi dự phòng, đồng bộ liên tục từ nơi chính. Dịch vụ quan trọng như Active Directory có thể chạy trên máy nhỏ. Khi thảm họa, khởi tạo máy từ image, tăng quy mô cơ sở dữ liệu. Chi phí cao hơn backup/restore, RTO và RPO thấp hơn. Bản gốc đoạn này viết “Pilot lite”.
- **Warm standby — Dự phòng sẵn sàng ở quy mô nhỏ.** Các máy ứng dụng, cơ sở dữ liệu ở nơi dự phòng chạy năng lực thấp, tiếp tục đồng bộ từ nơi chính. Khi thảm họa, tăng quy mô các máy, cơ sở dữ liệu. Chi phí cao hơn pilot light, RTO và RPO thấp hơn.
- **Multisite — Nhiều địa điểm.** Chi phí cao nhất, hướng tới RTO và RPO gần bằng không. Nơi dự phòng có bản sao cùng năng lực với nơi chính, chủ động phục vụ người dùng. Khi thảm họa, toàn bộ lưu lượng chuyển sang vị trí khác.

Với AI, AI tác nhân, cần duy trì cả endpoint mô hình, kho bộ nhớ, cơ sở dữ liệu vector và điều phối. Vùng AI chính lỗi thì suy luận cần tiếp tục ở vùng khác, giữ ngữ cảnh hội thoại, trạng thái quy trình. Sao chép dữ liệu, đồng bộ trạng thái, logic dự phòng là thiết yếu.

Duy trì hoạt động là chiến lược tồn tại của doanh nghiệp. Kiến trúc sư gắn khả năng khôi phục kỹ thuật với mức chấp nhận tác động, khẩu vị rủi ro. Tổ chức thường chọn phương án rẻ hơn, nhưng cần kiểm thử thường xuyên để đảm bảo failover thực sự hoạt động. Nhóm nên đưa kiểm tra vận hành xuất sắc thành hoạt động thường kỳ. Duy trì kinh doanh cần quy trình khôi phục đã kiểm chứng, bên cạnh tài nguyên dự phòng. Tiếp theo là tác động của yêu cầu hiệu năng đến thiết kế.

## Thiết kế cho hiệu năng

Người dùng mong ứng dụng phản hồi tức thì. Chậm một chút cũng có thể giảm tương tác, tỷ lệ chuyển đổi, doanh thu. Hiệu năng cao đem lại trải nghiệm tốt, tăng giữ chân khách hàng, lợi thế cạnh tranh, nên là nhu cầu kinh doanh thiết yếu.

Cần xem hiệu năng ở mọi lớp. Kết quả đến từ quyết định phối hợp về tính toán, lưu trữ, mạng, logic ứng dụng, quản lý dữ liệu. Giám sát, tối ưu liên tục cũng quan trọng. Nhóm DevOps cần quan sát độ trễ, thông lượng, mức đồng thời, mức dùng tài nguyên để chủ động cải thiện.

Ứng dụng hiệu năng cao còn xử lý sự chậm do yếu tố ngoài như internet yếu. Ví dụ, blog tải trong 500 mili giây khi mạng tốt. Khi mạng chậm, có thể tải chữ trước để người dùng đọc trong lúc ảnh, video tiếp tục tải.

Lý tưởng là cơ chế tự mở rộng xử lý thêm yêu cầu ngay khi tải tăng và giữ nguyên hiệu năng. Thực tế, độ trễ có thể tăng ngắn hạn trong lúc mở rộng. Cần kiểm thử bằng cách tăng tải, đánh giá mức đồng thời và trải nghiệm mong muốn trong điều kiện thực.

Chọn loại máy phù hợp tải, đủ bộ nhớ, tính toán. Thiếu bộ nhớ làm chậm, có thể gây lỗi máy. Cũng cần chọn **IOPS — Input/Output Operations Per Second** phù hợp lưu trữ. Ứng dụng ghi nhiều có thể cần IOPS cao để giảm độ trễ, tăng tốc ghi đĩa.

> **Ghi chú trong sách.** IOPS đo tốc độ thực hiện thao tác đọc, ghi của thiết bị lưu trữ như ổ cứng, SSD, mạng lưu trữ SAN.

Cache vẫn là kỹ thuật hiệu quả. Lưu dữ liệu thường dùng gần người dùng hoặc trong bộ nhớ giúp giảm thời gian phản hồi, tải backend. Có thể cache ở nhiều lớp.

- Trình duyệt cache tài nguyên tĩnh thường truy cập.
- DNS cache để phân giải tên miền nhanh.
- CDN cache nội dung tĩnh gần vị trí người dùng.
- Cache trong bộ nhớ ở tầng ứng dụng.
- Cache phân tán bằng Redis, memcached.
- Cache truy vấn cơ sở dữ liệu cho thao tác đọc lặp lại.

Quản lý cache quan trọng tương đương. Hết hạn cache giúp làm mới dữ liệu cũ; eviction loại mục ít dùng để giải phóng chỗ. Chính sách chưa đúng gây dữ liệu cũ, áp lực bộ nhớ, giảm hiệu năng.

Với AI, AI tác nhân, độ trễ suy luận, tốc độ truy xuất vector, thời gian công cụ, hiệu quả vòng suy luận ảnh hưởng trực tiếp trải nghiệm. Tác nhân trả lời lâu do mô hình chậm hoặc thử lại nhiều làm giảm cảm nhận thông minh dù hệ thống vẫn sẵn sàng. Cần thiết kế cả hiệu quả hạ tầng lẫn quy trình xử lý thông minh phản hồi tốt.

Hiệu năng gắn với giá trị kinh doanh. Hệ thống thiết kế tốt giữ phản hồi khi mở rộng, bảo vệ trải nghiệm lúc tải tăng đột biến, hỗ trợ tăng trưởng lâu dài. Chương 9 đi sâu kỹ thuật, chiến lược tối ưu hiệu năng.

[Tiếp theo — Bất biến, liên kết lỏng và dịch vụ](04-bat-bien-lien-ket-long-va-dich-vu.md)
