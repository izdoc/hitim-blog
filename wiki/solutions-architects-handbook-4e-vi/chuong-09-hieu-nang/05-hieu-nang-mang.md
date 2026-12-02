# Cải thiện hiệu năng mạng

[Mục lục chương](README.md) · Trang PDF 452–458, đến trước mục “Performance considerations for mobile applications”.

Internet tốc độ cao đã phổ biến ở nhiều nơi, nên người dùng kỳ vọng có thể truy cập ứng dụng từ khắp thế giới. Thời gian phản hồi phụ thuộc vào tải request và khoảng cách từ người dùng đến server. Nếu hệ thống không xử lý request đủ nhanh, các request có thể dồn lại, chiếm hết tài nguyên và kéo hiệu năng toàn hệ thống xuống.

Để giảm **latency** (độ trễ), hãy mô phỏng vị trí và môi trường kết nối của người dùng để phát hiện điểm cần cải thiện. Dựa trên kết quả, bố trí server theo khu vực và thiết kế **caching** để giảm độ trễ mạng. Việc chọn giải pháp mạng phụ thuộc vào yêu cầu về tốc độ kết nối, **throughput** (thông lượng) và latency. Với ứng dụng toàn cầu, vị trí đặt tài nguyên ảnh hưởng trực tiếp đến tốc độ kết nối của người dùng. **Content Delivery Network (CDN)** có thể đưa nội dung cache được đến gần họ. Với request động, độ trễ vẫn có thể đến chủ yếu từ database ở xa, API bên thứ ba hoặc **model endpoint**.

Với ứng dụng toàn cầu, hãy cân nhắc triển khai **active-active** ở nhiều khu vực, tăng tốc lưu lượng toàn cầu (**global traffic acceleration**), kết thúc kết nối tại edge (**edge termination**) hoặc dùng kết nối riêng đến những hệ thống phụ thuộc quan trọng. Lựa chọn phụ thuộc vào vị trí người dùng, nơi được phép lưu dữ liệu và đoạn nào trên đường đi của request gây độ trễ lớn nhất. Nếu điểm chậm chính nằm ở database xa, API bên thứ ba chậm hoặc model endpoint ở khu vực khác, chỉ tối ưu DNS sẽ không giải quyết được vấn đề.

[Chương 6 — Các mẫu thiết kế kiến trúc giải pháp](../chuong-06-cac-mau-thiet-ke-kien-truc/README.md) đã giới thiệu cách dùng CDN để đưa dữ liệu đến gần người dùng trong mục kiến trúc dựa trên cache. Nhiều dịch vụ CDN có mạng lưới **edge location** rộng. Chúng phù hợp với ứng dụng phân phối nhiều nội dung tĩnh, chẳng hạn hình ảnh và video. Các ví dụ trong sách gồm Akamai, Cloudflare và Amazon CloudFront của AWS.

## Sử dụng edge computing

**Edge computing** là mô hình tính toán phân tán đưa việc xử lý và lưu dữ liệu đến gần nơi cần chúng. Cách này rút ngắn thời gian phản hồi và giảm lượng băng thông sử dụng. Tài nguyên edge có thể là thiết bị, gateway, dịch vụ edge của nhà cung cấp hoặc cơ sở hạ tầng nhỏ ở từng khu vực. Edge computing hữu ích khi latency, băng thông hoặc xử lý dữ liệu thời gian thực là yếu tố quan trọng, nhất là với ứng dụng có người dùng phân bố trên toàn cầu.

Giả sử Facebook, X hoặc TikTok có lượng truy cập tăng đột biến trong một sự kiện trực tiếp, chẳng hạn một trận đấu lớn hoặc thông báo từ người nổi tiếng. Trong mô hình tập trung, server có thể khó xử lý lượng request đổ về, khiến ứng dụng tải chậm hoặc gián đoạn. CDN có thể cache hình ảnh, đoạn video và tệp tĩnh đủ điều kiện ở gần người dùng. **Edge compute** có thể xử lý một số request tại đó nếu nền tảng và yêu cầu dữ liệu cho phép.

Ví dụ, khi người dùng ở Tokyo mở một mạng xã hội toàn cầu trong sự kiện đông người xem, **point of presence (PoP)** gần đó có thể trả hình ảnh, đoạn video hoặc tệp tĩnh từ cache, thay vì lấy từng nội dung từ **origin** ở xa. Với các **cache hit**, cách này giảm tải cho origin và rút ngắn thời gian phân phối. Các thao tác động, bảng tin cá nhân hóa, thao tác ghi và **cache miss** vẫn có thể cần đi đến dịch vụ khu vực hoặc trung tâm. Hãy đo toàn bộ đường đi của request trước khi kết luận mức cải thiện đến từ edge location.

Server edge của Akamai có thể tích hợp cơ chế chống **Distributed Denial of Service (DDoS)** và **Web Application Firewall (WAF)**. Các lớp bảo vệ này cần được cấu hình riêng để bảo vệ ứng dụng. Amazon CloudFront tích hợp với AWS và cũng cung cấp khả năng CDN và edge.

Edge computing còn được ứng dụng ở nhiều ngành khác. Trong xe tự hành, thiết bị edge xử lý dữ liệu cảm biến theo thời gian thực để đưa ra quyết định trong tích tắc, hỗ trợ an toàn giao thông. Trong hệ thống **IoT**, thiết bị thông minh có thể phân tích dữ liệu ngay tại chỗ để giảm độ trễ và tiết kiệm băng thông. Ví dụ, bộ điều nhiệt thông minh có thể điều chỉnh nhiệt độ theo dữ liệu cảm biến tại chỗ mà không phải liên lạc liên tục với server trung tâm.

Trong y tế, edge computing hỗ trợ theo dõi bệnh nhân từ xa. Thiết bị đeo có khả năng xử lý tại edge có thể phân tích dữ liệu sức khỏe theo thời gian thực và gửi cảnh báo cho nhân viên y tế hoặc bệnh nhân khi phát hiện bất thường, giúp can thiệp kịp thời.

Đưa việc xử lý đến gần nguồn dữ liệu và người dùng giúp cải thiện hiệu năng, khả năng phản hồi và mở rộng. Với ứng dụng triển khai toàn cầu, **DNS routing** là một cách khác để chọn endpoint phù hợp với vị trí người dùng.

## Xác định chiến lược DNS routing

Để phục vụ người dùng toàn cầu, bạn có thể triển khai ứng dụng ở nhiều khu vực địa lý. **DNS** phân giải tên miền thành địa chỉ của endpoint phù hợp với **routing policy** đã cấu hình. Sau đó, mạng truyền request đến endpoint đó. Ví dụ, khi bạn nhập `amazon.com` vào trình duyệt, DNS trả về địa chỉ của một endpoint Amazon. Trình duyệt dùng địa chỉ đó để gửi request.

AWS cung cấp dịch vụ DNS **Amazon Route 53** để quản lý tên miền và cấu hình routing policy theo nhu cầu ứng dụng. Bản gốc nêu các chính sách phổ biến sau.

- **Simple routing policy.** Dùng khi cần đưa lưu lượng đến một tài nguyên, chẳng hạn web server phục vụ một website cụ thể.
- **Failover routing policy.** Hỗ trợ tính sẵn sàng cao bằng cấu hình **active-passive failover**. Nếu ứng dụng ngừng hoạt động ở một khu vực, lưu lượng có thể tự động chuyển sang khu vực dự phòng.
- **Geolocation routing policy.** Định tuyến theo vị trí địa lý của người dùng, chẳng hạn chuyển người dùng ở một khu vực nhất định về endpoint dành cho khu vực đó.
- **Geoproximity routing policy.** Định tuyến dựa trên vị trí địa lý của các tài nguyên. Có thể đặt hệ số điều chỉnh (**bias**) để tăng hoặc giảm lưu lượng tới một tài nguyên.
- **Latency routing policy.** Khi ứng dụng chạy ở nhiều AWS Region, chọn Region có độ trễ đo được thấp nhất đối với vị trí người dùng trong số những Region đã cấu hình.
- **Weighted routing policy.** Chia lưu lượng theo trọng số để phục vụ **A/B testing**, triển khai theo từng bước hoặc phân phối tải. Bạn có thể chuyển một phần lưu lượng tới một khu vực và tăng dần tỷ lệ nếu thử nghiệm cho kết quả tốt.

Trong các cấu hình được hỗ trợ, có thể kết hợp **Route 53 health check** với routing policy để tránh trả về endpoint đang gặp lỗi. Route 53 được thiết kế với tính sẵn sàng cao. Việc giảm thiểu DDoS cần nhiều lớp kiểm soát phù hợp với ứng dụng và **threat model**.

Sau khi DNS trả về địa chỉ, request thường đi tới **load balancer**, nơi lưu lượng được phân phối tới các server trong cluster.

## Áp dụng load balancer

**Load balancer** phân phối lưu lượng giữa các server để phục vụ nhiều kết nối đồng thời, cải thiện độ tin cậy và giảm độ trễ ứng dụng. Có thể triển khai dưới dạng thiết bị vật lý, phần mềm hoặc dịch vụ được quản lý. Khi chọn, hãy cân nhắc giao thức, cách định tuyến, quy mô, health check, cách xử lý kết nối, bảo mật và khả năng quan sát (**observability**).

- **Layer 4 load balancer (network load balancer).** Định tuyến kết nối theo thông tin tầng vận chuyển và tầng mạng, chẳng hạn địa chỉ IP, cổng và giao thức. Việc không áp dụng quy tắc định tuyến theo nội dung HTTP có thể giảm công xử lý so với Layer 7. Năng lực xử lý và giới hạn kết nối tùy sản phẩm và cấu hình.
- **Layer 7 load balancer (application load balancer).** Hiểu giao thức ứng dụng như HTTP và có thể định tuyến dựa trên thuộc tính của request, chẳng hạn **HTTP header**, **URI path** và **content type**. Cách này hỗ trợ quy tắc linh hoạt hơn và cần thêm công xử lý request. Khả năng chuyển request đến container, function hoặc target khác tùy sản phẩm.

Tùy môi trường, bạn có thể dùng load balancer phần cứng của F5 hoặc Cisco, hay phần mềm như NGINX. **AWS Elastic Load Balancing** cung cấp dịch vụ load balancer được quản lý. **Application Load Balancer (ALB)** hoạt động ở Layer 7 và **Network Load Balancer (NLB)** hoạt động ở Layer 4.

Load balancer cải thiện tính sẵn sàng bằng cách chuyển request đến các target đang hoạt động tốt. Bảo mật vẫn cần cơ chế riêng. Load balancer cũng có thể phối hợp với autoscaling để phân phối lưu lượng khi thêm hoặc bớt tài nguyên.

## Áp dụng autoscaling

[Chương 3 — Các nguyên tắc thiết kế kiến trúc giải pháp](../chuong-03-nguyen-tac-thiet-ke-kien-truc/README.md) đã giới thiệu **predictive autoscaling** (dựa trên dự báo) và **reactive autoscaling** (phản ứng với tải thực tế) trong mục thiết kế để mở rộng. Autoscaling trở nên phổ biến nhờ tính linh hoạt của cloud. Hạ tầng cloud có thể nhanh chóng tăng hoặc giảm năng lực của nhóm server theo nhu cầu người dùng và mức dùng tài nguyên.

Với nền tảng public cloud như AWS, bạn có thể áp dụng autoscaling ở các tầng kiến trúc. Ở **presentation layer**, có thể điều chỉnh số web server dựa trên số request. Ở **application layer**, có thể dựa vào mức sử dụng CPU và bộ nhớ của server. Nếu biết trước khi nào lưu lượng tăng, có thể dùng **scheduled scaling** (mở rộng theo lịch). Ở tầng database, sách nêu Amazon Aurora Serverless và Microsoft Azure SQL Database làm ví dụ cho database quan hệ. Với NoSQL như Amazon DynamoDB, có thể điều chỉnh tự động theo năng lực throughput.

Với một nhóm server, hãy đặt năng lực **tối thiểu (minimum)**, **mong muốn (desired)** và **tối đa (maximum)** theo workload và giới hạn chi phí. Hình 9.6 minh họa một cấu hình.

![Hình 9.6 — Cấu hình autoscaling](hinh/9-6.jpeg)

| Nhãn trong hình | Ý nghĩa |
|---|---|
| Users | Người dùng gửi request từ web, mobile hoặc API. |
| Load balancer | Định tuyến lưu lượng và kiểm tra tình trạng instance. |
| Auto Scaling group | Duy trì năng lực mong muốn và áp dụng các quy tắc scaling. |
| Capacity configuration / Current fleet | Tối thiểu 2, mong muốn 3, tối đa 5 instance. Nhóm hiện tại có 3 web server. |
| Scale out | CPU vượt 50% thì thêm instance, tối đa 5. |
| Scale in | CPU dưới 20% thì giảm số instance, tối thiểu 2. |
| Replace unhealthy | Khởi chạy instance thay thế nếu instance cũ không qua health check. |
| Scheduled scaling | Tăng năng lực trước các giờ cao điểm đã biết. |

*Hình 9.6 — Cấu hình autoscaling minh họa.*

Trong ví dụ, hệ thống có ba web server instance đang chạy. Khi mức sử dụng CPU vượt 50%, nhóm có thể tăng lên tối đa năm instance. Nếu mức sử dụng CPU xuống dưới 20%, nhóm có thể giảm dần về hai instance. Việc tăng giảm còn phụ thuộc vào các kỳ đánh giá (**evaluation period**), thời gian khởi động ổn định (**warm-up**) và thời gian chờ giữa các lần điều chỉnh (**cooldown**). Nếu một instance gặp lỗi khiến năng lực phục vụ thấp hơn mức mong muốn, load balancer có thể ngừng chuyển request mới đến instance đó. Sau đó, autoscaling group thay thế instance để khôi phục năng lực mong muốn.

Autoscaling cần giới hạn kiểm soát (**guardrails**) vì thêm năng lực có thể làm tăng chi phí hoặc chuyển điểm nghẽn sang database hay dịch vụ bên ngoài. Trong một cuộc tấn công DDoS, autoscaling có thể còn làm tăng chi phí. Hãy dùng ngân sách, quota, **rate limit**, quy tắc WAF và cơ chế bảo vệ DDoS cùng với các scaling policy. Chương 10 (*Security Considerations*) sẽ trình bày thêm về các cơ chế này.

Các thành phần mạng trên giúp tối ưu lưu lượng theo vị trí người dùng và nhu cầu ứng dụng. Vì thiết bị di động ngày càng là kênh sử dụng chính của nhiều ứng dụng, nên chủ động giám sát hiệu năng mobile để cải thiện trải nghiệm khách hàng.

---

[Phần trước — Lựa chọn database](04-lua-chon-database.md) · [Mục lục chương](README.md)

[Phần tiếp theo — Hiệu năng ứng dụng di động](06-hieu-nang-ung-dung-di-dong.md), trang PDF 458.
