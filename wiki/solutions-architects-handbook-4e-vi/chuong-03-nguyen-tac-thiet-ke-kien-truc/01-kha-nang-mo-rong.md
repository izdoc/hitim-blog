# Nền tảng thiết kế và khả năng mở rộng

[Nội dung chương](README.md) · Trang PDF gốc 111–122

## Mở đầu

Chương này tập trung vào những nguyên tắc thiết kế quan trọng, có tính phổ quát nhất của kiến trúc giải pháp. Chúng áp dụng cho ứng dụng cloud-native, nền tảng doanh nghiệp phân tán và hệ thống AI tác nhân. Bên cạnh những thuộc tính kiến trúc cốt lõi, từng ngành, môi trường pháp lý, quy mô sản phẩm và mức phức tạp nghiệp vụ có thể đặt ra yêu cầu bổ sung. Khi phát triển trên con đường kiến trúc sư giải pháp, bạn sẽ thấy những nguyên tắc này tạo nền tảng cho mọi hệ thống thành công. Các chương sau trình bày cách áp dụng vào mẫu thiết kế, kiến trúc đám mây, AI và nền tảng doanh nghiệp quy mô lớn. Nắm vững nguyên tắc là bước đi trước khi vận dụng mẫu thiết kế.

Thuộc tính kiến trúc mô tả chất lượng hệ thống phải đạt, như khả năng mở rộng, tính sẵn sàng, hiệu năng, bảo mật, tính dễ sử dụng, khả năng chuyển đổi môi trường và vận hành. Nguyên tắc kiến trúc là quy tắc thiết kế giúp đạt những thuộc tính đó, như liên kết lỏng, phi trạng thái, tự động hóa, phòng thủ nhiều lớp, thiết kế chịu lỗi. Chương này kết nối từng thuộc tính với nguyên tắc thực tế để thiết kế.

Các chủ đề gồm những nội dung sau.

- Thiết kế kiến trúc có thể mở rộng.
- Xây dựng kiến trúc sẵn sàng cao, có khả năng chống chịu.
- Thiết kế kiến trúc chịu lỗi.
- Lập kế hoạch duy trì hoạt động kinh doanh.
- Thiết kế cho hiệu năng.
- Xây dựng kiến trúc bất biến.
- Tư duy liên kết lỏng.
- Tư duy theo dịch vụ.
- Thiết kế dựa trên dữ liệu.
- Áp dụng bảo mật ở mọi nơi.
- Xây dựng ứng dụng dễ dùng, dễ tiếp cận.
- Thiết kế đáp ứng tương lai, mở rộng và tái sử dụng được.
- Đảm bảo khả năng tương tác, chuyển đổi môi trường.
- Tự động hóa xuyên suốt.
- Thiết kế để vận hành.
- Vượt qua các ràng buộc kiến trúc.

Chương tạo nền tảng cho các phần sau. Khi hiểu nguyên tắc, bạn có thể tự tin áp dụng trên nền tảng đám mây, microservice, hệ thống phân tán và kiến trúc AI tác nhân.

> **Ghi chú trong sách — Tải bản PDF.** Khi mua sách, bạn nhận bản PDF không DRM, bộ mã và các quyền lợi riêng. Hãy làm theo phần “Quyền lợi miễn phí đi kèm sách” trong Lời nói đầu để mở đầy đủ.

## Thiết kế kiến trúc có khả năng mở rộng

Khả năng mở rộng là thuộc tính quan trọng của kiến trúc thành công. Khi doanh nghiệp phát triển, lưu lượng người dùng, lượng dữ liệu và số tích hợp tăng, tương tác hệ thống phức tạp hơn. Kiến trúc có thể mở rộng giúp xử lý khối lượng công việc tăng, giữ hiệu năng và trải nghiệm người dùng. Thuộc tính này áp dụng cho tầng web, dịch vụ ứng dụng, cơ sở dữ liệu, lưu trữ và mạng.

Hệ thống hiện đại còn cần **elasticity**, khả năng co giãn. Kiến trúc tự tăng năng lực vào cao điểm, tự giảm khi nhu cầu hạ xuống để cân bằng hiệu năng với chi phí. Điều này áp dụng cả ứng dụng web truyền thống lẫn AI, AI tác nhân, nơi tải tăng có thể đến từ yêu cầu suy luận, thực thi công cụ hoặc truy xuất bộ nhớ. Kiến trúc sư cần thiết kế hệ thống tăng trưởng thuận lợi, phản hồi tốt dưới tải và tránh cấp thừa gây lãng phí.

Có hai hình thức mở rộng truyền thống.

### Mở rộng ngang

Nhóm thêm máy chủ để xử lý tải tăng như Hình 3.1. Cách này ngày càng phổ biến khi tài nguyên tính toán phổ thông có chi phí dễ tiếp cận hơn.

![Hình 3.1 — Mở rộng ngang](assets/hinh-3.1.jpg)

*Hình 3.1 — Mở rộng ngang. [Bản dịch nhãn hình](CHU-TRONG-HINH.md).*

Ví dụ, ứng dụng xử lý 1.000 yêu cầu mỗi giây bằng hai máy chủ. Khi lưu lượng lên 2.000 yêu cầu mỗi giây, bạn có thể muốn tăng số máy chủ lên bốn.

### Mở rộng dọc

Nhóm bổ sung năng lực tính toán, bộ nhớ hoặc lưu trữ cho máy chủ hiện có. Hình 3.2 minh họa việc dùng máy chủ lớn hơn.

![Hình 3.2 — Mở rộng dọc](assets/hinh-3.2.jpg)

*Hình 3.2 — Mở rộng dọc. [Bản dịch nhãn hình](CHU-TRONG-HINH.md).*

Mở rộng dọc có thể giảm hiệu quả chi phí khi phần cứng có năng lực tính toán, bộ nhớ cao hơn. Mỗi máy chủ có giới hạn, nên cần xác định ngưỡng phù hợp cho cách mở rộng này.

Cơ sở dữ liệu thường mở rộng dọc. Khi dữ liệu lớn hơn, kiến trúc sư có thể cần bản sao phục vụ đọc, cache, phân vùng hoặc sharding để vượt năng lực một nút.

Trong kiến trúc hiện đại, đặc biệt với AI, mở rộng ngang thường được ưu tiên vì dịch vụ suy luận, API, tầng thực thi công cụ có thể tận dụng xử lý phân tán.

### Mở rộng dự báo và mở rộng phản ứng

Bạn có thể mở rộng theo dự báo khi hiểu khối lượng công việc, hoặc phản ứng khi có tải tăng đột biến hay mức tải chưa từng xử lý.

**Predictive scaling**, mở rộng dự báo, quản lý tải dựa trên mẫu lưu lượng có thể dự đoán, chẳng hạn website thương mại điện tử. Tổ chức phân tích dữ liệu lịch sử để dự báo xu hướng và điều chỉnh tài nguyên.

Ví dụ, lưu lượng thay đổi theo ngày trong tuần, thời điểm trong ngày hoặc dịp mua sắm. Chiến lược có thể chủ động điều chỉnh để đón tải tăng. Cách làm vừa tối ưu tài nguyên, vừa giảm độ trễ, tránh ngừng dịch vụ, đặc biệt khi tải tăng nhanh hơn tốc độ cấp tài nguyên.

**Reactive scaling**, mở rộng phản ứng, xử lý tăng tải ngoài dự kiến, có thể cao hơn bình thường rất nhiều như đợt flash sale. Cần hiểu mẫu truy cập từng trang và đường đi người dùng để xử lý hiệu quả. Xác định trang có thể cache, truy vấn thiên về đọc giúp giảm tải tầng web, dùng mạng phân phối nội dung cho tài nguyên tĩnh.

Kết hợp hai cách giúp ứng dụng chống chịu, phản hồi tốt khi lưu lượng biến động. Ví dụ, nhóm Auto Scaling trong hình có tối đa sáu, tối thiểu ba máy chủ. Bình thường ba máy chủ xử lý công việc, khi tải tăng có thể lên sáu. Số máy thay đổi theo chính sách. Bạn có thể thêm một máy khi CPU trung bình của nhóm vượt 60%, nhưng giới hạn tổng số ở sáu.

![Hình 3.3 — Tự động co giãn máy chủ](assets/hinh-3.3.jpg)

*Hình 3.3 — Tự động co giãn máy chủ. [Bản dịch nhãn hình](CHU-TRONG-HINH.md).*

Cả hai cách đều cần giám sát ứng dụng, thu thập dữ liệu để lên kế hoạch thay đổi năng lực.

Với AI, AI tác nhân, mở rộng phản ứng đặc biệt quan trọng vì tải suy luận, gọi mô hình, gọi công cụ có thể biến động theo hành vi người dùng. Cần xác định giới hạn an toàn, gồm năng lực tối thiểu, tối đa, để kiểm soát chi phí và duy trì phản hồi.

## Mở rộng nội dung tĩnh

Ảnh, video giúp thu hút người dùng, nhưng quản lý chưa tốt có thể làm chậm ứng dụng đáng kể. Cần mở rộng, phân phối nội dung tĩnh hiệu quả để giữ tốc độ, trải nghiệm tối ưu.

Website thương mại điện tử thường có nhiều ảnh cho mỗi sản phẩm, có thể thêm video mô tả chất liệu, trình diễn. Nội dung tĩnh lớn và tải thiên về đọc vì người dùng thường duyệt sản phẩm. Họ cũng có thể tải ảnh, video đánh giá.

Lưu nội dung tĩnh trên máy chủ web chiếm nhiều dung lượng. Khi danh mục tăng, khả năng mở rộng lưu trữ trở thành vấn đề. Tệp lớn còn làm tăng thời gian tải phía người dùng. Tầng web cần sử dụng **CDN — Content Delivery Network**, mạng phân phối nội dung, để cache gần người dùng, giảm độ trễ, tăng tốc tải. Mở rộng phù hợp giúp ứng dụng giữ tốc độ, phản hồi tốt khi lưu lượng tăng.

Nhà cung cấp CDN và dịch vụ CDN đám mây vận hành các điểm phân phối để cache gần người dùng.

Dùng CDN và object storage khi nội dung được đọc nhiều, thay đổi ít hơn dữ liệu giao dịch, cần phân phối toàn cầu hoặc mở rộng độc lập với máy chủ ứng dụng. Với phản hồi cá nhân hóa cao hoặc nhạy cảm, cần thiết kế kỹ khóa cache, mã hóa, phân quyền, vô hiệu hóa cache trước khi áp dụng. Chương 9 trình bày sâu về tối ưu hiệu năng.

Trong hệ thống lớn như thương mại điện tử, streaming, SaaS, mở rộng riêng nội dung tĩnh giúp duy trì phản hồi ở cao điểm. Ứng dụng AI cũng có dashboard, đầu ra trực quan, tệp media được tạo, báo cáo có thể phân phối bằng cơ chế nội dung tĩnh tối ưu. Tách nội dung tĩnh khỏi máy chủ ứng dụng giúp kiến trúc mở rộng, chống chịu và hiệu quả chi phí hơn.

## Quản lý phiên khi mở rộng máy chủ ứng dụng

Tầng ứng dụng nhận yêu cầu từ tầng web, thực thi nghiệp vụ, tương tác cơ sở dữ liệu. Khi yêu cầu tăng, tầng này phải mở rộng rồi thu hẹp khi nhu cầu giảm. Người dùng có phiên làm việc, chẳng hạn duyệt hàng bằng điện thoại rồi mua trên máy tính. Mở rộng ngang mà thiếu xử lý phiên có thể làm mất tiến trình mua sắm, gây trải nghiệm kém.

Bước đầu là tách phiên khỏi từng máy chủ ứng dụng, lưu ở lớp độc lập, chẳng hạn cơ sở dữ liệu NoSQL chứa dữ liệu bán cấu trúc.

Bạn cũng có thể dùng cache phân tán, kho phiên được quản lý, bảng quan hệ, thiết kế phiên dựa trên token hoặc kho trạng thái quy trình. Chọn theo độ trễ, tính nhất quán, **TTL — Time to Live**, kích thước dữ liệu, bảo mật, cách truy cập và việc phiên có cần tồn tại sau chuyển đổi dự phòng giữa vùng hay không.

> **Ghi chú trong sách.** NoSQL có thể phù hợp dữ liệu bán cấu trúc khi schema các bản ghi khác nhau. Ví dụ, hồ sơ này có tên, địa chỉ, hồ sơ khác thêm số điện thoại. Lựa chọn lưu trữ vẫn phải phù hợp yêu cầu truy vấn, tính nhất quán, lập chỉ mục.

Amazon DynamoDB và MongoDB hỗ trợ cách phân vùng thuận lợi cho mở rộng ngang.

Khi phiên được lưu ngoài máy chủ bằng NoSQL, các máy ứng dụng có thể mở rộng ngang và giữ trải nghiệm liên tục. Đặt bộ cân bằng tải phía trước để phân phối yêu cầu, dùng autoscaling tự thêm, bớt máy theo nhu cầu.

Thiết kế phi trạng thái là nền tảng cho co giãn trong cloud-native. Bộ cân bằng tải có thể tự do phân phối đến các máy mà không cần gắn phiên cố định. Điều đó tăng chống chịu, đơn giản hóa mở rộng, giảm phức tạp vận hành.

Với AI và AI tác nhân, ngữ cảnh hội thoại, tham chiếu bộ nhớ, trạng thái quy trình nên ở dịch vụ lưu trữ hoặc bộ nhớ bên ngoài thay vì nằm trong một nút tính toán. Dịch vụ suy luận, tác nhân có thể mở rộng độc lập mà vẫn liên tục.

Kiến trúc sư cần đánh giá quản lý trạng thái có cản trở mở rộng không. Thiết kế phi trạng thái từ sớm giúp giảm nhu cầu thiết kế lại, hỗ trợ tăng trưởng ngang thuận lợi.

## Mở rộng cơ sở dữ liệu và sharding

Nhiều ứng dụng dùng cơ sở dữ liệu quan hệ cho dữ liệu giao dịch vì tính nhất quán phù hợp. Mở rộng ngang thường cần bản sao đọc, phân vùng, sharding, kèm thay đổi ứng dụng tương ứng.

Đây thường là phần khó nhất vì dữ liệu có phụ thuộc mạnh về tính nhất quán, giao dịch, quan hệ dùng chung. Tầng ứng dụng có thể thêm máy, nhưng cơ sở dữ liệu trở thành nút nghẽn khi tải, dữ liệu tăng. Cần giả định đây sẽ là giới hạn và lên kế hoạch sớm, đặc biệt với hệ thống đọc nhiều như duyệt sản phẩm, dashboard, nền tảng nội dung.

Nên chủ động giảm tải cơ sở dữ liệu. Kết hợp lưu phiên trong NoSQL riêng, nội dung tĩnh trong object store, cache bên ngoài giúp giảm tải cơ sở dữ liệu chính. Dành nút chính cho ghi, cập nhật, dùng bản sao cho yêu cầu đọc. Sách lấy ví dụ Amazon RDS for MySQL cung cấp tối đa 15 bản sao đọc. Có thể có độ trễ sao chép vài mili giây nên thiết kế ứng dụng cần tính đến. Cache như memcached hoặc Redis lưu kết quả truy vấn thường gặp giúp giảm tải nút chính.

Khi vượt năng lực hiện tại, bạn có thể thiết kế lại, chia cơ sở dữ liệu thành shard. Mỗi shard phát triển độc lập. Ứng dụng xác định khóa phân vùng để đưa dữ liệu người dùng đến đúng shard. Ví dụ, với khóa `user_name`, tên từ A đến E nằm ở một shard, từ F đến I ở shard thứ hai, tiếp tục tương tự. Ứng dụng định tuyến bản ghi theo chữ cái đầu của tên.

Trước khi chọn sharding, cần hiểu sự khác nhau với các cách mở rộng khác và tầm quan trọng của khóa shard. Sharding chia ngang dữ liệu trên nhiều nút, mỗi shard sở hữu một phần hàng hoặc thực thể. Khóa như tenant ID, customer ID, account ID, vùng xác định vị trí bản ghi. Phân vùng dọc tách cột hoặc nhóm dữ liệu liên quan theo chức năng.

Khóa shard cần phân tải đều, hỗ trợ cách truy cập phổ biến, tránh shard nóng. Hãy xem mở rộng dữ liệu là nhiều quyết định riêng. Bảng sau so sánh các chiến lược.

| Chiến lược | Vấn đề giải quyết | Điểm cần xem xét |
|---|---|---|
| Mở rộng đọc | Lưu lượng đọc cao. | Bản sao đọc, cache, chỉ mục tìm kiếm, tối ưu truy vấn. |
| Mở rộng ghi | Thông lượng ghi cao. | Giao dịch, phân vùng, xử lý theo lô, cô lập ghi. |
| Phân vùng | Bảng hoặc chỉ mục lớn. | Chia dữ liệu trong cơ sở dữ liệu theo khoảng, danh sách, hash hoặc thời gian khi được hỗ trợ. |
| Sharding | Vượt giới hạn một cơ sở dữ liệu. | Phân phối qua nhiều nút bằng khóa shard, lập kế hoạch định tuyến. |
| Cache | Đọc tốn kém lặp lại. | TTL, vô hiệu hóa, mức chấp nhận chênh lệch dữ liệu, cách dự phòng. |
| Kho chuyên dụng | Cách truy cập đặc thù. | Dùng kho tìm kiếm, đồ thị, chuỗi thời gian, object hoặc vector khi công việc cần. |

*Bảng 3.1 — Các chiến lược mở rộng cơ sở dữ liệu.*

Khả năng mở rộng ảnh hưởng lớn ngân sách, trải nghiệm nếu thiếu kế hoạch. Cần xem co giãn khi tối ưu tải để đạt hiệu năng với chi phí phù hợp.

Kiến trúc sư đánh giá CDN cho nội dung tĩnh, cân bằng tải và autoscaling cho máy chủ, các phương án cache, object store, NoSQL, bản sao đọc, sharding. Có thể dùng kho chuyên dụng cạnh cơ sở dữ liệu chính, như công cụ tìm kiếm văn bản hoặc cơ sở dữ liệu vector cho truy xuất, để cơ sở dữ liệu giao dịch tập trung nghiệp vụ cốt lõi.

## Xây dựng kiến trúc co giãn

Thiết kế mở rộng cần có ý thức chi phí. Nhóm máy tăng theo nhu cầu và thu hẹp khi nhu cầu giảm. Co giãn giúp định cỡ phù hợp, cân bằng năng lực cao điểm với chi phí tài nguyên nhàn rỗi trong lúc ít tải.

Tiếp tục ví dụ thương mại điện tử, kiến trúc ba tầng hiện đại có thể co giãn ở từng lớp. Phần này tập trung vào co giãn, mở rộng. Hình 3.4 dùng bộ công nghệ AWS.

![Hình 3.4 — Kiến trúc ba tầng có thể mở rộng trên AWS](assets/hinh-3.4.jpg)

*Hình 3.4 — Kiến trúc ba tầng có thể mở rộng trên AWS. [Bản dịch nhãn hình](CHU-TRONG-HINH.md).*

Kiến trúc thiết kế cho co giãn và sẵn sàng cao, tập trung nhóm máy co giãn để quản lý tải biến động hiệu quả. Các thành phần gồm những nội dung sau.

- **Elastic Load Balancing** tự phân phối lưu lượng đến nhiều đích như EC2, container, địa chỉ IP trên nhiều Availability Zone, tăng khả năng chịu lỗi của ứng dụng.
- **Tầng web** có nhóm EC2 Auto Scaling phục vụ nội dung động. Nhóm tự thêm, bớt máy theo tiêu chí như mức CPU để thích ứng lưu lượng và giữ hiệu năng nhất quán.
- **Tầng ứng dụng** cũng có nhóm EC2 Auto Scaling chạy nghiệp vụ, tự điều chỉnh quy mô theo tải.
- **Tầng cơ sở dữ liệu** dùng Amazon RDS. Một máy chính, một bản sao đọc xử lý thao tác đọc nhiều để giảm tải máy chính. Máy dự phòng ở Availability Zone khác hỗ trợ sẵn sàng cao, chuyển đổi dự phòng.

Kiến trúc linh hoạt, mở rộng để đáp ứng tải biến động, duy trì sẵn sàng cao trên nhiều zone. Hệ thống tự tăng, giảm theo nhu cầu để người dùng nhận hiệu năng phản hồi ổn định.

Khi truy cập qua website hoặc ứng dụng di động, yêu cầu đi qua Amazon Route 53, dịch vụ DNS có tính sẵn sàng, khả năng mở rộng cao. Amazon CloudFront phân phối ảnh, stylesheet, JavaScript, giảm tải web và độ trễ.

Bạn đã tìm hiểu các hình thức mở rộng, cách đưa tính co giãn vào các lớp. Mở rộng góp phần đảm bảo tính sẵn sàng cao, khả năng chống chịu. Phần tiếp theo đi sâu hai thuộc tính này.

[Tiếp theo — Tính sẵn sàng, chống chịu và chịu lỗi](02-san-sang-chong-chiu-va-chiu-loi.md)
