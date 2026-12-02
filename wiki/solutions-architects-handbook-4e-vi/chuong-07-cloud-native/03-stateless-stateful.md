# Xây dựng kiến trúc stateless và stateful

> Nguồn: Chương 7, trang PDF 332–336. Giữ nguyên các thuật ngữ kỹ thuật để tiện đối chiếu.

**Stateless** và **stateful** mô tả việc ứng dụng có phụ thuộc vào thông tin được giữ lại giữa các request hay không. Với ứng dụng stateless, mỗi request có thể được xử lý độc lập: request mang theo context cần thiết, chẳng hạn session token, hoặc ứng dụng lấy context từ một shared store. Vì vậy, bất kỳ instance nào đang sẵn sàng cũng có thể xử lý request tiếp theo.

Ứng dụng stateful giữ thông tin qua nhiều lần tương tác. Request sau có thể phụ thuộc vào state mà một thành phần cụ thể đang giữ, như trong một phiên chơi game hoặc workflow chạy dài. Hầu hết ứng dụng hữu ích đều có state, ngay cả khi web tier hay service tier của chúng là stateless. Vì thế, câu hỏi thiết kế không phải là toàn bộ ứng dụng có state hay không, mà là từng loại state nằm ở đâu, ai sở hữu nó, và làm sao bảo đảm state luôn sẵn có, nhất quán, an toàn và khôi phục được khi một instance hoặc một địa điểm gặp sự cố.

Khi thiết kế ứng dụng phức tạp như website thương mại điện tử, bạn cần quản lý user state để duy trì luồng hoạt động. Người dùng có thể thực hiện một chuỗi thao tác: thêm hàng vào giỏ, đặt hàng, chọn phương thức giao hàng và thanh toán. Họ cũng có thể truy cập qua nhiều kênh và chuyển thiết bị, chẳng hạn thêm hàng bằng điện thoại rồi hoàn tất checkout và thanh toán trên laptop. Để hỗ trợ tình huống này, cần lưu bền vững hoạt động của người dùng giữa các thiết bị và giữ state cho đến khi giao dịch hoàn tất. Thiết kế kiến trúc và triển khai ứng dụng vì vậy phải tính đến việc quản lý user session.

Để lưu user state bền vững mà vẫn giữ ứng dụng stateless, thông tin user session cần nằm trong một tầng lưu trữ bền vững, chẳng hạn cơ sở dữ liệu NoSQL. Nhiều web server hoặc microservice có thể cùng sử dụng user state này.

Theo cách truyền thống, ứng dụng monolithic sử dụng kiến trúc stateful: thông tin user session nằm trên server thay vì trong cơ sở dữ liệu bên ngoài.

Điểm khác biệt chính giữa hai cách thiết kế nằm ở cách lưu session. Ở ứng dụng stateful, session được lưu cục bộ trên server nên khó chia sẻ với server khác. Điều này gây khó khăn khi mở rộng và không phù hợp với kiến trúc microservices hiện đại: mọi request tiếp theo của cùng người dùng phải quay về server đã xử lý request đầu tiên. Khả năng mở rộng qua nhiều server hoặc instance vì thế bị hạn chế đáng kể. Với thiết kế stateless, server không giữ session cục bộ, nên bất kỳ server nào cũng xử lý được request, giúp ứng dụng linh hoạt và dễ mở rộng hơn. Lựa chọn phụ thuộc vào yêu cầu ứng dụng, cụ thể là cách cân bằng khả năng mở rộng với nhu cầu duy trì trải nghiệm cá nhân hóa, liên tục.

## Kiến trúc stateful

Trong ứng dụng stateful, server xử lý thông tin state. Khi người dùng đã kết nối với một server cụ thể, họ cần tiếp tục làm việc với server đó đến khi giao dịch hoàn tất. Có thể đặt load balancer phía trước ứng dụng, nhưng cần bật **sticky sessions**.

Sticky sessions bảo đảm mọi request thuộc một user session đều đến server đã xử lý request đầu tiên. Với ứng dụng stateful, cách này duy trì tính nhất quán của session, tránh mất dữ liệu session khi request tiếp theo bị chuyển sang server khác. Thay vì phân phối đều request giữa các server theo cách thông thường, chẳng hạn round-robin, load balancer đưa request của người dùng về server đang giữ session của họ.

Cách này duy trì session nhưng cũng tạo ra khó khăn: một server có thể bị quá tải bởi quá nhiều kết nối được duy trì lâu. Vì vậy, cần có cơ chế **session timeout** để session không chiếm tài nguyên server vô thời hạn.

Ứng dụng stateful thường khó **horizontal scaling** hơn vì state gắn với một server cụ thể. Cách này có thể đáp ứng khi số người dùng còn ít, nhưng ứng dụng web lớn cần mở rộng theo chiều ngang hiệu quả để đáp ứng nhu cầu và giữ độ trễ thấp.

## Kiến trúc stateless

Với cách tiếp cận stateless, thiết kế nên tập trung vào **shared session state**, vì đây là yếu tố cho phép horizontal scaling.

Hình dưới minh họa một ứng dụng web stateless trên AWS.

![Hình 7.2 – Kiến trúc ứng dụng stateless](hinh/7-2.jpg)

*Hình 7.2 – Kiến trúc ứng dụng stateless.*

Kiến trúc AWS này cung cấp môi trường an toàn, có tính sẵn sàng cao và có thể mở rộng cho ứng dụng ba tầng, triển khai qua hai **Availability Zone** để chịu lỗi. **Elastic Load Balancing** phân phối traffic giữa các cụm server **EC2**; **Auto Scaling** điều chỉnh số server theo nhu cầu. Tầng cơ sở dữ liệu sử dụng **Amazon RDS**, gồm **read replica** để mở rộng truy vấn và **standby instance** để failover, bảo đảm dữ liệu bền vững và tính sẵn sàng cao.

Nội dung tĩnh được lưu trên **Amazon S3** và phân phối hiệu quả qua **Amazon CloudFront**. **AWS Route 53** quản lý DNS để tối ưu việc định tuyến traffic của người dùng. Cấu hình này hỗ trợ khả năng phục hồi khi vận hành, hiệu quả chi phí và hiệu năng. Để ứng dụng loosely coupled và dễ mở rộng, toàn bộ user session được lưu bền vững trong cơ sở dữ liệu NoSQL như **Amazon DynamoDB**.

Session ID có thể được lưu phía client, chẳng hạn trong cookie. Kiến trúc này cho phép thêm server để mở rộng theo chiều ngang mà không mất user state. Nó giảm việc quản lý session cục bộ trên server, hỗ trợ tính nhất quán giữa các module và giảm lượng bộ nhớ sử dụng ở phía server.

Triển khai stateless có thể cần thêm thành phần cơ sở dữ liệu để lưu user session và một tầng truy xuất đúng session từ các server khác nhau. Thiết kế này giúp duy trì trải nghiệm người dùng nhất quán. Có thể xây dựng ứng dụng theo microservices và REST design patterns, triển khai service trong container, đồng thời sử dụng authentication và authorization để kết nối người dùng với server.

Các phần tiếp theo sẽ trình bày thêm về microservices và REST design patterns. Vì nhiều web server cùng truy cập thông tin user session tại một nơi lưu trữ chung, cần bảo đảm hiệu năng của data store không trở thành bottleneck.

---
[Trước: Serverless](02-serverless.md) · [Mục lục](README.md) · [Tiếp: Microservices](04-microservices.md)
