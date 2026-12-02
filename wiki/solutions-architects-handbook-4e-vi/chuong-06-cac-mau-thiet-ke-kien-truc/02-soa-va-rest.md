# Kiến trúc hướng dịch vụ và dịch vụ web RESTful

[Trở về Chương 6](README.md) · Trang PDF 280–284

## Tìm hiểu kiến trúc hướng dịch vụ

Trong kiến trúc hướng dịch vụ (*service-oriented architecture*, SOA), các thành phần của ứng dụng giao tiếp với nhau qua giao thức mạng. Mỗi dịch vụ đảm nhận trọn vẹn một chức năng, chẳng hạn như tra cứu lịch sử đơn hàng. Trong các hệ thống lớn, SOA giúp kết nối những quy trình nghiệp vụ trải rộng qua nhiều ứng dụng, thậm chí qua nhiều tổ chức.

Lấy ví dụ một ngân hàng hoạt động ở nhiều quốc gia. Ứng dụng ngân hàng trên điện thoại, nền tảng thẻ và các hệ thống nội bộ khác có thể dùng chung một dịch vụ xử lý thanh toán. Các ứng dụng gửi lệnh thanh toán và tra cứu trạng thái theo giao ước mà dịch vụ công bố. Miễn là giao ước đó ổn định, ngân hàng có thể thay đổi cách kiểm tra hoặc định tuyến thanh toán bên trong dịch vụ mà các ứng dụng đang kết nối vẫn hoạt động như trước.

Một dịch vụ có thể tự quản lý cả phần triển khai lẫn dữ liệu của mình. SOA cho phép nhiều cách phân chia cơ sở dữ liệu. Kiến trúc sư cần cân nhắc bộ phận nào chịu trách nhiệm về nghiệp vụ, dữ liệu cần nhất quán đến mức nào, ai quản lý dữ liệu và hệ thống sẽ vận hành ra sao. Nếu dùng chung cơ sở dữ liệu, một dịch vụ có thể phụ thuộc trực tiếp vào bảng của dịch vụ khác. Ngược lại, nếu tách cơ sở dữ liệu khi chưa cần thiết, nhóm có thể gặp khó khăn với giao dịch phân tán, đối soát và lập báo cáo. Vì vậy, hãy xác định ranh giới dữ liệu theo bài toán cụ thể trước khi quyết định dành riêng một cơ sở dữ liệu cho từng dịch vụ.

SOA cho phép các nhóm phát triển, triển khai, vận hành, tối ưu và mở rộng từng dịch vụ độc lập. Để các dịch vụ phối hợp tốt, các nhóm cần thống nhất tiêu chuẩn về giao diện, triển khai và vận hành. Khi số dịch vụ tăng lên, họ cũng cần công cụ phù hợp và khả năng tự động hóa việc giám sát, triển khai và điều chỉnh quy mô.

Có nhiều cách trao đổi thông điệp và nhiều giao thức để triển khai SOA. SOAP (*Simple Object Access Protocol*) dùng XML để trao đổi dữ liệu và thường quy định giao ước thông điệp chặt chẽ hơn. REST phổ biến trong các ứng dụng web và ứng dụng di động gọn nhẹ. Ấn bản này tập trung vào kiến trúc REST.

## Kiến trúc dịch vụ web RESTful

Dịch vụ web RESTful có thể trao đổi dữ liệu ở nhiều định dạng, chẳng hạn JSON (*JavaScript Object Notation*), văn bản thuần, HTML và XML. SOAP dùng XML. REST là một phong cách kiến trúc giúp các thành phần ứng dụng ít phụ thuộc vào nhau và thường sử dụng HTTP để truyền dữ liệu.

JSON là định dạng trao đổi dữ liệu gọn nhẹ, độc lập với ngôn ngữ lập trình. JSON biểu diễn dữ liệu bằng đối tượng, mảng và các cặp khóa–giá trị. Những dạng này dễ ánh xạ sang cấu trúc dữ liệu của nhiều ngôn ngữ.

Dịch vụ web RESTful áp dụng một tập thao tác nhất quán lên các tài nguyên. Nhờ đó, các hệ thống có thể giao tiếp qua web, và máy chủ có thể xử lý từng yêu cầu mà không phải dựa vào những lần trao đổi trước. Hãy xét các nguyên tắc sau qua ví dụ một website thương mại điện tử.

### Mỗi yêu cầu mang đủ thông tin (stateless)

Mỗi yêu cầu từ máy khách phải chứa đủ thông tin để máy chủ hiểu và xử lý. Máy khách quản lý ngữ cảnh phiên cần thiết cho việc trao đổi. Chẳng hạn, khi xem sản phẩm hoặc thêm hàng vào giỏ, máy khách gửi đủ dữ liệu cho thao tác đó. Khi người dùng muốn xem giỏ hàng, yêu cầu phải mang mã người dùng hoặc thông tin nhận diện phù hợp để máy chủ xác định người dùng và trả về đúng giỏ hàng.

### Phân chia trách nhiệm giữa máy khách và máy chủ

Hai bên giao tiếp qua mạng. Máy khách phụ trách giao diện và tương tác với người dùng, còn máy chủ đảm nhận phần xử lý phía sau và làm việc với dữ liệu. Hai bên có thể phát triển độc lập. Chẳng hạn, trình duyệt hoặc ứng dụng tiếp nhận thao tác chọn sản phẩm. Máy chủ truy xuất dữ liệu, quản lý giỏ hàng và xử lý bước thanh toán. Hai bên trao đổi qua yêu cầu và phản hồi HTTP.

### Giao diện thống nhất

REST sử dụng giao diện nhất quán để giảm sự phụ thuộc giữa máy khách và máy chủ. API RESTful dùng các phương thức HTTP chuẩn để thực hiện các thao tác tạo, đọc, cập nhật và xóa dữ liệu (CRUD). Sách minh họa bằng website example.com.

| Phương thức | Ví dụ trong cửa hàng trực tuyến |
|---|---|
| GET | Để xem danh mục, trình duyệt gửi GET đến `https://example.com/api/products`. Máy chủ trả về danh sách sản phẩm ở định dạng có cấu trúc như JSON hoặc XML. |
| POST | Người dùng điền thông tin sản phẩm trên biểu mẫu rồi chọn **Thêm vào giỏ hàng**. Trình duyệt gửi POST đến `https://example.com/api/cart`, kèm thông tin sản phẩm trong phần thân yêu cầu. Máy chủ xử lý dữ liệu và thêm món hàng vào giỏ. |
| PUT | Để đổi số lượng của một món trong giỏ, máy khách gửi PUT đến `https://example.com/api/cart/{productId}` với số lượng mới trong phần thân yêu cầu. Máy chủ cập nhật đúng món hàng đó. |
| DELETE | Khi người dùng bỏ một món khỏi giỏ, trình duyệt gửi DELETE đến `https://example.com/api/cart/{productId}`. Máy chủ xóa món được chỉ định khỏi giỏ hàng. |

Các phương thức chuẩn cho lập trình viên một cách làm việc nhất quán với dịch vụ web. Họ có thể thao tác trên tài nguyên qua giao diện đã công bố mà không cần biết chi tiết triển khai bên trong.

### Thiết kế xoay quanh tài nguyên

Tài nguyên là khái niệm trung tâm của REST. Một tài nguyên có thể đại diện cho một đối tượng hoặc cả tập hợp đối tượng và có địa chỉ URL để truy cập. Sản phẩm, người dùng, đơn hàng hay từng món trong giỏ đều có thể được định danh bằng URL. Ví dụ, địa chỉ của một sản phẩm cụ thể có thể có dạng `www.amazon.com/products/{product_id}`.

### Biểu diễn tài nguyên

Cùng một tài nguyên có thể được biểu diễn dưới dạng JSON, XML hoặc HTML. Máy khách nhận và thao tác trên bản biểu diễn đó. Bản biểu diễn cung cấp thông tin cần thiết để máy khách gửi yêu cầu thay đổi tài nguyên trên máy chủ. Chẳng hạn, cùng một sản phẩm có thể được trình bày theo hai cách khác nhau trên trình duyệt và ứng dụng di động.

### Hệ thống nhiều lớp

Có thể đặt các lớp trung gian như bộ cân bằng tải hoặc bộ nhớ đệm giữa máy khách và máy chủ mà vẫn giữ nguyên cách hai bên tương tác. Mỗi lớp phụ trách một nhóm chức năng, giúp hệ thống dễ mở rộng và bảo trì. Một website thương mại điện tử có thể có các lớp cân bằng tải, bộ nhớ đệm và xác thực. Khi người dùng xem sản phẩm, yêu cầu có thể đi qua bộ nhớ đệm để nhận phản hồi nhanh hơn. Máy khách không cần biết yêu cầu đã đi qua lớp nào.

### Gửi mã cho máy khách thực thi (code on demand)

Máy chủ có thể gửi mã để máy khách chạy trong môi trường của mình. Nhờ đó, một phần logic ứng dụng có thể chuyển sang phía máy khách. Chẳng hạn, website thương mại điện tử có thể gửi JavaScript để trình duyệt kiểm tra dữ liệu ngay khi người dùng nhập hoặc giúp trang phản hồi linh hoạt hơn khi họ xem hàng.

Phong cách RESTful sử dụng các phương thức HTTP chuẩn. Khi tuân theo những nguyên tắc trên, dịch vụ web hướng đến ba mục tiêu: đơn giản, dễ mở rộng và dễ bảo trì. Nhiều API web hiện đại áp dụng các quy ước này để thực hiện CRUD trên tài nguyên. Phần tiếp theo của sách đưa các nguyên tắc đó vào một kiến trúc tham chiếu cho website thương mại điện tử.

[Đọc tiếp: Xây dựng kiến trúc RESTful cho website thương mại điện tử](03-website-thuong-mai-dien-tu.md)
