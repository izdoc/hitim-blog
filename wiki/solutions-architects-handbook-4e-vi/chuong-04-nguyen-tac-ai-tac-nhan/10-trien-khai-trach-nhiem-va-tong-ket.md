# Mô hình triển khai, trách nhiệm và tổng kết

[Nội dung chương](README.md) · Trang PDF gốc 208–213

## Mô hình triển khai cho hệ thống AI tác nhân

Hệ thống có thể chạy trên SaaS, đám mây riêng, kiến trúc lai, hạ tầng tại chỗ hoặc môi trường biên. Chọn theo độ nhạy dữ liệu, quy định, độ phức tạp tích hợp, độ trễ, chi phí và mức trưởng thành vận hành. Copilot năng suất có thể phù hợp SaaS. Quy trình tài chính chịu quản lý có thể cần kiểm soát riêng chặt hơn với dữ liệu, công cụ và hồ sơ kiểm toán.

Chọn trước khi thiết kế chi tiết vì mô hình triển khai ảnh hưởng tích hợp, định danh, log, mô hình AI, luồng dữ liệu và vận hành. Ví dụ, cách lai cho phép cổng mô hình chạy trên đám mây, còn truy xuất, truy cập công cụ và xử lý dữ liệu nhạy cảm ở trong mạng doanh nghiệp. Cách này kết hợp mô hình mạnh với việc giảm dữ liệu bị phơi bày không cần thiết.

### Nền tảng tác nhân dạng SaaS

Phù hợp khi cần áp dụng nhanh, giảm công vận hành và tập trung năng suất. Ví dụ gồm copilot nội bộ, trợ lý tri thức, hỗ trợ bán hàng, soạn phản hồi khách, quy trình rủi ro thấp. Nhà cung cấp đảm nhiệm nhiều phần vận hành nền tảng, nhóm tập trung tình huống nghiệp vụ, tích hợp, trải nghiệm và quản trị.

Trọng tâm là kiểm soát dữ liệu, tích hợp, bằng chứng kiểm toán. Hiểu dữ liệu xử lý ở đâu, cách lưu prompt và đầu ra, tích hợp định danh, quản trị quyền công cụ. Kiểm tra nền tảng có hỗ trợ xuất hồ sơ kiểm toán, kiểm soát chính sách, cấu hình mô hình và tích hợp an toàn hay không.

### Đám mây riêng của doanh nghiệp

Phù hợp khi cần kiểm soát chặt truy cập mạng, định danh, xử lý dữ liệu, vận hành. Có thể dùng cho workload chịu quản lý, tri thức nhạy cảm, vận hành nội bộ hoặc luồng cần ranh giới bảo mật chặt. Tổ chức có thêm quyền quyết định cách dịch vụ tác nhân kết nối mô hình, công cụ, dữ liệu và giám sát.

Trọng tâm là trách nhiệm vận hành. Tổ chức quản lý dịch vụ nền tảng, cổng mô hình, cổng công cụ, quan sát, thực thi chính sách và vòng đời. Mức kiểm soát cao hơn cần đội nền tảng đủ năng lực. Xác nhận khả năng vận hành tin cậy trước khi chọn.

### Kiến trúc lai

Phù hợp khi cần năng lực mô hình đám mây đồng thời cần dữ liệu hoặc hệ thống doanh nghiệp riêng. Suy luận có thể chạy qua dịch vụ đám mây, dữ liệu nhạy cảm giữ trong mạng doanh nghiệp hoặc nền tảng dữ liệu được kiểm soát. Cách này thường dùng khi muốn dịch vụ AI nâng cao mà chỉ chuyển phần dữ liệu cần thiết lên SaaS công cộng.

Trọng tâm là kết nối an toàn và giảm thiểu dữ liệu. Thiết kế đường mạng riêng, định danh mạnh, lọc truy xuất, bảo vệ prompt và truy cập zero-trust giữa đám mây và nội bộ. Chỉ gửi ngữ cảnh đủ dùng, lọc, che hoặc tóm tắt dữ liệu nhạy cảm khi cần.

### Triển khai tại chỗ hoặc theo yêu cầu chủ quyền dữ liệu

Phù hợp với yêu cầu nghiêm ngặt về quy định, chủ quyền quốc gia, hợp đồng hoặc nơi lưu dữ liệu. Có thể áp dụng khu vực công, quốc phòng, hạ tầng trọng yếu, y tế, tài chính hoặc khu vực cần dữ liệu nằm trong thẩm quyền pháp lý cụ thể. Tổ chức kiểm soát tối đa nơi lưu dữ liệu, mô hình, log và quy trình vận hành.

Trọng tâm là năng lực và chi phí. Lựa chọn mô hình có thể ít hơn, chi phí hạ tầng tăng, nhóm nội bộ cần kỹ năng cập nhật, giám sát, mở rộng, vá bảo mật. Đánh giá nhu cầu nghiệp vụ có cần mức kiểm soát đó và tổ chức có thể vận hành an toàn lâu dài hay không.

### Môi trường chạy tác nhân ở biên hoặc tại chỗ cục bộ

Dùng khi tác nhân cần chạy gần thiết bị, sàn nhà máy, chi nhánh, phương tiện hoặc hệ thống cục bộ. Phù hợp độ trễ thấp, môi trường mất kết nối, nhà máy, dịch vụ hiện trường, logistics hoặc kết nối đám mây không ổn định. Tác nhân hỗ trợ quyết định, hành động tại chỗ khi dịch vụ trung tâm chậm hoặc ngừng.

Trọng tâm là năng lực giới hạn và đồng bộ. Thiết bị biên có thể dùng mô hình nhỏ, ít năng lực tính toán, có ràng buộc bảo mật cục bộ và cập nhật chậm. Thiết kế phương án dự phòng, thực thi chính sách tại chỗ, định danh thiết bị an toàn, đồng bộ trung tâm và quan sát trong thời gian ngắt kết nối. Chọn triển khai biên khi phản hồi tại chỗ quan trọng hơn toàn bộ năng lực đám mây.

### Nền tảng tác nhân thuần cloud-native

Dùng dịch vụ đám mây được quản lý để xây và vận hành. Ví dụ trên AWS, Amazon Bedrock cung cấp mô hình nền tảng và năng lực tác nhân, kết hợp dịch vụ định danh, lưu trữ, cơ sở dữ liệu, xử lý sự kiện, giám sát và bảo mật. Phù hợp tổ chức đã dùng đám mây rộng và muốn tích hợp AI tác nhân với ứng dụng cloud-native, nền tảng dữ liệu, API và DevOps.

Trọng tâm là thiết kế đúng lớp điều khiển đám mây. Cần định tuyến mô hình, quản lý prompt và chính sách, kiểm soát công cụ, lọc truy xuất, quan sát, chi phí, kiểm toán. Dịch vụ được quản lý giảm công hạ tầng. Tổ chức vẫn chịu trách nhiệm thiết kế bảo mật, quản trị, quyền dữ liệu, ranh giới mạng và giám sát ngay từ đầu.

Mỗi mô hình cân bằng khác nhau giữa tốc độ, kiểm soát, chi phí, trách nhiệm vận hành và mức sẵn sàng tuân thủ. SaaS cho khởi đầu nhanh. Cloud-native linh hoạt với dịch vụ quản lý. Đám mây riêng, lai, chủ quyền, biên tăng kiểm soát cho workload nhạy cảm, chuyên biệt, cần thiết kế và vận hành trưởng thành hơn. Chọn theo tình huống nghiệp vụ, dữ liệu, tích hợp, quy định và năng lực vận hành an toàn của nhóm theo thời gian.

## Mô hình vận hành và trách nhiệm của các nhóm

Nhóm ứng dụng truyền thống có thể chưa được tổ chức để quản lý hành vi tự chủ, phiên bản prompt và chính sách, chất lượng truy xuất, định tuyến mô hình và quyền công cụ. Xác định trách nhiệm giữa kinh doanh, kiến trúc, kỹ thuật, bảo mật, rủi ro, tuân thủ, vận hành và chuyên gia nghiệp vụ.

| Vai trò | Trách nhiệm |
|---|---|
| Chủ sở hữu kinh doanh | Xác định mục tiêu quy trình, rủi ro chấp nhận, thước đo và người chịu trách nhiệm. |
| Kiến trúc sư giải pháp | Thiết kế loại kiến trúc, mẫu tích hợp, lớp điều khiển và yêu cầu phi chức năng. |
| Nhóm kỹ thuật | Xây môi trường chạy, dịch vụ, giao diện và pipeline triển khai. |
| Nhóm bảo mật | Rà định danh, quyền công cụ, luồng dữ liệu và chống prompt injection. |
| Nhóm rủi ro và tuân thủ | Định nghĩa yêu cầu kiểm toán, kiểm soát chính sách và quy trình rà. |
| Nhóm vận hành | Giám sát hành vi production và ứng phó sự cố. |

Hệ thống cần điều chỉnh, đánh giá, cập nhật chính sách và rà vận hành liên tục. Thiết kế quy trình quản lý phát hành, duyệt thay đổi, ứng phó sự cố và cải tiến như nền tảng doanh nghiệp khác. Mô hình vận hành rõ giúp thử nghiệm trở thành năng lực kinh doanh đáng tin.

Kết hợp chỉ số giá trị kinh doanh, chất lượng, rủi ro và mức sử dụng.

- **Kinh doanh.** Giảm thời gian chu kỳ, công việc tay, tăng thông lượng, xử lý sự cố hoặc phản hồi khách nhanh hơn.
- **Chất lượng.** Hoàn thành tác vụ, bám nguồn, tỷ lệ người duyệt, tỷ lệ qua bộ đánh giá và tỷ lệ sửa kết quả.
- **Rủi ro.** Vi phạm chính sách, lần yêu cầu công cụ ngoài quyền, sự kiện lộ dữ liệu, dấu hiệu drift và tần suất chuyển cấp.

Đánh giá tỷ lệ tự động hóa cùng chất lượng và kiểm soát. Tỷ lệ tự động hóa cao có thể gây hại nếu tự động hóa quyết định kém. Với quy trình chịu quản lý, kết quả tốt có thể là chuẩn bị bằng chứng nhanh, tăng năng suất người duyệt. Với vận hành, có thể là rút thời gian chẩn đoán và vẫn giữ phê duyệt khắc phục cho con người.

## Tổng kết

Chương này cho thấy trạng thái quy trình, bộ nhớ, công cụ, chính sách, đánh giá và quan sát kết hợp với năng lực suy luận để tạo hệ thống AI tác nhân dùng được trong doanh nghiệp. Kiến trúc tham chiếu tách lớp điều khiển, nơi quản trị mục tiêu và chính sách, khỏi lớp thực thi, nơi truy xuất và làm hành động được phép.

Kiến trúc phải khớp nhu cầu và rủi ro. Copilot hoặc tác nhân RAG có thể đủ cho tìm thông tin, chuẩn bị công việc. Quy trình thay đổi trạng thái nghiệp vụ có thể cần điều phối, lập kế hoạch tách thực thi hoặc con người duyệt. Chọn thiết kế đơn giản nhất đáp ứng quy trình, bảo mật và độ tin cậy.

Mục tiêu của kiến trúc sư là tự chủ có kiểm soát. Hệ thống có thể hành động thông minh, đồng thời quan sát, giải thích, bảo vệ và truy trách nhiệm được. Giá trị đến từ cách đưa năng lực mô hình vào kiến trúc doanh nghiệp có kỷ luật.

Chương 5 áp dụng nguyên tắc kiến trúc vào di chuyển lên đám mây và thiết kế đám mây lai.

[Trở về nội dung chương](README.md)
