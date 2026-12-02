# Xây dựng kiến trúc sử dụng bộ nhớ đệm

[Chương 6](README.md) · Trang PDF 286–296

Bộ nhớ đệm (cache) giữ tạm dữ liệu hoặc tệp có thể dùng lại, ở giữa bên gửi yêu cầu và hệ thống lưu bản dữ liệu chính thức. Một bộ đệm được thiết kế tốt giúp giảm thời gian phản hồi, băng thông và tải cho hệ thống phía sau. Đổi lại, kiến trúc sư cần xác định dữ liệu còn mới trong bao lâu, khi nào phải bỏ bản cũ, dung lượng cần có, cách bảo vệ dữ liệu và cách phục vụ khi bộ đệm gặp sự cố. Có thể đặt bộ đệm ở tầng web, ứng dụng, dữ liệu và mạng.

Ứng dụng thường lưu đệm trong RAM của máy chủ hoặc dùng một dịch vụ lưu đệm trong bộ nhớ. Nếu bộ đệm gắn với một máy chủ, dữ liệu đệm mất khi máy đó hỏng. Trong hệ thống phân tán, ta có thể tách bộ đệm thành một tầng có vòng đời riêng. Khi tăng số máy chủ ứng dụng, mỗi máy đều phải truy cập được tầng dùng chung này.

![Hình 6.4 – Các vị trí đặt bộ nhớ đệm trong kiến trúc](hinh/6-4.jpg)

**Đọc hình.** Đọc từ trên xuống: trình duyệt trên điện thoại hoặc máy tính dùng chỉ dẫn HTTP để lấy lại nội dung nhanh hơn. DNS lưu kết quả phân giải tên miền sang IP. Tầng web phục vụ nội dung và quản lý phiên phía máy chủ. Tầng ứng dụng dùng kho khóa–giá trị và bộ đệm cục bộ. Tầng cơ sở dữ liệu dùng vùng đệm của hệ quản trị và kho khóa–giá trị để giảm thời gian chờ truy vấn.

- **Trên thiết bị người dùng.** Trình duyệt trên điện thoại hay máy tính giữ lại nội dung đã tải để phục vụ lần xem sau. Header HTTP `Cache-Control` cho biết nơi nào được phép lưu và thời gian bản sao còn hiệu lực, thường gọi là TTL (*time to live*). Thiết bị cũng có thể lưu thông tin trong cookie.
- **Ở tầng DNS.** Khi người dùng nhập tên website, hệ thống DNS tìm địa chỉ IP tương ứng. Sau lần đầu, trình duyệt hoặc máy chủ DNS cục bộ có thể dùng lại kết quả phân giải, rút ngắn thời gian truy cập.
- **Ở tầng nội dung web.** Hình ảnh, video và trang HTML thường chiếm phần đáng kể trong một lần tải trang. CDN lưu bản sao ở các điểm gần người dùng, giảm thời gian tải, số lần đọc đĩa và tải cho máy chủ. Trò chơi, blog và trang danh mục sản phẩm có nhiều lượt đọc đặc biệt phù hợp với cách này. Dữ liệu phiên, bao gồm tùy chọn và trạng thái người dùng, cũng có thể được lưu trong kho khóa–giá trị để truy xuất nhanh.
- **Ở tầng ứng dụng.** Lưu kết quả của các yêu cầu phức tạp thường lặp lại giúp tránh thực hiện lại phép tính nghiệp vụ và truy vấn cơ sở dữ liệu. Cả ứng dụng lẫn hạ tầng phía sau đều được giảm tải.
- **Ở tầng cơ sở dữ liệu.** Tốc độ và thông lượng của cơ sở dữ liệu ảnh hưởng trực tiếp đến ứng dụng. Một bộ đệm trước cơ sở dữ liệu quan hệ hoặc phi quan hệ có thể rút ngắn thời gian lấy dữ liệu và tăng số yêu cầu phục vụ được. Một số hệ quản trị tích hợp sẵn bộ đệm. Ứng dụng cũng có thể tự quản lý bộ đệm cục bộ.

Khi khách mua sắm trên Amazon, trình duyệt có thể dùng lại ảnh và tệp định dạng CSS. Bộ đệm DNS tránh phải tra cứu lại địa chỉ. CDN trả ảnh sản phẩm từ điểm gần khách hàng. Ứng dụng có thể lưu sẵn danh sách gợi ý, còn tầng dữ liệu giữ thông tin những sản phẩm được xem nhiều. Ở mỗi nơi, kiến trúc sư cần quyết định khi nào phải làm mới bản sao, chẳng hạn ngay khi giá hoặc tình trạng còn hàng thay đổi.

Redis và memcached là hai công cụ phổ biến. Trong so sánh của tác giả, Memcached có lợi thế tốc độ với dữ liệu ít cấu trúc được lưu theo khóa–giá trị. Redis có lựa chọn lưu bền và hỗ trợ cấu trúc phức tạp, chẳng hạn bảng xếp hạng trong trò chơi. Ta sẽ so sánh các công cụ này sau khi xem cách bố trí bộ đệm trong hệ thống ba tầng.

## Phân bố bộ đệm trong kiến trúc web ba tầng

Kiến trúc web ba tầng thông dụng tách phần trình bày, xử lý ứng dụng và lưu trữ lâu dài. Trong ví dụ AWS dưới đây, cả ba tầng đều có thể tận dụng bộ đệm.

![Hình 6.5 – Phân bố bộ đệm ở các tầng web, ứng dụng và dữ liệu](hinh/6-5.jpg)

**Đọc hình.** Trong VPC, các cụm EC2 của tầng web và tầng ứng dụng nằm ở hai vùng sẵn sàng. Bộ cân bằng tải chia yêu cầu cho tầng web, còn các nhóm Auto Scaling điều chỉnh số máy. DynamoDB là kho NoSQL cho phiên. Tầng dữ liệu có ElastiCache, RDS, một bản sao phục vụ đọc và một nút dự phòng. Bên phải hình là đường phân phối nội dung từ S3 qua CloudFront đến người dùng.

Mục tiêu là giảm số yêu cầu phải đi đến hệ thống phía sau. Ứng dụng có thể lưu đệm ảnh, JavaScript, thậm chí cả trang web. Trong ví dụ AWS, Route 53 đảm nhận DNS và kết quả ánh xạ tên miền sang IP có thể được lưu đệm. S3 lưu nội dung tĩnh như hình độ phân giải cao và video. CloudFront lưu nội dung được truy cập nhiều ở các điểm biên, dùng chỉ dẫn Cache-Control để xác định khi nào cần lấy lại từ nguồn.

DynamoDB làm kho phiên cho ứng dụng web. Elastic Load Balancing phân phối lưu lượng đến các máy chủ web trong nhóm tự động mở rộng. ElastiCache phục vụ nhu cầu lưu đệm của ứng dụng và giảm tải cho cơ sở dữ liệu. Nội dung tĩnh là lựa chọn thường gặp, nhưng nội dung động hoặc nội dung riêng cũng có thể hưởng lợi nếu cách truy cập thực tế phù hợp.

## Phân phối bản mới bằng cách đổi tên tệp

![Hình 6.6 – Phát hành tệp dưới tên mới trên CDN](hinh/6-6.jpg)

**Đọc hình.** Ba số trong hình chỉ thứ tự phát hành: (1) ứng dụng web đưa tệp mới lên bucket S3 dưới tên mới, (2) trả trang có URL đã cập nhật cho người dùng, (3) khi có yêu cầu cho URL đó, CloudFront lấy phiên bản mới từ máy chủ nguồn. Hai ký hiệu v1 và v2 là hai phiên bản tệp.

CloudFront giữ bản sao gần người dùng đến khi hết TTL rồi mới cần hỏi lại máy chủ nguồn. Nếu mô tả sản phẩm bị sai và cần sửa ngay, chờ hết TTL có thể quá lâu. Ta có thể tải bản đã sửa lên nguồn với **tên tệp mới**, sau đó cập nhật URL trên trang web. Khi người dùng mở trang đã cập nhật, CloudFront nhận yêu cầu cho URL mới và lấy đúng tệp từ nguồn. Bản cũ có thể vẫn còn trong bộ đệm dưới tên cũ.

Một lựa chọn khác là yêu cầu CDN vô hiệu hóa tệp cũ ngay. Thao tác này có thể phát sinh chi phí. Đổi tên tệp tránh được chi phí đó nhưng đòi hỏi ứng dụng cập nhật các liên kết. Hãy chọn theo ngân sách và yêu cầu cập nhật của doanh nghiệp. Nếu người dùng tập trung trong một nước, máy chủ proxy lưu đệm cũng là phương án đáng xem xét.

## Proxy lưu đệm

![Hình 6.7 – Proxy lưu đệm đặt trước cụm máy chủ web](hinh/6-7.jpg)

**Đọc hình.** Yêu cầu từ người dùng đến bộ cân bằng tải rồi được chuyển cho một trong hai proxy lưu đệm trong mạng con (subnet). Các mũi tên phía dưới cho thấy mỗi proxy có thể chuyển tiếp yêu cầu đến bất kỳ máy nào trong cụm ba máy chủ web.

Proxy có thể giữ nội dung tĩnh hoặc động và trả nội dung đó trước khi yêu cầu đến cụm ứng dụng. Cách này giảm số lần tạo lại nội dung động và có thể triển khai mà vẫn giữ nguyên máy chủ web và ứng dụng. Có thể điều khiển việc lưu phía trình duyệt theo header HTTP, URL, cookie và các thông tin liên quan. Nếu muốn giữ dữ liệu phía hạ tầng, ta đặt nó ở tầng proxy. Cần nhiều bản sao của tầng này để một máy hỏng không làm gián đoạn toàn bộ dịch vụ. Khi nội dung tĩnh được phục vụ từ cả máy chủ lẫn CDN, có thể dùng thêm cơ chế viết lại URL.

## Proxy viết lại URL

![Hình 6.8 – Proxy đổi địa chỉ phân phối nội dung tĩnh](hinh/6-8.jpg)

**Đọc hình.** Bộ cân bằng tải nhận yêu cầu của người dùng và chuyển đến hai máy proxy trong subnet. Hai thuộc tính src minh họa địa chỉ trên CDN và đường dẫn tương đối ở ứng dụng. Các đích phía dưới gồm CDN, kho đối tượng và máy chủ web.

Để chuyển ảnh và video sang một dịch vụ nội dung hoặc kho lưu trữ trên mạng trong khi vẫn giữ ứng dụng hiện có, đặt proxy Apache hoặc NGINX trước cụm máy chủ web. Ví dụ trên AWS có ba bước.

1. Chạy proxy trên EC2 để xử lý nội dung trên đường giữa bộ cân bằng tải và nơi lưu tệp tĩnh, chẳng hạn S3.
2. Cấu hình quy tắc viết lại URL trong nội dung. Theo chiều viết lại nêu trong sách, proxy chuyển `https://cdn/test.jpg` thành `/test.jpg`. Proxy thực hiện quy tắc viết lại. Elastic Load Balancing phân phối lưu lượng đến các đích như máy EC2, container hoặc địa chỉ IP.
3. Nếu tải thay đổi, cấu hình số lượng proxy tối thiểu và tối đa để cụm tự mở rộng theo nhu cầu.

## Lưu đệm ở tầng ứng dụng

![Hình 6.9 – Bộ đệm giữa ứng dụng và cơ sở dữ liệu](hinh/6-9.jpg)

**Đọc hình.** Trong VPC, bộ cân bằng tải đưa yêu cầu đến nhóm máy chủ ứng dụng tự động mở rộng. Máy ứng dụng hỏi bộ đệm trước. Khi dữ liệu còn thiếu, dữ liệu được lấy từ RDS rồi nạp vào bộ đệm cho các yêu cầu sau. Nhờ vậy số lượt truy cập trực tiếp vào RDS giảm.

Bộ đệm ở vị trí này trả lời các truy vấn thường gặp, giúp cả ứng dụng và cơ sở dữ liệu hoạt động hiệu quả hơn. Cách đọc và ghi dữ liệu quyết định nên chọn chiến lược nào.

- **Nạp khi cần (lazy caching, cache-aside).** Ứng dụng tìm trong bộ đệm trước. Nếu thiếu, ứng dụng đọc từ cơ sở dữ liệu rồi lưu kết quả cho lần sau. Danh mục sản phẩm là ví dụ điển hình vì thông tin được xem thường xuyên, ít được cập nhật và có thể chấp nhận bản cũ trong một khoảng thời gian.
- **Ghi xuyên (write-through).** Khi có thay đổi, dữ liệu được ghi vào cả bộ đệm và kho dữ liệu trong cùng thao tác ghi. Nếu bản đệm mất, có thể đọc lại từ cơ sở dữ liệu. Sách lấy ví dụ khu vực đánh giá sản phẩm có nhiều lượt ghi và cần hiển thị ngay đánh giá vừa gửi. Lượt đọc sau đó lấy được nội dung mới từ bộ đệm.

## Memcached, Redis OSS và Valkey

**Bảng 6.1 · Chọn công cụ lưu đệm theo nhu cầu**

| Công cụ | Trường hợp phù hợp |
|---|---|
| Memcached | Kho khóa–giá trị trong RAM, thông lượng cao, dữ liệu đơn giản như đối tượng phẳng, đoạn HTML, phản hồi API hoặc phiên ngắn hạn. |
| Redis OSS | Cần cấu trúc dữ liệu phong phú, pub/sub, luồng dữ liệu (streams), bộ đếm, bảng xếp hạng, khóa phân tán hoặc tùy chọn lưu bền cùng khả năng truy xuất nhanh. |
| Valkey | Cần công cụ mã nguồn mở tương thích Redis cho bộ đệm, kho phiên, hàng đợi hoặc bảng xếp hạng, đặc biệt khi nhà cung cấp đám mây hỗ trợ trực tiếp Valkey. |

Với dịch vụ được quản lý như Amazon ElastiCache, hãy đối chiếu mô hình triển khai và công cụ đã chọn với nhu cầu chạy serverless, độ sẵn sàng, mã hóa, giám sát, nâng cấp, sao lưu và khôi phục. Bắt đầu từ cách ứng dụng truy cập dữ liệu. Memcached thích hợp khi đối tượng đơn giản và việc mất bản đệm có thể chấp nhận được. Redis OSS hoặc Valkey phù hợp khi cần cấu trúc phong phú, sao chép, lưu bền hoặc nhiều kiểu sử dụng hơn. Chi phí, năng lực vận hành, chính sách giấy phép, bảo mật, ưu tiên mã nguồn mở và tính năng thực tế của nền tảng cũng ảnh hưởng đến quyết định.

Cần hiểu dữ liệu có giá trị trong bao lâu. Một lượt tìm thấy dữ liệu trong bộ đệm gọi là *cache hit*. Tỷ lệ tìm thấy cao giúp giảm truy vấn trực tiếp. Khi không tìm thấy (*cache miss*), cơ sở dữ liệu phải chịu thêm tải. Dung lượng bộ đệm có hạn nên cần đặt TTL và chính sách loại bỏ mục phù hợp. Khi làm tốt, thời gian đáp ứng được cải thiện, dễ dự đoán hơn và chi phí cơ sở dữ liệu giảm.

[Đọc tiếp: MVC và thiết kế hướng miền](05-mvc-ddd.md)
