# Xây dựng kiến trúc serverless

[Chương 7](README.md) · [Phần trước](01-cloud-native.md) · Trang PDF 328–332

Theo cách truyền thống, để phát triển ứng dụng, bạn cần máy chủ có hệ điều hành và phần mềm phù hợp. Trong lúc viết mã, bạn phải bảo đảm máy chủ hoạt động. Khi triển khai và lượng người dùng tăng, bạn bổ sung máy và thiết lập cơ chế như auto-scaling để duy trì số máy cần thiết. Phần lớn công sức lúc này dành cho quản lý, bảo trì hạ tầng bên cạnh việc giải quyết bài toán nghiệp vụ.

Trong serverless, máy chủ vẫn tồn tại nhưng nhà cung cấp đảm nhận việc cấp phát, vá lỗi, mở rộng và quản lý chúng. Nhóm phát triển tập trung vào logic ứng dụng, xử lý event, bảo mật, tích hợp và kiểm soát chi phí.

> **Lưu ý của tác giả.** Trên AWS, serverless thường gắn với AWS Lambda, một dịch vụ Function as a Service (FaaS). Amazon API Gateway đặt các RESTful endpoint trước Lambda để cung cấp function dưới dạng dịch vụ. Amazon DynamoDB cung cấp kho NoSQL serverless có khả năng mở rộng. Amazon Simple Storage Service (Amazon S3) cung cấp object storage serverless.

## Ví dụ phân phối khảo sát an toàn trên AWS

![Hình 7.1 – Kiến trúc serverless trên AWS để phân phối khảo sát an toàn](hinh/7-1.jpg)

**Chữ trong hình.** Customer là khách hàng. HTTPS requests survey website là yêu cầu HTTPS đến website khảo sát. Amazon S3 serves secure HTML survey page là S3 phục vụ trang HTML khảo sát. HTML page makes AJAX call là trang HTML thực hiện lời gọi AJAX. Event trigger là kích hoạt bằng sự kiện. Lambda function processes survey data là Lambda xử lý dữ liệu khảo sát. API calls logged in AWS CloudTrail là hoạt động API được ghi vào CloudTrail. Survey results encrypted with server-side encryption là kết quả khảo sát được mã hóa phía máy chủ. Amazon S3 results repository là kho kết quả trên S3. Unencrypted survey metadata (not personally identifiable info) là metadata khảo sát chưa mã hóa theo nhãn hình, không chứa thông tin định danh cá nhân. Amazon DynamoDB survey metadata repository là kho metadata khảo sát trên DynamoDB.

Các số trong hình tương ứng với sáu bước sau.

1. Khách mở trang khảo sát qua HTTPS. Amazon S3 lưu HTML tĩnh và script phía máy khách. Nếu sử dụng S3 website endpoint, cần CloudFront để cung cấp HTTPS.
2. Khi làm xong, khách gửi câu trả lời. Trình duyệt thực hiện một lời gọi AJAX đến Amazon API Gateway. API Gateway cung cấp các endpoint nhận dữ liệu khảo sát và được bảo vệ để chỉ xử lý lời gọi đã được cấp quyền.
3. Đường nối đến CloudTrail trong hình ghi hoạt động **quản lý** API Gateway, chẳng hạn thay đổi cấu hình. Để có audit trail ở cấp từng yêu cầu gửi khảo sát, bật API Gateway access logging đến CloudWatch Logs. Nhật ký nên chứa request ID, thời gian, route và status, đồng thời tránh ghi các câu trả lời của khách.
4. API Gateway chuyển yêu cầu AJAX thành event kích hoạt AWS Lambda. Function xử lý dữ liệu khảo sát, có thể bao gồm validation (kiểm tra hợp lệ), transformation (chuyển đổi dữ liệu) và logic nghiệp vụ theo yêu cầu khảo sát.
5. Sau khi xử lý, Lambda gửi kết quả an toàn đến một S3 bucket riêng dành cho bài khảo sát đã nộp. Server-side encryption bảo vệ dữ liệu at rest, tức dữ liệu đang được lưu trữ, trước truy cập trái phép.
6. Cùng lúc đó, metadata không nhạy cảm và không chứa personally identifiable information (PII) được ghi vào bảng DynamoDB. Metadata có thể gồm timestamp, phiên bản khảo sát và ngữ cảnh cần cho truy vấn, báo cáo hoặc phân tích sau này.

Sách sẽ tiếp tục dùng các ví dụ serverless ở những chương sau. AWS Serverless Application Model (AWS SAM) cung cấp cú pháp đơn giản hóa để khai báo function, event, API, cấu hình, quyền và cơ sở dữ liệu. Nhiều nhóm còn dùng Infrastructure as Code (IaC) như AWS Cloud Development Kit, Terraform hoặc template của nhà cung cấp để quản lý ứng dụng nhất quán qua các môi trường.

## Những điểm cần cân nhắc khi thiết kế serverless

Serverless phù hợp khi có thể chia ứng dụng thành các dịch vụ riêng và mở rộng độc lập. Nếu một module chứa lượng lớn logic phụ thuộc chặt vào nhau, cách triển khai máy chủ truyền thống có thể phù hợp hơn.

Cần thiết kế cho cold start, concurrency limit, giới hạn thời gian thực thi, kích thước dependencies, truy cập mạng và observability. **Cold start** xảy ra khi nền tảng phải khởi tạo execution environment mới trước khi chạy function. Có thể giảm ảnh hưởng bằng deployment package nhỏ, khởi tạo hiệu quả, provisioned concurrency và tính năng dành riêng cho runtime như AWS Lambda SnapStart ở nơi được hỗ trợ.

Hãy xét hệ thống gửi thông báo thời gian thực của mạng xã hội. Khi có lượt thích, bình luận hoặc lời mời kết bạn mới, hệ thống phải báo đến thiết bị người dùng. Thiết kế cần xét đủ các yếu tố sau.

- **Granular function design.** Chia logic thành các function nhỏ, mỗi function xử lý một tác vụ hoặc một event cụ thể để sử dụng tài nguyên hiệu quả và dễ mở rộng. Ví dụ, tách function gửi thông báo lượt thích, bình luận và lời mời kết bạn.
- **Statelessness.** Function được thiết kế stateless. Trạng thái cần giữ được đặt ngoài function, chẳng hạn trong cơ sở dữ liệu hoặc dịch vụ lưu trữ. Nhờ đó, thay hoặc mở rộng function vẫn giữ được hành vi ứng dụng. Tùy chọn người dùng và lịch sử thông báo cần được lưu ngoài bộ nhớ cục bộ.
- **Event-driven design.** Function được kích hoạt bởi hành động người dùng hoặc thay đổi dữ liệu. Chẳng hạn, event lời mời kết bạn mới kích hoạt đúng function phụ trách.
- **Cold starts.** Lần gọi cần khởi tạo môi trường có thể chậm và làm thông báo đến muộn. Provisioned concurrency duy trì sẵn một số môi trường đã khởi tạo để tiếp nhận yêu cầu.
- **Scalability.** Nền tảng tự mở rộng theo nhu cầu để xử lý lượng truy cập tăng đột biến khi người dùng hoạt động nhiều hơn.
- **Performance considerations.** Hiểu giới hạn thời gian chạy và bộ nhớ của nền tảng. Tối ưu function để hệ thống vẫn phản hồi tốt trong giờ cao điểm.
- **Distributed tracing and monitoring.** Theo dõi phân tán và giám sát giúp nhìn thấy hiệu năng của các function, xác định bottleneck và chẩn đoán lỗi trong quá trình gửi thông báo.
- **Security.** Áp dụng authentication (xác thực), authorization (phân quyền) và mã hóa dữ liệu at rest lẫn in transit để ngăn truy cập trái phép vào thông báo.
- **Cost management.** Theo dõi mức sử dụng và chi tiêu dù serverless có thể tiết kiệm. Đặt cảnh báo ngân sách, phân tích chi phí và tối ưu thời gian chạy để kiểm soát hóa đơn.
- **Data storage and persistence.** Chọn managed database, object storage hoặc data warehouse phù hợp. Dữ liệu phải tồn tại qua nhiều lần gọi function. Trong ví dụ này, tùy chọn người dùng và lịch sử thông báo nằm trong managed database.
- **Dependencies.** Thư viện hoặc thành phần thừa làm deployment package lớn hơn và có thể giảm hiệu năng. Giữ các dependencies cần thiết để gói triển khai nhỏ và hiệu quả.
- **Testing and debugging.** Xây dựng chiến lược kiểm thử và tìm lỗi phù hợp. Sử dụng local emulator và công cụ debugging do nhà cung cấp hỗ trợ.
- **Managed services.** Ngoài function, có thể sử dụng dịch vụ được quản lý cho cơ sở dữ liệu, queue và authentication.
- **Compliance and regulations.** Xác định yêu cầu tuân thủ và quy định áp dụng, nhất là với dữ liệu nhạy cảm hoặc ngành được quản lý chặt. Kiến trúc phải đáp ứng quy định bảo vệ dữ liệu cá nhân.

Giải quyết các vấn đề này giúp hệ thống thông báo mở rộng kịp thời, đồng thời kiểm soát chi phí và công sức quản lý hạ tầng.

Statelessness rất quan trọng với serverless và cloud-native. Khi giảm phụ thuộc vào session state trên từng máy chủ, hệ thống dễ mở rộng và phục hồi hơn. Với ứng dụng có AI, conversation state, retrieved context và workflow state cũng cần được lưu trong dịch vụ có kiểm soát. Phần tiếp theo của bản gốc trình bày thiết kế stateless và stateful.

[Đọc tiếp: Stateless và stateful](03-stateless-stateful.md)
