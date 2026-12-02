# Triển khai ứng dụng bằng container

[Chương 6](README.md) · Trang PDF 306–312

Mỗi ngôn ngữ và bộ công nghệ có thể đòi hỏi môi trường phần cứng, phần mềm khác nhau. Khi ứng dụng phải chạy trên nhiều nền tảng hoặc di chuyển giữa chúng, nhóm phát triển cần một đơn vị triển khai nhẹ, nhất quán và dễ mang sang môi trường mới. Cũng như container vận tải chuẩn hóa cách chuyên chở hàng, container phần mềm chuẩn hóa cách đóng gói ứng dụng. Docker cho phép đóng gói cấu trúc hệ thống tệp, tiến trình dịch vụ, thư viện và các thành phần phụ thuộc mà ứng dụng cần khi chạy.

Sự cách ly này giúp nhiều nhóm chạy ứng dụng khác nhau trên cùng hạ tầng phát triển hoặc tiền sản xuất mà ít xung đột môi trường. Máy ảo có hệ điều hành khách riêng. Container dùng cơ chế cách ly của nhân hệ điều hành, vì vậy nhiều ứng dụng có thể dùng chung hệ điều hành máy chủ mà mỗi ứng dụng vẫn có môi trường tệp, thư viện, phạm vi tiến trình và phần tài nguyên bộ nhớ riêng.

![Hình 6.12 – Triển khai ứng dụng bằng máy ảo và container](hinh/6-12.jpg)

**Đọc hình.** Đọc từ dưới lên: ở bên trái, máy vật lý chạy hệ điều hành chủ và lớp ảo hóa (hypervisor). Mỗi máy ảo có hệ điều hành khách, tệp thực thi, thư viện và một ứng dụng X, Y hoặc Z. Ở bên phải, lớp quản lý container như Docker nằm trên hệ điều hành chủ. Các bản sao ứng dụng sử dụng tệp thực thi và thư viện đã đóng gói.

Trong hình, một máy ảo có thể chạy nhiều ứng dụng, mỗi ứng dụng có môi trường thực thi riêng. Việc dùng chung nhân giúp container khởi động nhanh và tiết kiệm RAM. Image của container gồm nhiều lớp hệ thống tệp. Các image có thể dùng chung lớp chứa những tệp giống nhau, nhờ đó giảm dung lượng đĩa và thời gian tải.

## Lợi ích của container

Máy ảo đã cách ly ứng dụng khỏi phần cứng. Vậy tại sao cần thêm container? Một lý do là cùng một máy ảo có thể phục vụ nhiều ứng dụng trên các cổng khác nhau, tận dụng phần tài nguyên còn trống. Trên Linux, Docker dùng *namespace* để tách phạm vi mà tiến trình nhìn thấy và *control group* để quản lý tài nguyên.

![Hình 6.13 – Lớp container trong hạ tầng ứng dụng](hinh/6-13.jpg)

**Đọc hình.** Máy chủ vật lý chạy hệ điều hành chủ. Các ứng dụng nằm trong những container riêng, dùng môi trường thực thi container (container runtime) và chia sẻ nhân hệ điều hành (OS kernel).

Ví dụ, hai ứng dụng cần hai phiên bản Java khác nhau vẫn có thể chạy trên cùng máy. Mỗi container có Java và thư viện phù hợp với ứng dụng bên trong. Nhờ đó, khi tách ứng dụng thành các vi dịch vụ, chúng có thể chạy cạnh nhau trên một máy chủ.

- **Môi trường dễ di chuyển.** Nhóm đóng gói một lần và triển khai cùng image trên những nền tảng tương thích.
- **Chu kỳ phát triển và triển khai ngắn.** Sau khi sửa ứng dụng, nhóm có thể chạy lại nhanh. Thời gian khởi động thường tính bằng giây.
- **Một gói triển khai cho cả mã và phụ thuộc.** Mã, thư viện và các thành phần cần thiết đi cùng nhau qua các môi trường.
- **Nhiều phiên bản chạy đồng thời.** Các ứng dụng có yêu cầu phụ thuộc khác nhau vẫn dùng chung máy chủ.
- **Dễ tự động hóa.** Kịch bản quản lý và triển khai giúp giảm chi phí thao tác và rủi ro do con người.
- **Tận dụng tài nguyên và tăng độ sẵn sàng.** Có thể chạy nhiều bản sao của một vi dịch vụ và phân bổ chúng qua nhiều máy chủ.
- **Quản lý bảo mật theo nền tảng.** Các nhóm có thể áp dụng cơ chế bảo vệ chung ở lớp container cho nhiều ứng dụng.

## Triển khai và điều phối container

Với ứng dụng có nhiều vi dịch vụ, nhóm có thể xây image ở môi trường phát triển, đưa đúng image đó sang kiểm thử rồi phát hành lên sản xuất. Tính nhất quán đặc biệt có ích với đám mây lai. Các vi dịch vụ có nhu cầu tài nguyên thấp cũng có thể dùng chung máy để tiết kiệm chi phí.

Một số công việc chỉ cần môi trường tạm thời, chẳng hạn tác vụ xử lý hàng đợi hoặc công việc tích hợp liên tục (CI). Giữ máy chủ riêng luôn chạy cho chúng có thể lãng phí. Trong ví dụ của sách, nhóm dùng các công cụ như Docker và Kubernetes để đưa container lên máy chủ khi có việc và thu hồi khi công việc kết thúc. Docker phổ biến hóa định dạng image và quy trình phát triển. Kubernetes phụ trách lập lịch, mở rộng, kết nối mạng và quản lý container.

Trong sản xuất, doanh nghiệp có thể dùng Amazon ECS, Amazon EKS, Azure Kubernetes Service (AKS) hoặc Google Kubernetes Engine (GKE) để giảm việc vận hành. Kiến trúc sư vẫn phải thiết kế bảo mật, quản lý thông tin bí mật, chính sách mạng, giới hạn tài nguyên, khả năng quan sát và quy trình nâng cấp. Container hữu ích khi cần triển khai nhất quán qua môi trường phát triển, kiểm thử, sản xuất, đám mây lai và nhiều nhà cung cấp. Với AI, cùng cách đóng gói đó có thể dùng cho thành phần phục vụ mô hình, dịch vụ tạo embedding, tiến trình đánh giá và bộ chuyển đổi tích hợp.

![Hình 6.14 – Điều phối container bằng Amazon ECS](hinh/6-14.jpg)

**Đọc hình.** Lưu lượng từ Internet qua bộ cân bằng tải đến các tác vụ (task) trên các máy EC2. Mỗi máy trong hình chạy hai tác vụ có container và một ECS agent để giao tiếp với hệ thống điều phối.

Trong ví dụ, nhiều container chạy trên một máy ảo EC2. ECS quản lý cụm, giao tiếp với tác nhân trên máy và tự động hóa việc xếp lịch, mở rộng và vận hành. Bộ cân bằng tải phân phối yêu cầu đến các container. AWS cũng có EKS để quản lý container bằng Kubernetes. Đây là phần khái quát. Khi chọn nền tảng cho vi dịch vụ thực tế, cần khảo sát sâu hơn các lựa chọn triển khai.

## Xây dựng kiến trúc dùng container

Hãy chọn một khối lượng công việc để thí điểm, chẳng hạn một thành phần vi dịch vụ đang hoạt động. Triển khai nó bằng công cụ điều phối, xác định những điểm còn thiếu và nhu cầu vận hành, rồi mới lập chiến lược di chuyển cho phần còn lại. Ứng dụng vốn lưu tệp cục bộ hoặc gắn phiên người dùng với máy chủ cần được xử lý riêng để vẫn hoạt động khi container được thay thế.

Có thể chọn Docker, OpenShift hoặc Kubernetes tùy môi trường. Kubernetes là công cụ điều phối mã nguồn mở được sử dụng rộng rãi. Trên AWS có ECS cho các workload container và EKS cho Kubernetes. Lớp điều khiển (*control plane*) quản lý tập trung việc điều phối và tài nguyên. Phần chạy ứng dụng có thể là node tự quản lý, node do dịch vụ quản lý hoặc năng lực tính toán serverless như Fargate. Với EKS, AWS quản lý lớp điều khiển Kubernetes. Lớp này điều phối triển khai, theo dõi trạng thái và duy trì cấu hình mong muốn, giúp nhóm tập trung vào ứng dụng.

![Hình 6.15 – Chạy ứng dụng có trạng thái trên EKS và đưa phiên ra Redis](hinh/6-15.jpg)

**Đọc hình.** Sơ đồ trải trên hai vùng sẵn sàng trong VPC. Hai phía đều có subnet công cộng cho cân bằng tải và subnet riêng cho ứng dụng cùng dữ liệu. Hình vẽ ba container ở mỗi phía và một kho phiên ElastiCache for Redis dùng chung. Ở tầng dữ liệu, RDS có máy dự phòng ở vùng thứ hai. Bên ngoài VPC còn có Route 53, S3, CloudFront và người dùng.

Ví dụ dùng một dịch vụ Java hoặc .NET có phiên người dùng. Trong Amazon VPC, subnet công cộng chứa Application Load Balancer, còn các subnet riêng chứa ứng dụng và cơ sở dữ liệu. Bộ cân bằng tải đưa yêu cầu vào website chạy trong container. Cụm EKS có một nhóm node được quản lý để chạy nhiều container ứng dụng. Amazon ElastiCache dùng Redis lưu trạng thái phiên.

Vì phiên nằm ngoài từng container nên có thể tăng số bản sao ứng dụng mà người dùng vẫn truy cập được phiên của mình. Đưa phiên ra Redis có thể đòi hỏi sửa mã ứng dụng. Một số hệ thống cũ sẽ khó thực hiện thay đổi này.

[Đọc tiếp: Dữ liệu và độ sẵn sàng cao](08-co-so-du-lieu.md)
