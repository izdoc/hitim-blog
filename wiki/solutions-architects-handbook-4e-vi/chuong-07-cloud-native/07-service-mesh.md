# Service mesh pattern

> Nguồn: Chương 7, trang PDF 345–349. Các tên sản phẩm và mốc vòng đời bên dưới được giữ theo bản gốc.

Khi microservices phát triển qua nhiều team và môi trường, việc quản lý giao tiếp service-to-service, bảo mật, định tuyến traffic, retry và observability khó hơn. **Service mesh** hỗ trợ bằng cách chuyển một số vấn đề mạng dùng chung này từ application code sang tầng hạ tầng chuyên biệt.

Có thể hiểu service mesh là tầng giao tiếp nhất quán giữa các service. Thay vì mỗi team tự triển khai retry rule, cấu hình TLS, traffic policy và telemetry, mesh cung cấp cách quản lý thống nhất trên toàn ứng dụng.

Service mesh là tầng hạ tầng quản lý giao tiếp giữa các service trong ứng dụng cloud. Nó chuẩn hóa quản lý traffic, bảo mật và telemetry để team tập trung vào service logic. Các chức năng chính gồm:

- **Traffic management:** kiểm soát chi tiết traffic qua routing rule, retry, failover và fault injection.
- **Observability:** cung cấp góc nhìn sâu về ứng dụng thông qua trực quan hóa, tracing, monitoring và logging traffic giữa các service.
- **Security:** tự động mã hóa traffic giữa service bằng **mutual TLS (mTLS)**.
- **Policy enforcement:** định nghĩa và thực thi policy nhất quán cho mọi service, bất kể chúng chạy ở đâu.
- **Resilience:** hỗ trợ load balancing nâng cao, timeout và retry để ứng dụng có khả năng phục hồi tốt hơn.

Một cách triển khai phổ biến là **sidecar proxy**. Mỗi service instance đi cùng một proxy xử lý mọi giao tiếp mạng vào và ra service. Các proxy kết nối thành một mạng lưới, nên có tên “service mesh”.

## Một số giải pháp

Các giải pháp khác nhau về phạm vi, mô hình vận hành và nền tảng hỗ trợ:

- **Istio:** giải pháp toàn diện để kiểm soát giao tiếp service-to-service. Developer có thể định nghĩa routing rule và policy chi tiết, triển khai retry, circuit breaker và quan sát luồng traffic. Khả năng thực thi policy và thu thập metric hỗ trợ bảo mật, giám sát giao tiếp, cải thiện độ tin cậy và hiệu năng mạng.
- **Linkerd:** service mesh mã nguồn mở tập trung vào sự đơn giản và hiệu năng. Nó cung cấp service discovery, routing, xử lý lỗi và khả năng quan sát cho hạ tầng ứng dụng hiện đại. Thiết kế nhẹ, dễ cài đặt, chiếm ít tài nguyên, phù hợp với team muốn áp dụng mesh mà không tăng nhiều overhead.
- **AWS App Mesh:** managed service mesh để kiểm soát giao tiếp giữa các AWS service. Theo bản gốc, AWS App Mesh đã đến ngày kết thúc hỗ trợ được công bố là **30/09/2026**. Không sử dụng cho thiết kế mới; chuyển các thành phần còn phụ thuộc sang giải pháp được hỗ trợ.
- **Consul Connect:** thuộc HashiCorp Consul, tập trung bảo mật giao tiếp service-to-service bằng TLS tự động và authorization dựa trên identity. Thiết kế không phụ thuộc nền tảng, cung cấp cách thống nhất để bảo mật và cấu hình giao tiếp giữa service. Chỉ service được cấp quyền mới có thể giao tiếp, qua đó giảm rủi ro từ các mối đe dọa nội bộ.

Service mesh có thể cải thiện giao tiếp, bảo mật và observability, nhưng cũng bổ sung các thành phần cần vận hành và giám sát. Trước khi áp dụng, cần cân nhắc lợi ích với chi phí hiệu năng, kỹ năng vận hành và công sức bảo trì mà ứng dụng đòi hỏi.

## Ví dụ checkout thương mại điện tử

Khách xem danh mục sản phẩm rồi đặt hàng. Order service cần gọi cart service; cart service gọi inventory service để giữ hàng. Với thiết kế đơn giản, các service gọi trực tiếp nhau. Khi số lượng tăng, giao tiếp trực tiếp khó bảo mật, giám sát và kiểm soát hơn.

![Hình 7.5 – Service mesh thương mại điện tử kiểu cũ sử dụng AWS App Mesh](hinh/7-5.jpg)

*Hình 7.5 – Mô hình service mesh thương mại điện tử kiểu cũ sử dụng AWS App Mesh.*

Trong sơ đồ App Mesh kiểu cũ này, **Amazon Fargate** là engine serverless cho container computing, tương thích **Amazon Elastic Container Service (ECS)** và **Amazon Elastic Kubernetes Service (EKS)**. Nếu đang duy trì thiết kế dựa trên App Mesh, cần tính đến việc kết thúc hỗ trợ đã công bố và đánh giá phương án chuyển đổi. Các bước sau mô tả pattern ở mức khái niệm:

1. **Tạo Fargate service:** định nghĩa các microservice User, Order, Payment, Product Catalog và Authentication thành Fargate service trên EKS, với các task definition cần thiết.
2. **Thiết lập tầng giao tiếp:** với workload App Mesh hiện có, tạo mesh làm ranh giới logic của service traffic. Với workload mới, đánh giá các lựa chọn AWS và Kubernetes-native hiện hành trước khi chọn tầng giao tiếp.
3. **Định nghĩa service identity và traffic target:** App Mesh dùng virtual node. Nền tảng khác có thể biểu diễn khái niệm tương tự bằng service, route, listener, gateway hoặc cấu hình service discovery.
4. **Tạo routing rule:** định nghĩa cách traffic đi giữa các phiên bản service, môi trường hoặc giai đoạn triển khai.
5. **Cấu hình service discovery:** bảo đảm mỗi service tìm được và giao tiếp với đúng target service qua nền tảng đã chọn.
6. **Triển khai thành phần giao tiếp:** một số mesh dùng sidecar proxy như **Envoy**. Những cách tiếp cận mới hơn có thể dùng proxyless hoặc giao tiếp do hạ tầng quản lý. Chọn mô hình phù hợp nhu cầu vận hành và hiệu năng.
7. **Monitoring và logging:** dùng **AWS CloudWatch** và **AWS X-Ray** theo dõi traffic qua mesh.

Với thiết kế AWS mới, hãy đánh giá các lựa chọn như **Amazon ECS Service Connect**, **Amazon VPC Lattice**, mesh Kubernetes-native như **Istio**, **Linkerd**, cùng tính năng mạng riêng của nền tảng. Lựa chọn phụ thuộc runtime platform, kỹ năng vận hành, yêu cầu bảo mật và thời gian chuyển đổi.

Service mesh có thể cải thiện giao tiếp, bảo mật và observability khi lợi ích xứng đáng với chi phí vận hành. Phần tiếp theo xem xét cách reactive architecture hỗ trợ phục hồi và duy trì khả năng phản hồi trong hệ thống quy mô lớn.

---
[Trước: Fan-out/fan-in](06-fan-out-fan-in.md) · [Mục lục](README.md) · [Tiếp: Reactive architecture](08-reactive.md)
