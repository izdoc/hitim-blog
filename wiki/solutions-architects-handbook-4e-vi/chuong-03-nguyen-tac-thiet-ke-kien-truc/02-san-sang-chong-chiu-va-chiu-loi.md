# Kiến trúc sẵn sàng cao, chống chịu và chịu lỗi

[Nội dung chương](README.md) · Trang PDF gốc 122–129

## Xây dựng kiến trúc sẵn sàng cao và chống chịu

Thiết kế này giúp hệ thống chịu được lỗi thành phần riêng lẻ, duy trì chức năng tổng thể.

### Kiến trúc sẵn sàng cao

Ngừng dịch vụ có thể gây mất doanh thu, giảm niềm tin, nên tính sẵn sàng cao là ưu tiên chính của kiến trúc giải pháp. Nguyên tắc hữu ích là thiết kế có tính đến lỗi để lỗi riêng lẻ được xử lý trước khi gây gián đoạn dịch vụ.

Yêu cầu sẵn sàng thay đổi theo bối cảnh kinh doanh. Thương mại điện tử, ngân hàng số, SaaS, mạng xã hội thường cần hoạt động gần liên tục vì người dùng mong đợi truy cập mọi lúc. Cổng nhân sự, intranet nội bộ có thể chấp nhận ngừng trong khoảng bảo trì. Mức sẵn sàng cao hơn kéo theo phức tạp, chi phí tăng. Kiến trúc sư cần gắn mục tiêu với tác động kinh doanh, chọn mức bảo đảm phù hợp.

Để đạt sẵn sàng cao, phân tải qua các vị trí vật lý hoặc logic được cô lập như nhiều Availability Zone, trung tâm dữ liệu, khu vực địa lý. Khi một nơi ngừng, có thể định tuyến đến bản sao khỏe ở nơi khác. Tính sẵn sàng gắn với tự phục hồi. Máy lỗi cần tự khởi động lại hoặc được thay thế để giảm gián đoạn người dùng.

Với cloud-native, AI tác nhân, cần dự phòng cả endpoint mô hình, kho bộ nhớ và tích hợp công cụ. Khi endpoint AI ngừng hoặc bị giới hạn tốc độ, hệ thống chuyển yêu cầu sang endpoint khác hoặc cấu hình dự phòng. Sẵn sàng cao bao gồm duy trì các quy trình thông minh liên tục.

### Kiến trúc chống chịu

Kiến trúc chống chịu giúp ứng dụng tiếp tục phục vụ trong quá trình phục hồi. Tính chống chịu tập trung vào cách hệ thống hấp thụ gián đoạn và khôi phục bình thường nhanh, có kiểm soát; tính sẵn sàng cao tập trung giảm thời gian ngừng.

Lỗi là điều khó tránh. Hệ thống có thể gặp tăng tải đột ngột, tấn công, lỗi phụ thuộc, phần cứng, phần mềm. Kiến trúc dự liệu các tình huống, có cơ chế phát hiện, cô lập, khôi phục để hạn chế ảnh hưởng rộng. Cần áp dụng xuyên suốt hạ tầng, dịch vụ ứng dụng, cơ sở dữ liệu, mạng, kiểm soát bảo mật.

Hệ thống thực sự chống chịu có thể thất bại an toàn, khôi phục trong khoảng chấp nhận theo kỳ vọng kinh doanh. Kiến trúc sư phải xác định mục tiêu khôi phục rõ, thiết kế để đạt được. Hai nguyên tắc cần tập trung gồm những nội dung sau.

- Xác định, triển khai dự phòng ở mọi điểm lỗi đơn.
- Quyết định khi nào sửa, khi nào thay thế thành phần. Trong môi trường hiện đại, thay máy lỗi bằng máy tạo từ image đáng tin thường nhanh, an toàn hơn xử lý thủ công.

Thay thế tự động giúp cloud-native khôi phục nhanh. Với AI tác nhân, tính chống chịu mở rộng sang quy trình suy luận. Khi gọi mô hình lỗi, công cụ ngừng hoặc vòng lặp tiêu thụ quá nhiều tài nguyên, hệ thống cần thử lại an toàn, áp dụng dự phòng hoặc chuyển cho người giám sát. Mục tiêu là duy trì hoạt động kinh doanh khi chịu áp lực.

### Xây dựng dự phòng

Dự phòng là phần thiết yếu của hệ thống chống chịu. Chiến lược nhiều lớp có thể trải từ cụm máy ở các rack khác nhau trong một trung tâm dữ liệu, sang nhiều trung tâm trong cùng vùng, rồi nhiều vùng địa lý. Phân bố này bảo vệ trước thảm họa cục bộ, cấp vùng và giảm độ trễ cho người dùng toàn cầu.

Cân bằng tải thông minh, quản lý lưu lượng toàn cầu như định tuyến DNS kèm kiểm tra sức khỏe giúp phục vụ từ vị trí tối ưu. Cơ sở dữ liệu dùng sao chép, tự chuyển đổi dự phòng để duy trì sẵn sàng, toàn vẹn. Nếu máy chủ ở nhiều vị trí vật lý, DNS có thể định tuyến bước đầu trước bộ cân bằng tải. Nhờ đó, ứng dụng vẫn chạy khi cả vùng gặp lỗi.

![Hình 3.5 — Tăng khả năng chống chịu bằng DNS](assets/hinh-3.5.jpg)

*Hình 3.5 — Tăng khả năng chống chịu của kiến trúc ứng dụng bằng DNS. [Bản dịch nhãn hình](CHU-TRONG-HINH.md).*

Cần áp dụng chống chịu ở mọi lớp quan trọng ảnh hưởng tính sẵn sàng. Ngoài DNS định tuyến giữa các vị trí, cần các cách làm sau để tạo môi trường dự phòng.

- Dùng CDN phân phối, cache video, ảnh, trang tĩnh gần người dùng để ứng dụng tiếp tục sẵn sàng.
- Khi lưu lượng đến một vùng, cân bằng tải phân phối đến nhóm máy để tiếp tục chạy khi một vị trí trong vùng lỗi.
- Dùng autoscaling thêm, bớt máy theo nhu cầu để giảm tác động của lỗi từng máy.
- Tạo cơ sở dữ liệu standby để ứng dụng vẫn sẵn sàng khi cơ sở dữ liệu gặp lỗi.

Trong AI tác nhân, dự phòng có thể gồm nhiều endpoint mô hình, kho bộ nhớ sao chép, tích hợp công cụ thay thế, bộ điều phối quy trình phân tán. Endpoint chính bị giới hạn tốc độ hoặc ngừng thì tự chuyển endpoint phụ. Công cụ lỗi thì tác nhân thử lại an toàn hoặc chuyển sang cơ chế dự phòng.

Kiến trúc sư phải chủ động thiết kế dự phòng ở từng lớp quan trọng. Khả năng chống chịu xuất hiện khi hạ tầng, dịch vụ, dữ liệu và quy trình thông minh cùng được bảo vệ trước điểm lỗi đơn.

### Xử lý lỗi thành phần

Thành phần riêng lẻ vẫn có thể lỗi dù đã có dự phòng. Mục tiêu là phát hiện nhanh, cô lập, hạn chế tác động toàn hệ thống. Cần phương án dự phòng để khôi phục và giữ tính chống chịu.

Bộ cân bằng tải, cơ chế định tuyến DNS kiểm tra sức khỏe, chỉ đưa lưu lượng tới máy ứng dụng khỏe. Bạn có thể kiểm tra nông để theo dõi lỗi ở máy cục bộ, hoặc kiểm tra sâu gồm cả phụ thuộc. Kiểm tra sâu mất thời gian, tài nguyên nhiều hơn. Chương 11 trình bày thêm về kiến trúc chống chịu.

Ở lớp ứng dụng, cần tránh lỗi dây chuyền khi một thành phần kéo theo toàn hệ thống. Các cơ chế gồm những nội dung sau.

- **Timeout.** Đặt thời gian tối đa cho thao tác, yêu cầu để tránh chờ vô hạn, cạn tài nguyên.
- **Từ chối lưu lượng.** Khi quá tải, chủ động từ chối yêu cầu mới để giữ ổn định các xử lý đang diễn ra.
- **Thao tác idempotent.** Cho phép lặp lại thao tác an toàn, tránh hành động trùng hoặc dữ liệu thiếu nhất quán khi khôi phục từ lỗi giữa chừng.
- **Circuit breaker.** Phát hiện mẫu lỗi, mở mạch để dừng gọi dịch vụ đang hỏng, tạo thời gian phục hồi, ngăn lan sang phần khác.

Những cơ chế tạo ranh giới bảo vệ, hạn chế lỗi cục bộ biến thành gián đoạn toàn hệ thống.

Với AI tác nhân, lỗi còn xuất hiện ở endpoint mô hình, truy xuất bộ nhớ, vòng suy luận, tích hợp công cụ ngoài. Ví dụ, tác nhân gọi lại API lỗi liên tục có thể cạn tài nguyên, mất ổn định. Cần chính sách thử lại có kiểm soát, giới hạn thời gian thực thi, chiến lược dự phòng và ngưỡng tin cậy. Quy trình AI phải có giới hạn, quan sát được để duy trì ổn định.

Các chiến lược giúp hấp thụ lỗi và giữ chức năng cốt lõi. Tính sẵn sàng giữ hệ thống truy cập được. Tính chống chịu giúp khôi phục có kiểm soát. Khả năng chịu lỗi giúp tiếp tục hoạt động đúng khi một phần suy giảm. Phần tiếp theo đi sâu khả năng chịu lỗi.

## Thiết kế kiến trúc chịu lỗi

Tính sẵn sàng cao giữ ứng dụng truy cập được khi lỗi, nhưng hệ thống vẫn có thể hoạt động với năng lực suy giảm.

Ví dụ, ứng dụng cần bốn máy chủ để xử lý tải. Bạn đặt hai máy ở mỗi trung tâm trong hai trung tâm dữ liệu cô lập vật lý. Khi một trung tâm ngừng, lưu lượng chuyển sang trung tâm còn lại. Ứng dụng vẫn truy cập được, nhưng chỉ còn hai máy, tức 50% năng lực ban đầu. Người dùng có thể thấy phản hồi chậm hoặc chức năng hạn chế. Hệ thống duy trì sẵn sàng cao, còn khả năng chịu lỗi mới ở mức một phần.

Hình 3.6 cho thấy để chịu lỗi hoàn toàn hoặc gần hoàn toàn, cần đủ năng lực dự phòng để vị trí, zone còn lại gánh tải khi vị trí khác lỗi. Đây là quyết định kinh doanh vì chi phí có thể cao.

![Hình 3.6 — Kiến trúc chịu lỗi](assets/hinh-3.6.jpg)

*Hình 3.6 — Kiến trúc chịu lỗi. [Bản dịch nhãn hình](CHU-TRONG-HINH.md).*

Triển khai hai đơn vị ở mỗi nơi có tổng bốn đơn vị khi bình thường. Một nơi lỗi thì còn hai, đủ phục vụ 50% tải đỉnh giả định. Triển khai bốn đơn vị ở mỗi nơi sẽ còn bốn sau lỗi, đủ toàn bộ tải. Cả hai thiết kế đều mất một nửa năng lực tính toán đã lắp đặt.

Chịu lỗi nghĩa là giữ năng lực, hiệu năng trong khi lỗi xảy ra. Cần cấp đủ dự phòng để chịu mất một zone hoặc vị trí, duy trì hiệu năng. Điều này thường đòi hỏi gấp đôi năng lực cần thiết ở các môi trường cô lập. Nếu tải ổn định cần bốn máy, mỗi vị trí phải độc lập gánh toàn bộ tải.

Dự phòng đầy đủ tăng chi phí hạ tầng, độ phức tạp vận hành, mức sử dụng tài nguyên. Cần đánh giá công việc cần chịu lỗi hoàn toàn hay sẵn sàng cao với suy giảm có kiểm soát đã đủ. Quyết định phụ thuộc mức quan trọng nghiệp vụ, RTO, RPO, cam kết **SLO — Service-Level Objective**, tác động người dùng, ngân sách.

| Khái niệm | Câu hỏi chính | Tác động nghiệp vụ, kiến trúc |
|---|---|---|
| Sẵn sàng cao | Người dùng truy cập dịch vụ được không? | Tăng uptime, hỗ trợ SLO bằng dự phòng và failover. |
| Chống chịu | Hệ thống khôi phục có kiểm soát được không? | Giảm tác động bằng thử lại, cô lập, suy giảm có kiểm soát, đường khôi phục. |
| Dự phòng | Có thành phần, đường đi bổ sung không? | Thêm năng lực thay thế, tăng chi phí, phức tạp vận hành. |
| Chịu lỗi | Dịch vụ tiếp tục khi lỗi được không? | Giữ chức năng hoặc năng lực khi mất thành phần, thường tốn hơn. |
| Khôi phục sau thảm họa | Doanh nghiệp khôi phục từ gián đoạn lớn được không? | Dùng RTO, RPO để chọn backup, pilot light, warm standby, nhiều địa điểm. |

*Bảng 3.2 — Các khái niệm và chiến lược về độ tin cậy.*

Với AI, AI tác nhân, chịu lỗi còn áp dụng cho năng lực mô hình, quy trình suy luận. Một endpoint suy luận lỗi thì các endpoint còn lại phải gánh toàn bộ tải, giữ độ trễ trong ngưỡng. Thành phần lập kế hoạch, điều phối lỗi thì máy thay thế duy trì suy luận, tương tác người dùng. Mục tiêu còn bao gồm hiệu năng xử lý thông minh ổn định trong điều kiện lỗi.

Khi thiết kế, cần hiểu rõ ba thuộc tính. Sẵn sàng giúp truy cập được, chống chịu hỗ trợ khôi phục, chịu lỗi giữ hiệu năng khi có lỗi. Với nền tảng đó, chúng ta chuyển sang các nội dung tiếp theo.

[Tiếp theo — Duy trì kinh doanh và hiệu năng](03-duy-tri-kinh-doanh-va-hieu-nang.md)
