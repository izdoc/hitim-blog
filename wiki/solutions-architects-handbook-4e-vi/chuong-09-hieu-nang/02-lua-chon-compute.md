# Lựa chọn công nghệ để tối ưu hiệu năng — Compute

[Mục lục chương](README.md) · Trang PDF 431–441, đến trước mục “Making a storage choice”.

## Lựa chọn công nghệ để tối ưu hiệu năng

Trong các Chương 5, 6, 7 và 8, bạn đã tìm hiểu nhiều design pattern như microservice, event-driven, cache-based, stateless và Agentic AI. Tổ chức có thể kết hợp các pattern tùy nhu cầu thiết kế giải pháp. Cùng một bài toán kiến trúc có thể có nhiều cách tiếp cận, tùy workload. Khi đã chốt chiến lược và bắt đầu triển khai giải pháp, bước tiếp theo là tối ưu ứng dụng. Hãy thu thập số liệu bằng **load testing** và đặt mốc so sánh (**benchmark**) dựa trên yêu cầu hiệu năng của ứng dụng.

Tối ưu hiệu năng là quá trình cải tiến liên tục. Cần chú ý sử dụng tài nguyên hiệu quả ngay từ lúc thiết kế và tiếp tục sau khi ứng dụng ra mắt. Thay đổi về lưu lượng, hành vi người dùng và mục tiêu kinh doanh có thể làm thay đổi yêu cầu về throughput, latency và mức dịch vụ. Hãy giám sát hiệu năng và mức sử dụng tài nguyên theo các mục tiêu đó, rồi điều chỉnh năng lực xử lý hoặc kiến trúc khi cần. Bạn có thể chọn tài nguyên phù hợp với workload hoặc tinh chỉnh cấu hình ứng dụng và hạ tầng. Ví dụ, dùng database NoSQL để lưu **session state** và database quan hệ để lưu giao dịch.

Với analytics và báo cáo, bạn có thể giảm tải cho database production bằng cách nạp dữ liệu từ database ứng dụng vào **data warehouse** rồi tạo báo cáo từ đó.

Ở tầng máy chủ, có thể chọn **virtual machine (VM)** hoặc container. Bạn cũng có thể xây dựng và triển khai mã ứng dụng theo mô hình hoàn toàn serverless. Với mỗi cách tiếp cận và workload, hãy chọn tài nguyên phù hợp ở các tầng compute, storage, database và mạng. Phần sau bắt đầu từ compute.

## Lựa chọn compute

Sách dùng **compute** vì phần mềm có thể triển khai theo nhiều cách, ngoài việc chạy trên server do bạn quản lý. Nhà cung cấp public cloud như AWS có các dịch vụ serverless, trong đó họ quản lý server bên dưới. **AWS Lambda** là một dịch vụ **function-as-a-service (FaaS)**. Microsoft Azure có **Azure Functions** và GCP có **Cloud Run Functions**.

Nhiều tổ chức vẫn mặc định chọn server chạy máy ảo. Container ngày càng phổ biến khi nhu cầu tự động hóa và tận dụng tài nguyên tăng lên, nhất là khi triển khai microservice. Việc chọn server instance, container hay serverless phụ thuộc vào use case của ứng dụng.

### So sánh CPU, GPU, FPGA và ASIC

- **CPU (central processing unit)** là bộ xử lý chính của máy tính, thực hiện phần lớn thao tác xử lý dữ liệu và thường được gọi là bộ não của máy tính.
- **GPU (graphics processing unit)** là mạch chuyên dụng có thể thao tác nhanh trên bộ nhớ để tăng tốc tạo ảnh trong **frame buffer** trước khi đưa ra màn hình.
- **FPGA (field-programmable gate array)** là mạch tích hợp mà khách hàng hoặc nhà thiết kế có thể cấu hình sau khi sản xuất.
- **ASIC (application-specific integrated circuit)** là chip được thiết kế riêng cho một mục đích. Tùy workload, bạn có thể dùng một hoặc kết hợp nhiều loại bộ xử lý.

| Tiêu chí | CPU | GPU | FPGA | ASIC |
|---|---|---|---|---|
| Mục đích chính | Ứng dụng đa dụng | Xử lý đồ họa và các use case dữ liệu lớn | Phần cứng lập trình được cho tác vụ cụ thể | Mạch tích hợp thiết kế riêng cho ứng dụng cụ thể |
| Độ dễ lập trình | Dễ | Cần biết thư viện chuyên biệt như CUDA | Phức tạp, cần lập trình phần cứng | Không áp dụng vì phần cứng được thiết kế riêng |
| Đa nhiệm | Có | Hạn chế do thiết kế tập trung vào xử lý song song | Có, thông qua cấu hình lại | Không, chuyên cho một mục đích |
| Tính đa dụng | Cao | Trung bình | Trung bình, có thể cấu hình lại theo tác vụ | Thấp, dành riêng cho ứng dụng |
| Thước đo hiệu năng | GHz, tức hàng tỷ chu kỳ mỗi giây | TFLOP, tức hàng nghìn tỷ phép toán dấu phẩy động mỗi giây theo cách ghi trong bảng gốc | Thường ít dùng FLOPS để đo | Tối ưu theo mức tiêu thụ điện và hiệu năng |
| Cấu trúc lõi | Ít lõi lớn | Hàng nghìn lõi nhỏ | Các phần tử logic có thể cấu hình lại | Không áp dụng vì được thiết kế riêng |
| Xử lý song song | Hạn chế | Cao, hỗ trợ **Massively Parallel Processing (MPP)** | Hỗ trợ MPP theo cấu hình | Tối ưu cho ứng dụng cụ thể |
| Chi phí | Thấp | Cao hơn CPU | Cao hơn CPU và GPU, cần tùy chỉnh | Cao nhất do thiết kế riêng và chu kỳ phát triển dài |
| Mức tiêu thụ điện | Trung bình | Cao | Thấp | Tối ưu cho ứng dụng |
| Tính linh hoạt | Dùng cho nhiều ứng dụng | Phù hợp các ứng dụng nặng về tính toán | Có thể cấu hình lại nhưng cần công sức phát triển | Cố định, thay đổi phải thiết kế lại |
| Chu kỳ phát triển | Ngắn | Ngắn đến trung bình | Dài do cần tùy chỉnh | Dài nhất, cần thiết kế lại ở cấp phần cứng khi thay đổi |

*Bảng 9.1 — So sánh các loại bộ xử lý. Đây là các đặc điểm tổng quát theo bảng gốc.*

ASIC có thể đạt hiệu quả cao cho thao tác mà nó được thiết kế để thực hiện, với đánh đổi là chu kỳ phát triển dài và tính linh hoạt hạn chế. CPU rất linh hoạt và hỗ trợ nhiều loại workload.

CPU phổ biến trong tính toán đa dụng. GPU thường dùng cho workload tính toán song song nặng. FPGA hỗ trợ xử lý tùy chỉnh khi lợi ích xứng đáng với công sức phát triển. Các nhà cung cấp public cloud, trong đó có AWS, có instance hoặc dịch vụ sử dụng một số loại bộ xử lý này.

Khi chọn compute, hãy cân nhắc cả các dòng bộ xử lý cloud dựa trên **Arm** và các **AI accelerator**. Instance dùng **Graviton** có thể đem lại hiệu năng tốt hơn trên cùng mức chi phí nếu stack ứng dụng và các dependency hỗ trợ kiến trúc này. Để huấn luyện machine learning hoặc chạy inference cần throughput cao, GPU và các accelerator chuyên dụng như **AWS Trainium** và **AWS Inferentia** có thể phù hợp hơn. Hãy chạy benchmark với workload của chính bạn vì hiệu năng phụ thuộc vào đường thực thi mã, runtime, thư viện, hành vi mạng và kiểu truy cập dữ liệu.

Bạn cũng có thể gặp **accelerated processing unit (APU)**, kết hợp năng lực CPU và GPU trong cùng một gói phần cứng. Một số thiết kế **system-on-chip (SoC)** còn có **digital signal processor (DSP)** hoặc accelerator chuyên dụng khác để xử lý tín hiệu thời gian thực.

Container là một lựa chọn compute phổ biến, có thể giúp tận dụng tài nguyên bên trong máy ảo hiệu quả hơn.

## Làm việc với container

[Chương 6 — Các mẫu thiết kế kiến trúc giải pháp](../chuong-06-cac-mau-thiet-ke-kien-truc/README.md) đã trình bày lợi ích của triển khai bằng container. Container ngày càng trở thành cách triển khai phổ biến cho ứng dụng microservice phức tạp vì dễ tự động hóa, sử dụng tài nguyên hiệu quả và có nhiều nền tảng hỗ trợ.

Nhờ cách đóng gói dễ di chuyển, container là một lựa chọn phổ biến khi xây nền tảng không phụ thuộc một nhà cung cấp cloud (**cloud-agnostic**). Có thể triển khai container trong data center **on-premises** và quản lý qua cloud. Khi chuyển container từ on-premises lên cloud theo cách **relocation**, bạn vẫn có thể cần cấu hình riêng cho mạng, identity, storage hoặc nền tảng đích.

Container cũng hỗ trợ xây nền tảng **multi-cloud**. Các nhà cung cấp public cloud lớn có công cụ quản lý container xuyên môi trường. Ví dụ, **Amazon ECS Anywhere** cho phép chạy và quản lý workload container trên hạ tầng do khách hàng quản lý. Bản gốc cũng nêu **Google Kubernetes Engine (GKE)** khi nói về quản lý container trên on-premises và các nền tảng cloud khác.

### Docker

**Docker** là công nghệ container được dùng rộng rãi. Bạn có thể đóng gói ứng dụng và dependency vào container rồi chạy ở các môi trường hệ điều hành tương thích. Cách đóng gói dễ di chuyển giúp đơn giản hóa việc phát triển, kiểm thử và triển khai phần mềm.

Để tối ưu hiệu năng, cần xem xét kích thước image, thời gian khởi động, giới hạn CPU và bộ nhớ, vị trí đặt workload trên node, tín hiệu autoscaling và lời gọi mạng giữa các service. Image nhỏ có thể rút ngắn thời gian triển khai và giảm ảnh hưởng của **cold start**. Cấu hình **resource requests** và **resource limits** phù hợp giúp Kubernetes lập lịch workload dễ dự đoán hơn và tránh hiện tượng **noisy neighbor**, khi một workload dùng quá nhiều tài nguyên chung và ảnh hưởng đến workload khác.

Container Docker có thể hỗ trợ ứng dụng nhiều tầng. Chẳng hạn, bạn có thể chạy application server, message broker và các service hỗ trợ cạnh nhau bằng những Docker image riêng, rồi thiết lập kết nối giữa chúng. Các tầng có thể dùng phiên bản thư viện khác nhau mà vẫn chạy trên cùng máy. Database và các **stateful service** vẫn cần thiết kế riêng về storage, backup, availability và vòng đời.

Docker image có thể chuyển giữa các hệ thống qua mạng nội bộ hoặc Internet, chẳng hạn qua **Docker Hub**. Repository trên Docker Hub giúp quản lý và phân phối image. Nếu thay đổi image gây lỗi môi trường, có thể quay lại phiên bản hoạt động tốt, miễn là các thay đổi của ứng dụng và dữ liệu còn tương thích ngược.

Team phát triển xây ứng dụng, đóng gói cùng các dependency cần thiết thành container image, rồi chạy image trong container trên Docker host. Tương tự như lưu mã nguồn trong repository trên GitHub, nên lưu image trong **registry**. Docker Hub là registry công khai. Các nhà cung cấp cloud có registry riêng như **Amazon Elastic Container Registry (Amazon ECR)** và **Azure Container Registry**. Bạn cũng có thể vận hành private registry on-premises.

**Amazon Elastic Container Service (Amazon ECS)** điều phối container chạy trên Amazon EC2 hoặc AWS Fargate. Fargate cung cấp cách triển khai container theo mô hình serverless mà không cần cấp phát VM.

Ứng dụng doanh nghiệp phức tạp có thể có nhiều microservice trải trên nhiều container. Kubernetes giúp quản lý và điều phối chúng.

### Kubernetes

**Kubernetes** là hệ thống **container orchestration** dùng để quản lý nhiều container trên production. Container có thể chạy trên máy chủ vật lý hoặc máy ảo đóng vai trò **worker node**. Kubernetes điều phối hoạt động trong cluster và tự động hóa việc triển khai, mở rộng và quản lý ứng dụng container.

Kubernetes hỗ trợ **self-healing** bằng cách thay thế container không phản hồi khi ứng dụng gặp lỗi. Nó cũng hỗ trợ mở rộng theo chiều ngang (**horizontal scaling**) và triển khai theo chiến lược **blue-green deployment** để tránh gián đoạn. Kubernetes có thể phân phối lưu lượng vào giữa các container và quản lý việc sử dụng storage chung.

![Hình 9.4 — Docker và Kubernetes](hinh/9-4.jpeg)

*Hình 9.4 — Docker chạy container trên Node 1 và Node 2. Bên phải là Kubernetes Cluster (cụm Kubernetes). Hình dùng nhãn Master cho nút điều khiển và các nhãn Network (mạng), Etcd và Kubelet.*

Trong hình, Docker đóng gói và chạy từng thành phần, còn Kubernetes điều phối để các thành phần hoạt động cùng nhau. Kubernetes giúp tự động hóa triển khai và scaling, đồng thời quản lý kết nối giữa các worker node và workload. Bản gốc đối chiếu việc tự quản lý kết nối và xung đột địa chỉ khi chạy container trực tiếp với cách Kubernetes theo dõi các node đang chạy **Pod**. Các container trong cùng Pod dùng chung địa chỉ IP. **kubelet** là node agent chạy trên mỗi node, bảo đảm các container được khai báo trong Pod khởi động và tiếp tục chạy. Cụm dùng một kho key-value để lưu cấu hình.

> Ghi chú đối chiếu Hình 9.4. Sách đặt kubelet trong khối Master và đơn giản hóa việc cấp IP. Khi đọc hình, hãy phân biệt kubelet trên từng node, kho trạng thái etcd của control plane và phần cấp địa chỉ Pod do lớp mạng xử lý.

Kubernetes phức tạp khi tự vận hành. Các nhà cung cấp có lựa chọn quản lý riêng, chẳng hạn **Amazon Elastic Kubernetes Service (EKS)**, **Azure Kubernetes Service (AKS)** và **Google Kubernetes Engine (GKE)**. **OpenShift** là một bản phân phối Kubernetes của Red Hat, được cung cấp theo mô hình **Platform as a Service (PaaS)** như sách mô tả. Những lựa chọn này đơn giản hóa việc triển khai, mở rộng và quản lý cluster.

Container cô lập ứng dụng và đóng gói dependency trong khi dùng chung kernel của hệ điều hành host. Điều đó có thể giúp triển khai nhất quán hơn và tận dụng tài nguyên mà không cần hệ điều hành khách riêng cho từng ứng dụng. Với workload cần **ultra-low latency**, hãy benchmark toàn bộ môi trường triển khai. Dedicated host hoặc bare-metal host có thể hữu ích khi tranh chấp tài nguyên hay chi phí xử lý của hạ tầng ảnh hưởng mục tiêu độ trễ.

## Chọn serverless

Sự phổ biến của public cloud từ Amazon, Google và Microsoft giúp **serverless computing** trở thành một lựa chọn thực tế. Developer có thể tập trung vào mã, phát triển ứng dụng và giải quyết bài toán nghiệp vụ. Nền tảng đảm nhiệm việc cấp phát, cấu hình, mở rộng hạ tầng và quản lý server. **FaaS** là một mô hình thực thi serverless.

Bản gốc nêu AWS Lambda, Azure Functions và Google Cloud Functions làm ví dụ về FaaS. Với AWS Lambda, bạn có thể viết mã trong trình soạn thảo cloud và để Lambda quản lý hạ tầng chạy và mở rộng function. Có thể kết hợp AWS Lambda với endpoint trên **Amazon API Gateway** để xây kiến trúc event-based hoặc RESTful microservice.

Amazon API Gateway là dịch vụ được quản lý, cung cấp RESTful API và WebSocket API làm lớp tiếp nhận cho Lambda function. WebSocket hỗ trợ giao tiếp thời gian thực giữa các ứng dụng. Bạn cũng có thể chia microservice thành các tác vụ nhỏ để chúng mở rộng tự động và độc lập.

Chi phí FaaS thường tính dựa trên số request, quá trình thực thi và tài nguyên cấu hình. Năng lực được cấp sẵn và những dịch vụ kết nối vẫn có thể phát sinh chi phí khi không có request đang chạy. Các function có thể mở rộng độc lập và dùng tính năng availability do nền tảng quản lý. Việc điều phối hàng nghìn function và dự đoán chi phí khi mở rộng có thể khó. FaaS phù hợp với scheduled job, web request và xử lý message khi giới hạn thực thi và đặc điểm khởi động đáp ứng workload.

Khi thiết kế hiệu năng serverless, hãy xem xét cold start, mức bộ nhớ của function, logic khởi tạo, tái sử dụng kết nối downstream và giới hạn concurrency. Với API nhạy độ trễ, có thể dùng **provisioned concurrency** hoặc cơ chế tối ưu khởi động dành riêng cho runtime. Ví dụ, **AWS Lambda SnapStart** có thể giảm độ trễ khởi động của các runtime Java, Python và .NET được hỗ trợ bằng cách khôi phục môi trường thực thi đã khởi tạo từ snapshot. Cách này hữu ích với API tương tác và workload tăng đột biến, nơi chậm khởi động có thể ảnh hưởng trải nghiệm người dùng.

Việc chọn server instance, container hay serverless phụ thuộc yêu cầu ứng dụng, công nghệ tổ chức sử dụng, tốc độ đổi mới và đặc điểm phần mềm. Monolith có thể chạy trên VM, bare metal, container hoặc nền tảng serverless. Microservice có thể dùng container hoặc serverless. Ứng dụng event-driven cũng có thể dùng nhiều mô hình compute khác nhau. Hãy chọn theo hiệu năng đo được, khả năng vận hành, tính di động và chi phí.

---

[Phần trước — Nguyên tắc thiết kế hiệu năng](01-nguyen-tac-hieu-nang.md) · [Mục lục chương](README.md)

[Phần tiếp theo — Lựa chọn storage](03-lua-chon-storage.md), trang PDF 441.
