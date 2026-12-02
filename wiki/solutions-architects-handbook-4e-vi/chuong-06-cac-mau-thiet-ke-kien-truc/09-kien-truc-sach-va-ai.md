# Kiến trúc sạch, các lỗi thiết kế thường gặp và ứng dụng vào hệ thống AI

[Chương 6](README.md) · Trang PDF 316–323

## Kiến trúc sạch

Kiến trúc sạch (*Clean Architecture*) do Robert C. Martin đề xuất để thiết kế ứng dụng nghiệp vụ. Sách trình bày cách tiếp cận này cùng với kiến trúc lục giác (*Hexagonal Architecture*) và mô hình cổng – bộ chuyển đổi (*Ports and Adapters*). Những cách tiếp cận này cùng chú trọng tách trách nhiệm để phần mềm dễ kiểm thử, dễ bảo trì và có thể thích nghi lâu dài. Hãy xét năm thành phần qua ví dụ nhà sách trực tuyến.

1. **Thực thể (entities), lớp trong cùng.** Thực thể thể hiện các đối tượng nghiệp vụ, những việc chúng có thể làm và các quy tắc cốt lõi. Chúng độc lập với công nghệ, cơ sở dữ liệu và framework. Thực thể *Sách* có tên sách, tác giả và giá, cùng các phương thức kiểm tra khả năng cung cấp hoặc áp dụng giảm giá.
2. **Ca sử dụng (use cases).** Đây là các quy tắc riêng của ứng dụng cho một tình huống hoặc câu chuyện người dùng. Ca sử dụng phối hợp hành động và dữ liệu giữa thực thể với giao diện bên ngoài mà vẫn độc lập với công nghệ. Ca thanh toán có thể kiểm tra giỏ hàng, áp dụng giảm giá, tính phí giao hàng và xử lý thanh toán.
3. **Giao diện hay cổng (ports).** Cổng xác định giao ước giữa các phần của hệ thống. Nó tạo ranh giới giữa thực thể và ca sử dụng ở trong với bộ chuyển đổi và công cụ kỹ thuật ở ngoài. Ví dụ, cổng thanh toán có thể định nghĩa hai thao tác là thu tiền và hoàn tiền.
4. **Bộ chuyển đổi (adapters).** Bộ chuyển đổi hiện thực giao diện và dịch dữ liệu hoặc lời gọi qua ranh giới. Nhờ đó phần lõi làm việc được với cơ sở dữ liệu, API và thư viện bên thứ ba mà ít bị ảnh hưởng khi công nghệ thay đổi. Ví dụ, một adapter hiện thực giao diện truy cập dữ liệu cho một loại cơ sở dữ liệu cụ thể.
5. **Framework và driver, lớp ngoài cùng.** Đây là các công cụ và chi tiết kỹ thuật như máy chủ web, cơ sở dữ liệu, framework giao diện và thư viện bên ngoài. Chúng kết nối với phần lõi qua adapter. Ví dụ gồm triển khai API REST bằng một web framework, mở kết nối SQL hoặc tích hợp cổng thanh toán của đối tác.

Ranh giới rõ giúp thay cơ sở dữ liệu, đổi framework giao diện hoặc sửa quy tắc nghiệp vụ mà ít gây thay đổi dây chuyền. Nhóm có thể dùng đối tượng giả (*mock* hoặc *stub*) để kiểm thử logic cốt lõi độc lập với cơ sở dữ liệu và giao diện. Với dự án nhỏ, cần cân nhắc liệu lợi ích đó có xứng với số lớp, công sức phát triển và thời gian tăng thêm hay không.

Trong ứng dụng AI tạo sinh và AI tác nhân, cách chia trên giúp tách quy tắc kinh doanh, kiểm tra chính sách, giao ước công cụ và logic đánh giá khỏi nhà cung cấp mô hình, prompt, cơ sở dữ liệu vector và framework API. Nhờ đó có thể đổi mô hình, kho truy xuất hoặc giao diện mà vẫn giữ quy trình nghiệp vụ cốt lõi.

## Tránh các kiểu thiết kế dễ gây vấn đề

Áp lực thời gian hoặc thiếu nguồn lực dễ khiến nhóm chọn một thiết kế thuận tiện trước mắt nhưng khó vận hành về sau. Sách nêu mười trường hợp.

1. **Chờ quá tải mới tăng máy.** Khi người dùng báo lỗi, máy hiện tại đã hết tài nguyên. Khởi chạy máy mới còn mất vài phút trước khi nhận được tải. Hãy dùng tự động mở rộng sớm theo ngưỡng phù hợp. Sách lấy ví dụ khi CPU hoặc bộ nhớ đạt 60%.
2. **Thiếu tự động hóa.** Nếu quản trị viên phải tự phát hiện máy hỏng, tạo và cấu hình máy mới rồi thông báo cho người dùng, thời gian phục hồi phụ thuộc từng thao tác. Có thể tự động hóa việc phát hiện tài nguyên không khỏe, cấp tài nguyên thay thế và gửi thông báo.
3. **Máy chủ tồn tại quá lâu và IP ghi cố định.** Cấu hình dễ lệch dần giữa các máy, trong khi tài nguyên không còn cần vẫn chạy. Duy trì cấu hình đồng nhất, cho phép thay địa chỉ IP và tự động thu hồi tài nguyên nhàn rỗi.
4. **Khối nguyên khối có các tầng phụ thuộc chặt.** Khi web, ứng dụng và dữ liệu gắn với một máy, sự cố ở máy đó kéo theo toàn ứng dụng. Có thể tách tầng web và tầng ứng dụng bằng bộ cân bằng tải. Khi một máy ứng dụng ngừng phục vụ, yêu cầu được chuyển sang các máy còn khỏe.
5. **Ứng dụng gắn với từng máy chủ.** Các máy gọi thẳng nhau, giữ xác thực và phiên cục bộ, đồng thời phục vụ toàn bộ tệp tĩnh từ đĩa máy. Dịch vụ có thể giao tiếp qua giao diện REST dùng HTTP. Lưu thông tin xác thực và phiên trong kho phân tán có độ trễ thấp, còn tệp tĩnh trong kho đối tượng dùng chung, để có thể tăng số máy độc lập.
6. **Một cơ sở dữ liệu cho mọi tải.** Dùng cơ sở dữ liệu quan hệ cho tất cả nhu cầu có thể gây độ trễ hoặc giới hạn hiệu năng. Ví dụ của sách dùng NoSQL cho phiên, bộ đệm cho dữ liệu cần truy xuất nhanh, kho dữ liệu cho báo cáo và cơ sở dữ liệu quan hệ cho giao dịch.
7. **Một điểm lỗi duy nhất.** Nếu cả ứng dụng chỉ có một nút cơ sở dữ liệu, sự cố ở nút này làm dừng dịch vụ. Khi khả thi, tạo nút dự phòng và sao chép dữ liệu để nút phụ tiếp nhận công việc khi nút chính hỏng.
8. **Nội dung tĩnh chưa được lưu đệm.** Đưa nội dung nặng lên CDN và lưu bản sao gần người dùng giúp giảm độ trễ và thời gian tải trang.
9. **Cấp quyền quá rộng.** Máy chủ, API, dữ liệu và công cụ AI cần chính sách phân quyền chi tiết. Áp dụng nguyên tắc đặc quyền tối thiểu bằng cách bắt đầu với tập quyền rỗng rồi chỉ cấp những quyền mà người dùng, dịch vụ hoặc quy trình tác nhân cần.
10. **Mô hình AI truy cập trực tiếp công cụ.** Kết nối mô hình thẳng vào công cụ, cơ sở dữ liệu hoặc API doanh nghiệp có thể dẫn đến hành động không an toàn, lộ dữ liệu, thao túng qua prompt và khó truy vết. Đặt đường truy cập sau các API được duyệt, kiểm tra chính sách, bước phê duyệt của con người, ghi nhật ký, đánh giá và giám sát.

## Áp dụng các mẫu kiến trúc cho AI tạo sinh và AI tác nhân

Hệ thống AI vẫn cần ranh giới rõ, tích hợp có kiểm soát, khả năng chịu lỗi, khả năng quan sát, bảo mật và kỷ luật vận hành. Mô hình chỉ là một thành phần. Kiến trúc sư còn phải thiết kế cách tiếp nhận yêu cầu, truy xuất ngữ cảnh, gọi công cụ, phê duyệt quyết định, xử lý lỗi và theo dõi hệ thống trong sản xuất.

Như đã trình bày ở Chương 4, kiến trúc này có thể gồm cổng mô hình, dịch vụ prompt và chính sách, tầng truy xuất, dịch vụ bộ nhớ, cổng công cụ, bộ điều phối quy trình, dịch vụ đánh giá, nhật ký kiểm toán và giao diện người dùng. Chẳng hạn, khi thay mô hình qua cổng mô hình, nhóm vẫn có thể giữ nguyên giao diện và các luồng nghiệp vụ. Khi sửa một quy tắc trong dịch vụ chính sách, nhóm cũng có thể giữ nguyên luồng suy luận của tác nhân.

Kiến trúc phân tầng giúp tách trải nghiệm người dùng khỏi lớp điều khiển, môi trường chạy tác nhân, lớp tri thức, lớp tích hợp công cụ và lớp vận hành. Từng phần dễ kiểm thử, bảo vệ và cải tiến hơn. DDD giúp xác định ai sở hữu quy tắc và dữ liệu. Trong hỗ trợ khách hàng, thông tin khách, hồ sơ vụ việc, hoàn tiền, đơn hàng, phê duyệt và tuân thủ có thể thuộc các miền riêng. Tác nhân hoàn tiền phải tuân thủ quy tắc của từng miền trước khi sửa hồ sơ khách hàng, duyệt khoản hoàn lớn hoặc cập nhật hệ thống tài chính.

Ví dụ, tác nhân hỗ trợ khách hàng tìm chính sách, gọi API quản lý quan hệ khách hàng (CRM) đã được phép, tóm tắt vụ việc và chuyển đề nghị hoàn tiền đi duyệt. Tầng truy xuất cung cấp tài liệu chính sách đáng tin cậy. Cổng công cụ giới hạn những API tác nhân được gọi. Bộ điều phối quản lý trạng thái và từng bước phê duyệt. Nhật ký kiểm toán ghi yêu cầu ban đầu, bằng chứng đã tìm, lời gọi công cụ, kết quả kiểm tra chính sách và kết quả cuối. Tổ chức có thể giải thích diễn biến, căn cứ của đề xuất và người đã duyệt hành động.

Mẫu ngắt mạch giúp dừng việc liên tục gọi một mô hình phản hồi chậm, cơ sở dữ liệu vector đang gián đoạn hoặc API doanh nghiệp đang lỗi. Phân khoang tách quy trình có rủi ro hoặc chi phí cao khỏi lưu lượng bình thường. Chẳng hạn, trợ lý ngân hàng tóm tắt thông tin tài khoản vẫn cần hoạt động khi quy trình điều tra gian lận sử dụng nhiều công cụ nội bộ. Có thể kết hợp giới hạn thử lại, thời hạn chờ, phản hồi dự phòng và đường chuyển cấp xử lý để tác nhân không mắc kẹt trong vòng suy luận hoặc lặp lại lời gọi thiếu an toàn.

Cũng cần thiết kế bộ đệm và bộ nhớ của tác nhân. Tài liệu chính sách thường dùng, thông tin sản phẩm, embedding hoặc phản hồi mô hình có thể được lưu đệm để giảm chi phí và độ trễ. Với dữ liệu nhạy cảm của khách, phải quy định thời hạn lưu, mã hóa và kiểm soát truy cập. Hãy quản lý bộ nhớ như trạng thái ứng dụng có chủ sở hữu và quy tắc rõ ràng. Hệ thống được nhớ gì, trong bao lâu, ai được xem và khi nào phải xóa?

Mô hình có thể soạn câu trả lời, kế hoạch hoặc bản tóm tắt. Kiến trúc quyết định cách quản lý dữ liệu, trạng thái, quyền dùng công cụ, thử lại, quan sát, chi phí, an toàn và phê duyệt của con người. Vì vậy cần đặt các thành phần AI trong cơ chế quản trị chung của doanh nghiệp. Chương 8 sẽ đi sâu vào quy trình tác nhân, sử dụng công cụ, bộ nhớ, quản trị và vận hành.

## Tổng kết chương

Các mẫu kiến trúc giúp hệ thống dễ mở rộng, bảo vệ, vận hành và thay đổi. Kiến trúc nhiều tầng tách web, ứng dụng và dữ liệu để có thể mở rộng và bảo vệ từng phần. SaaS đa khách hàng dùng chung nền tảng nhưng cách ly danh tính, cấu hình và dữ liệu của mỗi khách hàng. SOA và API RESTful tách các năng lực nghiệp vụ, kết nối hệ thống và giảm phụ thuộc. Chương 7 sẽ phát triển tiếp các ý tưởng này qua vi dịch vụ và kiến trúc hướng sự kiện.

Bộ đệm có thể nằm ở thiết bị, mạng, ứng dụng hoặc cơ sở dữ liệu. Các mẫu phân phối và proxy quyết định nơi phục vụ nội dung. Việc chọn Memcached, Redis OSS hay Valkey phụ thuộc cả cách ứng dụng dùng dữ liệu lẫn yêu cầu vận hành. MVC và DDD giúp tổ chức tương tác người dùng, quy tắc nghiệp vụ và ranh giới dữ liệu để các phần phát triển độc lập.

Ngắt mạch và phân khoang hạn chế lỗi dây chuyền. IP di động hỗ trợ một số ứng dụng cũ trong quá trình hiện đại hóa. Hệ thống mới trên đám mây thường dùng cân bằng tải, kiểm tra sức khỏe, khám phá dịch vụ và tự động chuyển dự phòng. Container tạo môi trường triển khai nhất quán và tận dụng tài nguyên. Ở tầng dữ liệu, ta đã xem bản sao đọc, phân mảnh, độ sẵn sàng cao, sao lưu, khôi phục và phân loại dữ liệu.

Kiến trúc sạch và việc nhận diện các lỗi thiết kế giúp hệ thống dễ bảo trì. Với AI tạo sinh và AI tác nhân, cũng cần ranh giới rõ cho mô hình, truy xuất, bộ nhớ, công cụ, chính sách, đánh giá, quan sát và phê duyệt. Công việc của kiến trúc sư là hiểu bài toán, chọn mẫu phù hợp, cân nhắc những đánh đổi và thiết kế một hệ thống mà tổ chức có thể xây dựng, vận hành, bảo vệ và cải tiến lâu dài.

Chương tiếp theo đi sâu vào các mẫu thiết kế cloud-native và serverless, gồm kiến trúc serverless, vi dịch vụ, xử lý qua hàng đợi và giải pháp hướng sự kiện.

[Trở về mục lục Chương 6](README.md)
