# Chương 6 · Các mẫu thiết kế kiến trúc giải pháp

[Mục lục sách](../README.md) · Bản dịch nháp trọn chương, trang PDF 274–323.

## Mở đầu

Các doanh nghiệp lớn thiết kế hệ thống như thế nào để hệ thống vẫn đáp ứng được khi lượng người dùng tăng lên? Trước khi bắt đầu phát triển ứng dụng, kiến trúc sư giải pháp làm việc với nhiều bộ phận và cân nhắc nhiều phương án để tìm ra thiết kế phù hợp với nhu cầu kinh doanh.

Một bài toán có thể có nhiều lời giải. Kiến trúc sư cần chọn cách tiếp cận dựa trên yêu cầu của người dùng và các ràng buộc về chi phí, hiệu năng, khả năng mở rộng và độ sẵn sàng. Trong chương này, bạn sẽ tìm hiểu các mẫu kiến trúc giải pháp thường gặp, các kiến trúc tham chiếu và cách áp dụng chúng trong thực tế.

Ở các chương trước, bạn đã tìm hiểu nguyên tắc thiết kế kiến trúc giải pháp, cách di chuyển lên đám mây và nền tảng của ứng dụng hiện đại. Chương này vận dụng những kiến thức đó vào từng bài toán thiết kế. Bạn sẽ thấy mỗi mẫu giải quyết vấn đề gì và vì sao các mẫu này vẫn có ích khi thiết kế hệ thống chạy trên nền tảng đám mây, hệ thống AI tạo sinh hoặc hệ thống AI tác nhân.

Các chủ đề trong chương, theo thứ tự của sách, gồm:

1. [Xây dựng kiến trúc nhiều tầng](#xây-dựng-kiến-trúc-nhiều-tầng)
2. [Xây dựng kiến trúc SaaS cho nhiều khách hàng](#xây-dựng-kiến-trúc-saas-cho-nhiều-khách-hàng)
3. [Tìm hiểu kiến trúc hướng dịch vụ](02-soa-va-rest.md#tìm-hiểu-kiến-trúc-hướng-dịch-vụ)
4. [Kiến trúc dịch vụ web RESTful](02-soa-va-rest.md#kiến-trúc-dịch-vụ-web-restful)
   - [Kiến trúc RESTful cho website thương mại điện tử trên AWS](03-website-thuong-mai-dien-tu.md)
5. [Xây dựng kiến trúc sử dụng bộ nhớ đệm](04-bo-nho-dem.md)
6. [Kiến trúc Model–View–Controller (MVC)](05-mvc-ddd.md)
7. [Áp dụng thiết kế hướng miền nghiệp vụ (DDD)](05-mvc-ddd.md#áp-dụng-thiết-kế-hướng-miền-nghiệp-vụ)
8. [Tìm hiểu mẫu ngắt mạch (Circuit Breaker)](06-kha-nang-chiu-loi.md)
9. [Triển khai mẫu phân khoang (Bulkhead)](06-kha-nang-chiu-loi.md#triển-khai-mẫu-phân-khoang-bulkhead)
10. [Xây dựng mẫu địa chỉ IP di động (Floating IP)](06-kha-nang-chiu-loi.md#tạo-mẫu-ip-di-động-floating-ip)
11. [Triển khai ứng dụng bằng container](07-container.md)
12. [Làm việc với cơ sở dữ liệu trong kiến trúc ứng dụng](08-co-so-du-lieu.md)
13. [Kiến trúc sạch (Clean Architecture)](09-kien-truc-sach-va-ai.md)
14. [Tránh các kiểu thiết kế dễ gây vấn đề trong kiến trúc giải pháp](09-kien-truc-sach-va-ai.md#tránh-các-kiểu-thiết-kế-dễ-gây-vấn-đề)
15. [Áp dụng các mẫu kiến trúc cho hệ thống AI tạo sinh và AI tác nhân](09-kien-truc-sach-va-ai.md#áp-dụng-các-mẫu-kiến-trúc-cho-ai-tạo-sinh-và-ai-tác-nhân)

Sau chương này, bạn sẽ biết cách chọn mẫu kiến trúc dựa trên khả năng mở rộng, độ tin cậy, bảo mật, chi phí, cách tổ chức đội ngũ và nhu cầu vận hành. Bạn cũng sẽ hiểu cách dùng các mẫu quen thuộc cho những ứng dụng mới như ứng dụng AI tạo sinh, hệ thống truy xuất thông tin, cổng truy cập mô hình và quy trình làm việc của tác nhân AI.

## Xây dựng kiến trúc nhiều tầng

Trong kiến trúc nhiều tầng (*n-tier* hay *multitier*), các thành phần ít phụ thuộc vào nhau. Nhờ đó, hệ thống dễ mở rộng và có thể tăng giảm tài nguyên theo nhu cầu. Bạn chia chức năng của sản phẩm thành các tầng như trình bày, nghiệp vụ, cơ sở dữ liệu và dịch vụ. Mỗi tầng có thể được triển khai và mở rộng độc lập.

Cách chia này giúp nhóm phát triển tổ chức công việc và tiếp nhận công nghệ mới dễ hơn. Khi bổ sung tính năng ở một tầng, nhóm có thể giới hạn những thay đổi cần thực hiện ở các tầng còn lại. Các biện pháp kiểm soát ở cấp mạng, danh tính và ứng dụng cũng giúp cô lập các tầng, hạn chế ảnh hưởng khi một tầng bị xâm nhập. Hiệu quả bảo vệ phụ thuộc vào cách thiết kế ranh giới và phân quyền. Kiến trúc nhiều tầng còn có thể cải thiện hiệu năng và khả năng mở rộng. Khi có sự cố, nhóm vận hành có thể lần theo yêu cầu để xác định tầng nào gây lỗi.

Thiết kế phổ biến nhất là kiến trúc ba tầng. Sách lấy ví dụ một ứng dụng web trên AWS, nơi người dùng có thể đặt mua áo thun hoặc đọc và bình luận trên blog. Hình 6.1 minh họa đường đi của một yêu cầu đăng nhập.

![Hình 6.1 – Kiến trúc website ba tầng](hinh/6-1.jpg)

*Đọc Hình 6.1 từ trái sang phải:* Người dùng cuối (trình duyệt hoặc thiết bị) → tầng web (trình bày) → tầng ứng dụng (xử lý logic) → tầng cơ sở dữ liệu (dữ liệu). (1) Người dùng gửi biểu mẫu đăng nhập. (2) Tầng web gửi thông tin đăng nhập sang tầng ứng dụng để xác thực. (3) Tầng ứng dụng yêu cầu bản ghi người dùng. (4) Tầng dữ liệu trả về thông tin định danh đã lưu. (5) Tầng ứng dụng trả kết quả xác thực. (6) Tầng web hiển thị trang mà người dùng được phép truy cập.

Như vậy, yêu cầu đi từ tầng web đến tầng ứng dụng. Tầng ứng dụng lấy thông tin cần thiết từ cơ sở dữ liệu, rồi kết quả quay về người dùng qua tầng web. Mỗi tầng có trách nhiệm và ranh giới mạng riêng.

### Tầng web

Tầng web, còn gọi là tầng trình bày, cung cấp giao diện để người dùng tương tác với ứng dụng. Trong ví dụ này, đó là trang web nơi người dùng nhập hoặc xem thông tin. Lập trình viên có thể xây dựng giao diện bằng HTML, CSS, Angular, React, JavaServer Pages (JSP) hoặc Active Server Pages (ASP). Tầng này tiếp nhận thông tin người dùng nhập và chuyển sang tầng ứng dụng.

Vì người dùng tiếp xúc trực tiếp với tầng web, các tổ chức đầu tư nhiều công sức vào trải nghiệm người dùng (UX). Nhóm UX chuyên trách nghiên cứu cách người dùng tương tác với ứng dụng.

Kiến trúc sư cần tính đến ý kiến của nhóm UX và tốc độ tải trang ngay khi thiết kế. Chẳng hạn, khi người dùng đăng nhập và mở hồ sơ, tầng web và tầng ứng dụng phải trao đổi dữ liệu ổn định để hiển thị đúng thông tin trong thời gian người dùng mong đợi.

### Tầng ứng dụng

Tầng ứng dụng còn gọi là tầng xử lý logic. Đây là phần cốt lõi của sản phẩm, nơi xử lý các quy tắc nghiệp vụ. Tầng trình bày thu thập dữ liệu đầu vào rồi chuyển sang tầng ứng dụng để xử lý và trả kết quả. Chẳng hạn, trên trang đơn hàng của một website thương mại điện tử như Amazon, người dùng nhập khoảng ngày để xem tổng hợp đơn hàng. Tầng web chuyển khoảng ngày đó sang tầng ứng dụng. Tầng ứng dụng đếm số đơn, tính tổng tiền và số món đã mua, sau đó trả kết quả để tầng web hiển thị.

Trong kiến trúc ba tầng, các thuật toán và logic phức tạp thường nằm ở tầng ứng dụng. Ví dụ điển hình là bộ máy gợi ý sản phẩm hoặc chức năng cá nhân hóa trang dựa trên lịch sử duyệt web. Khi logic bên trong một tầng trở nên khó quản lý, bạn có thể tách thêm các lớp logic như lớp miền nghiệp vụ hoặc lớp truy cập dữ liệu. Chẳng hạn, ứng dụng thương mại điện tử có nhiều quy tắc tính giá, giảm giá và thuế có thể tách chúng thành một lớp nghiệp vụ riêng. Nếu ứng dụng dùng nhiều cơ sở dữ liệu hay nguồn dữ liệu bên ngoài, lớp truy cập dữ liệu có thể đảm nhận việc giao tiếp với các nguồn này. Hãy cân nhắc liệu việc phân chia trách nhiệm rõ hơn có đáng với độ phức tạp tăng thêm hay không.

Nhóm phát triển có thể dùng các công nghệ phía máy chủ như C++, Java, .NET hoặc Node.js để xây dựng tầng này. Phần lớn tính năng của sản phẩm phụ thuộc vào logic ở đây, nên tầng ứng dụng thường chiếm nhiều công sức thiết kế nhất. Dữ liệu mà nó xử lý được lưu ở tầng cơ sở dữ liệu.

### Tầng cơ sở dữ liệu

Tầng cơ sở dữ liệu, còn gọi là tầng dữ liệu, lưu thông tin cần giữ lại lâu dài, chẳng hạn hồ sơ người dùng và các giao dịch. Dữ liệu được chuyển về tầng ứng dụng để xử lý, rồi tầng web hiển thị kết quả. Ví dụ, khi người dùng nhập tên đăng nhập và mật khẩu, tầng ứng dụng đối chiếu thông tin đăng nhập với dữ liệu đã lưu. Nếu xác thực thành công, người dùng được vào khu vực mà mình có quyền truy cập.

Kiến trúc sư có thể xây dựng tầng này bằng các hệ quản trị hoặc dịch vụ cơ sở dữ liệu quan hệ như PostgreSQL, MariaDB, Oracle Database, MySQL, Microsoft SQL Server, Amazon Aurora hoặc Amazon RDS. Tùy nhu cầu, có thể bổ sung cơ sở dữ liệu NoSQL như Amazon DynamoDB, MongoDB hoặc Apache Cassandra. Ngoài giao dịch, tầng dữ liệu còn lưu thông tin phiên người dùng và cấu hình ứng dụng. Để rút ngắn thời gian phản hồi và phục vụ nhiều yêu cầu hơn, kiến trúc sư có thể đặt một bộ nhớ đệm trong RAM trước cơ sở dữ liệu. Ứng dụng tìm trong bộ nhớ đệm trước, rồi mới truy vấn cơ sở dữ liệu nếu chưa tìm thấy dữ liệu cần dùng. Các lựa chọn phổ biến gồm memcached, Redis và Valkey. Chương 15 trình bày kỹ hơn về kiến trúc dữ liệu.

Bảo mật là yêu cầu đặc biệt quan trọng ở tầng này. Thông tin người dùng cần được mã hóa cả khi lưu trữ lẫn khi truyền qua mạng. Trong kiến trúc nhiều tầng mà sách mô tả, mỗi tầng có cấu hình tự động mở rộng riêng và có thể tăng giảm tài nguyên độc lập. Mỗi tầng cũng có ranh giới mạng riêng. Quyền truy cập một tầng không tự động cấp quyền vào tầng khác. Chương 10 sẽ đi sâu hơn vào các vấn đề bảo mật.

Số tầng phụ thuộc vào độ phức tạp của ứng dụng và yêu cầu của người dùng. Ví dụ, có thể dành một lớp truy cập dữ liệu để xử lý logic làm việc với cơ sở dữ liệu, còn tầng lưu trữ dành cho chính hệ quản trị cơ sở dữ liệu. Khi ranh giới trách nhiệm rõ ràng, việc chia thêm lớp có thể giúp hệ thống dễ bảo trì, dễ mở rộng và đạt hiệu năng tốt hơn.

## Xây dựng kiến trúc SaaS cho nhiều khách hàng

Ví dụ ở phần trước là một ứng dụng nhiều tầng phục vụ một tổ chức. Với kiến trúc đa khách hàng (*multi-tenant*), nhiều tổ chức cùng dùng một sản phẩm. Mỗi tổ chức được gọi là một *tenant* và được cách ly với các tổ chức khác theo mức cần thiết.

Sản phẩm phần mềm dưới dạng dịch vụ (SaaS) thường dùng chung nền tảng phần mềm và hạ tầng cho nhiều tổ chức. Mỗi tenant có cấu hình, danh tính và dữ liệu riêng. Ở tầng dữ liệu, nhà cung cấp có thể dùng cơ sở dữ liệu riêng, bảng riêng hoặc bảng dùng chung cho các tenant.

Nhà cung cấp SaaS chịu trách nhiệm từ hạ tầng đến ứng dụng, bao gồm cả bảo trì và cập nhật. Nhờ đó, tổ chức sử dụng dịch vụ giảm được phần việc phải tự đảm nhận. Mỗi tổ chức mua sản phẩm là một tenant. Họ có thể tùy chỉnh giao diện bằng cấu hình mà không cần sửa mã nguồn. Việc dùng chung hạ tầng cho nhiều khách hàng cũng giúp giảm chi phí nhờ lợi thế quy mô. Một số sản phẩm SaaS quen thuộc là Salesforce, Jira Software, Slack, Google Workspace và Amazon Connect.

![Hình 6.2 – Kiến trúc SaaS đa khách hàng](hinh/6-2.jpg)

*Đọc Hình 6.2:* Mỗi tổ chức (Tenant 1 và Tenant 2) có ba người dùng minh họa. Mã tenant đi qua lớp trình bày, lớp ứng dụng và lớp truy cập dữ liệu. Phía phải là ba cách cách ly dữ liệu: cơ sở dữ liệu riêng (T1-DB, T2-DB), bảng riêng (T1-Table, T2-Table) hoặc từng hàng trong cùng một bảng (hình minh họa hai hàng với khóa PK-T1 và PK-T2).

Hai tổ chức trong hình cùng dùng một phần mềm và hạ tầng. Nhà cung cấp cấp cho mỗi tổ chức một mã định danh duy nhất (*tenant ID*) để truy cập ứng dụng. Lớp trình bày nhận biết tenant và áp dụng cấu hình giao diện tương ứng, chẳng hạn nhận diện thương hiệu và các tính năng được bật. Lớp ứng dụng chạy các dịch vụ hoặc vi dịch vụ để thực hiện quy tắc nghiệp vụ và cấu hình của tenant. Nhiều tenant có thể dùng chung các dịch vụ này. Sau đó, lớp truy cập dữ liệu dùng danh tính tenant để thực hiện một trong ba cách cách ly sau.

- **Cách ly theo cơ sở dữ liệu.** Mỗi tenant có một cơ sở dữ liệu gắn với mã định danh của mình. Lớp truy cập dữ liệu chuyển từng yêu cầu đến đúng cơ sở dữ liệu. Hợp đồng, quy định tuân thủ, yêu cầu bảo mật, hiệu năng hoặc vận hành có thể buộc nhà cung cấp dùng cách này. Đổi lại, việc cấp phát và quản lý tốn nhiều công sức hơn.
- **Cách ly theo bảng.** Các tenant dùng chung cơ sở dữ liệu nhưng có bảng hoặc lược đồ (*schema*) riêng. Lớp truy cập dữ liệu ánh xạ danh tính tenant đến đúng đối tượng. Mức cách ly có thể cao hơn so với dùng chung bảng, nhưng khi số tenant tăng, việc thay đổi lược đồ, quản lý kết nối và vận hành trở nên phức tạp hơn.
- **Cách ly theo hàng.** Các tenant dùng chung bảng. Mỗi hàng thuộc một tenant đều mang mã định danh của tenant đó. Mọi đường truy cập dữ liệu đều phải kiểm tra mã này. Nếu cơ sở dữ liệu hỗ trợ, nên bổ sung cơ chế bảo mật ở cấp hàng (*row-level security*) để có thêm một lớp bảo vệ. Cách này cho phép phục vụ nhiều tenant hơn trên cùng tài nguyên, nhưng một lỗi phân quyền hoặc một truy vấn sai có thể làm lộ dữ liệu của tenant khác.

> **Lưu ý của tác giả.** Với khách hàng doanh nghiệp, cần đánh giá kỹ sản phẩm SaaS có đáp ứng những tính năng đặc thù của họ hay không, vì khả năng tùy biến thường có giới hạn. Việc chọn mức cách ly dữ liệu phụ thuộc vào yêu cầu tuân thủ, bảo mật, chi phí và cam kết trong hợp đồng với tenant.

Khi nhiều người dùng cùng cần một chức năng, hãy so sánh phí thuê bao SaaS với toàn bộ chi phí tự xây dựng và vận hành. Phép so sánh cần tính cả tích hợp, quản lý danh tính, di chuyển dữ liệu, hỗ trợ, nâng cấp, tùy chỉnh và chi phí khi ngừng dùng dịch vụ. Với tổ chức có hoạt động kinh doanh chính nằm ngoài lĩnh vực phát triển phần mềm, SaaS giúp đội ngũ nội bộ tập trung vào công việc cốt lõi, còn nhà cung cấp phụ trách duy trì sản phẩm.

Với những tổ chức có yêu cầu riêng và cần tùy chỉnh nhiều, một cách thiết kế và xây dựng ứng dụng phổ biến là kiến trúc hướng dịch vụ. Phần tiếp theo của chương sẽ đi vào cách tiếp cận này.

[Đọc tiếp: Kiến trúc hướng dịch vụ và dịch vụ web RESTful](02-soa-va-rest.md)

[Tổng kết chương](09-kien-truc-sach-va-ai.md#tổng-kết-chương)
