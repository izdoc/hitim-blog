# Xây dựng kiến trúc microservices

> Nguồn: Chương 7, trang PDF 336–340.

Trong kiến trúc cloud-native, microservices có vai trò quan trọng trong việc chia các chức năng lớn thành những phần nhỏ, dễ quản lý và có thể mở rộng độc lập. Nhờ đó, từng thành phần có thể tăng hoặc giảm quy mô khi cần mà không ảnh hưởng toàn hệ thống. Hệ thống được thiết kế theo hướng **fault-tolerant**: tính trước khả năng xảy ra lỗi, cho phép tính sẵn sàng của ứng dụng suy giảm có kiểm soát — **graceful degradation** — và tránh lỗi lan rộng.

Một lợi ích là mỗi service có phạm vi mã nguồn nhỏ hơn cần bảo trì. Microservice cần giữ tính độc lập: bao gồm các thành phần tiên quyết mà nó cần và hạn chế phụ thuộc vào các module khác để duy trì **loose coupling**.

Một khái niệm bao quát khác là **bounded context**: các khối kết hợp lại thành một business domain. Business domain có thể là bán lẻ, sản xuất ô tô, bán sách hoặc tương tác trên mạng xã hội, bao gồm một quy trình nghiệp vụ hoàn chỉnh. Mỗi microservice xác định một ranh giới và đóng gói các chi tiết bên trong ranh giới đó.

Ví dụ, một nền tảng thương mại điện tử có nhiều microservice đảm nhận các mặt khác nhau của nghiệp vụ. Một số bounded context gồm:

- **User account context:** xử lý mọi hoạt động tài khoản như đăng ký, quản lý hồ sơ, đăng nhập và authentication. Ranh giới bao gồm thông tin người dùng và các thao tác trên dữ liệu đó, chẳng hạn cập nhật hồ sơ hoặc đặt lại mật khẩu. Các microservice khác không quản lý những thao tác này.
- **Product catalog context:** quản lý danh sách sản phẩm, danh mục và chi tiết sản phẩm. Context này độc lập với user account context, chỉ tập trung vào sản phẩm, cách tổ chức và cách trình bày sản phẩm cho người dùng.
- **Order processing context:** xử lý checkout, theo dõi đơn hàng và thanh toán. Nó sử dụng thông tin từ product catalog context, như ID và giá sản phẩm, cùng thông tin từ user account context, như chi tiết khách hàng. Đồng thời, nó vẫn quản lý riêng các hoạt động như cập nhật trạng thái đơn hàng hoặc xử lý trả hàng.

Mỗi bounded context là một hệ thống tự hoàn chỉnh, có domain logic và cơ sở dữ liệu riêng, giao tiếp với các context khác qua API được định nghĩa rõ. Những ranh giới này cho phép phát triển, triển khai, mở rộng và cập nhật từng microservice độc lập, giúp toàn hệ thống linh hoạt và có khả năng phục hồi tốt hơn.

Nhờ các ranh giới đó, thay đổi trong một context — chẳng hạn bổ sung phương thức thanh toán trong order processing context — không ảnh hưởng đến user account hay product catalog context. Hệ thống vì thế dễ bảo trì và mở rộng hơn.

Khả năng mở rộng từng service rất quan trọng khi ứng dụng có lượng truy cập lớn và các workload có nhu cầu mở rộng khác nhau.

## Các thực hành tốt khi thiết kế

- **Tạo data store riêng:** mỗi team có thể chọn cơ sở dữ liệu phù hợp nhất với service của mình. Team phụ trách traffic website có thể dùng NoSQL có khả năng mở rộng để lưu dữ liệu bán cấu trúc. Team phụ trách order service có thể dùng cơ sở dữ liệu quan hệ để bảo đảm tính toàn vẹn dữ liệu và tính nhất quán của giao dịch. Cách này cũng tạo loose coupling: thay đổi một cơ sở dữ liệu không ảnh hưởng các service khác.
- **Giữ server stateless:** như phần trước đã trình bày, stateless hỗ trợ mở rộng. Server cần có thể dừng và thay thế dễ dàng, với nhu cầu lưu state trên server ở mức tối thiểu hoặc không cần lưu.
- **Tạo build riêng:** build riêng cho mỗi microservice giúp team dễ đưa thay đổi vào hệ thống và phát hành tính năng linh hoạt hơn. Team chỉ build phần mã cần cho microservice đó, không tác động các service khác.
- **Triển khai trong container:** container giúp chuẩn hóa cách triển khai. Có thể triển khai mọi microservice theo cùng một cách, bất kể đặc điểm riêng. Các dịch vụ triển khai container serverless như **Amazon Fargate** giúp quản lý container mà không phải lo về hạ tầng.
- **Sử dụng serverless:** khi microservice đủ đơn giản, hãy cân nhắc nền tảng serverless hoặc dịch vụ thực thi function như **AWS Lambda**. Kiến trúc serverless giảm công việc quản lý hạ tầng.
- **Blue-green deployment:** khi triển khai ứng dụng, tạo một bản sao môi trường production, triển khai tính năng mới rồi chuyển một tỷ lệ nhỏ traffic sang để kiểm tra hoạt động. Sau đó tăng dần traffic trong môi trường mới cho đến khi toàn bộ người dùng sử dụng tính năng mới. Chương 14, *DevOps and Solution Architecture Framework*, sẽ trình bày thêm về blue-green deployment.
- **Giám sát môi trường:** monitoring giúp phát hiện sự suy giảm và phản ứng bằng cách chuyển hướng traffic, mở rộng hoặc thực hiện managed failover. Service nên công bố health status cho tầng monitoring thông qua tích hợp phù hợp hoặc monitoring API.

Microservices có nhiều lợi ích, nhưng chia ứng dụng thành module cũng làm tăng công việc quản lý hạ tầng. Cần chọn công cụ cẩn thận để quản lý và mở rộng nhiều module song song. Khi thiết kế, nên sử dụng nền tảng serverless ở những nơi phù hợp để giảm công việc vận hành và hạ tầng.

## Ví dụ: ứng dụng bình chọn thời gian thực

Hình dưới mô tả ứng dụng bình chọn trực tiếp sử dụng các service nhỏ, riêng biệt để tiếp nhận và đếm phiếu. Khi người dùng bình chọn qua thiết bị di động, ứng dụng ghi nhận từng phiếu rồi lưu chúng vào **Amazon DynamoDB**, một cơ sở dữ liệu NoSQL.

Application logic trong **AWS Lambda** tổng hợp các phiếu người dùng gửi cho diễn viên yêu thích và trả về kết quả cuối cùng.

![Hình 7.3 – Ứng dụng bình chọn thời gian thực dựa trên microservices trên AWS](hinh/7-3.jpg)

*Hình 7.3 – Kiến trúc ứng dụng bình chọn thời gian thực dựa trên microservices trên AWS.*

Luồng xử lý gồm:

1. Người dùng nhắn tin bình chọn đến số điện thoại hoặc short code do bên thứ ba, như **Twilio**, cung cấp.
2. Bên thứ ba được cấu hình gửi nội dung tin nhắn đến endpoint của **Amazon API Gateway**. API Gateway chuyển nội dung đến một function trong **AWS Lambda**.
3. Function trích xuất phiếu bình chọn từ tin nhắn rồi ghi kết quả cùng metadata vào bảng **Amazon DynamoDB**.
4. Bảng bật **DynamoDB Streams**, theo dõi liên tục các thay đổi của bảng.
5. Sau mỗi cập nhật, DynamoDB Streams thông báo cho Lambda function thứ hai. Function này chứa logic tổng hợp phiếu mỗi giây và ghi kết quả vào một bảng DynamoDB khác. Bảng thứ hai chỉ giữ tổng số phiếu của từng hạng mục.
6. Dashboard hiển thị tổng hợp phiếu được viết bằng **HTML** và **JavaScript**, lưu dưới dạng static website trên **Amazon S3**. Trang dùng **AWS JavaScript SDK** truy vấn bảng DynamoDB tổng hợp để hiển thị kết quả theo thời gian thực.
7. Cuối cùng, **Amazon Route 53** cung cấp DNS và có thể tạo hosted zone cho tên miền tùy chỉnh trỏ đến S3 bucket. Nhờ đó, có thể lưu trữ static website trong S3 theo cách serverless, tiết kiệm chi phí.

Kiến trúc này vừa sử dụng microservices vừa là serverless. Microservices chia ứng dụng thành các thành phần nhỏ, độc lập để các team cải tiến riêng, qua đó giảm quy mô và rủi ro của từng thay đổi.

Khi hệ thống phân tán thành nhiều microservice, việc phối hợp giữa các service trở nên quan trọng. Phần tiếp theo trình bày cách điều phối chúng.

---
[Trước: Stateless và stateful](03-stateless-stateful.md) · [Mục lục](README.md) · [Tiếp: Saga](05-saga.md)
