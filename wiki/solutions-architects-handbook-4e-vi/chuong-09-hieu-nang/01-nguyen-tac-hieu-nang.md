# Nguyên tắc thiết kế kiến trúc hiệu năng cao

[Mục lục chương](README.md) · Trang PDF 422–431, đến trước mục “Technology selection for performance optimization”.

**Performance efficiency** tập trung vào cách dùng hạ tầng và tài nguyên để đáp ứng nhu cầu thay đổi. Khi thiết kế giải pháp, bạn cần xây dựng hệ thống đáp ứng yêu cầu hiện tại và có thể mở rộng hoặc phát triển mà không bị suy giảm hiệu năng không cần thiết. Dưới đây là các nguyên tắc chính để tối ưu hiệu năng của workload.

## Xác định mục tiêu hiệu năng và độ trễ

Trước khi tinh chỉnh server, database, mạng hoặc model, hãy xác định hiệu năng tốt có nghĩa là gì đối với workload. Trang checkout dành cho khách hàng, tác vụ báo cáo nội bộ và trợ lý hỗ trợ dùng AI cần các mục tiêu latency khác nhau. Chẳng hạn, với ứng dụng tương tác trực tiếp với người dùng, bạn có thể đặt mục tiêu trang phản hồi trong dưới 2 giây khi lưu lượng bình thường và xác định rõ mức hiệu năng chấp nhận được khi lưu lượng đạt đỉnh. Với batch analytics pipeline, throughput và thời gian hoàn thành có thể quan trọng hơn latency tương tác.

Trong đợt khuyến mãi, nhà bán lẻ có thể đặt mục tiêu xử lý thành công 99,9% yêu cầu checkout hợp lệ mà không gặp lỗi nền tảng và xác nhận đơn trong vòng ba giây. Chậm trễ lúc đó có thể khiến doanh nghiệp mất đơn hàng. Một ngân hàng có thể cần báo cáo rủi ro chạy qua đêm sẵn sàng trước khi phiên giao dịch bắt đầu, ngay cả khi mỗi truy vấn riêng lẻ đã chạy nhanh. Hãy chuyển các nhu cầu này thành mục tiêu mức dịch vụ có thể đo được (**service-level objective**, SLO). Nếu có cam kết theo hợp đồng, hãy đưa chúng vào thỏa thuận mức dịch vụ (**service-level agreement**, SLA). Những mục tiêu đó giúp xác định phần nào của kiến trúc cần cải thiện.

Hãy phân bổ **latency budget** (ngân sách độ trễ) cho từng bước trong hành trình người dùng. Ngân sách có thể gồm thời gian tra cứu **Domain Name System (DNS)**, thương lượng **Transport Layer Security (TLS)**, truyền qua mạng, xử lý ở load balancer, thực thi ứng dụng, truy vấn database, tra cứu cache, gọi **application programming interface (API)** bên ngoài và hiển thị phản hồi. Với tính năng generative AI, hãy tính cả thời gian retrieval, dựng prompt, model inference, streaming phản hồi và hậu xử lý. Cách này giúp tập trung vào những bước trên **critical path** mà việc tối ưu thật sự cải thiện trải nghiệm người dùng.

## Giảm độ trễ

Latency ảnh hưởng đáng kể đến mức độ sử dụng sản phẩm vì người dùng kỳ vọng ứng dụng phản hồi nhanh. Để sản phẩm phát triển, bạn cần cung cấp dịch vụ hiệu quả và tin cậy dù người dùng ở đâu. Trong mạng, latency đo thời gian một gói dữ liệu đi từ điểm này đến điểm khác. Từ góc nhìn người dùng, đó là khoảng chờ từ lúc thực hiện thao tác đến khi thấy phản hồi trên thiết bị hoặc hệ thống.

Độ trễ chịu ảnh hưởng của khoảng cách vật lý giữa client và server, tốc độ của môi trường truyền dẫn như cáp quang hoặc tín hiệu không dây, và lưu lượng mạng. Người dùng mong đợi độ trễ thấp ở các ứng dụng thời gian thực như tìm kiếm, checkout hoặc chat. Chậm trễ có thể làm giảm tương tác, và vị trí của người dùng cũng có thể ảnh hưởng đến thời gian phản hồi.

Khi bạn nhấp một liên kết hoặc bấm nút trên website, thiết bị gửi request đến server. Server có thể nằm cùng thành phố hoặc ở nửa bên kia thế giới. Thời gian bạn phải chờ gồm thời gian request đến server, server xử lý và phản hồi quay về. Mục tiêu là giữ thời gian phản hồi trong giới hạn người dùng chấp nhận được.

Giả sử thông điệp đi từ thiết bị đến server mất 600 mili giây (ms). Nguyên nhân có thể là khoảng cách truyền hoặc việc đi qua các thiết bị trung gian như router và switch. Nếu xử lý ở server và truyền phản hồi về mất thêm 900 ms, tổng độ trễ là 1,5 giây (1.500 ms). Đây là ví dụ đơn giản. Trong hệ thống thực tế, hãy đo riêng thời gian truyền mạng chiều đi, thời gian xử lý và chờ hàng đợi, rồi thời gian truyền mạng chiều về.

![Hình 9.1 — Độ trễ request–response trong mô hình client–server](hinh/9-1.jpeg)

*Hình 9.1 — Client (máy khách) gửi request đến Server (máy chủ) trong 600 ms. Xử lý và trả phản hồi mất thêm 900 ms theo ví dụ.*

Ứng dụng phục vụ người dùng toàn cầu cần kết nối Internet. Người dùng kỳ vọng hiệu năng nhất quán ở mọi vị trí, dù việc truyền dữ liệu qua mạng giữa các khu vực trên thế giới luôn mất thời gian.

Môi trường truyền dẫn, số chặng định tuyến (**routing hops**), tắc nghẽn và khoảng cách lan truyền đều có thể gây network latency. Doanh nghiệp thường dùng kết nối cáp quang riêng giữa mạng nội bộ và cloud để đường truyền dễ dự đoán hơn. **Content delivery network (CDN)** có thể lưu nội dung phù hợp như ảnh và video gần người dùng. Các điểm **edge** cũng có thể chạy một số workload gần nhóm người dùng.

Độ trễ còn phát sinh ở các thành phần khác. Ở tầng hạ tầng, máy chủ compute có thể chậm do tranh chấp tài nguyên CPU (**CPU contention**), áp lực bộ nhớ, chi phí xử lý của ảo hóa hoặc I/O chậm. **Storage latency** là thời gian để hoàn tất một lần đọc hoặc ghi. HDD có độ trễ cơ học, còn **solid-state drive (SSD)** thường có độ trễ thấp hơn khi truy cập ngẫu nhiên. Khi chọn storage, hãy so sánh latency đo được, IOPS, throughput, độ bền dữ liệu và chi phí theo cách ứng dụng truy cập dữ liệu.

Ở tầng database, độ trễ có thể đến từ đọc ghi chậm, điểm nghẽn phần cứng, truy vấn kém hiệu quả, lock hoặc khoảng cách mạng. Indexing, partitioning, read replica, caching và điều chỉnh truy vấn đều có thể hữu ích. Hãy kiểm thử từng lựa chọn với workload thực tế.

Latency và throughput ảnh hưởng lẫn nhau nhưng đo hai khía cạnh khác nhau và không phải lúc nào cũng tỷ lệ thuận. Latency thấp có thể giúp một tác vụ hoàn thành sớm hơn. Throughput còn phụ thuộc vào năng lực xử lý, concurrency, kích thước request và giới hạn của hệ thống downstream.

## Tăng thông lượng

**Network throughput** là lượng dữ liệu được truyền thành công qua mạng trong một khoảng thời gian. Chỉ số này cho biết mạng hoạt động ra sao ở một điều kiện và mức tải cụ thể. Nó chịu ảnh hưởng của **bandwidth** (băng thông), chất lượng kết nối và giao thức truyền dữ liệu. Bandwidth xác định lượng dữ liệu tối đa mà mạng có thể truyền trong một đơn vị thời gian.

Latency thấp nghĩa là một request hoặc gói tin riêng lẻ hoàn tất nhanh. Throughput cao nghĩa là nhiều công việc được hoàn thành hơn hoặc nhiều dữ liệu được truyền hơn trong cùng khoảng thời gian. Có thể hình dung các làn cao tốc là đường truyền mạng và ô tô là gói tin. Giả sử hai thành phố nối với nhau bằng đường cao tốc 16 làn. Tắc đường, đóng làn hoặc tai nạn có thể khiến xe đến muộn. Latency tương ứng với thời gian một xe đi từ thành phố này đến thành phố kia. Throughput tương ứng với số xe đến đích trong một khoảng thời gian. Lỗi và tắc nghẽn khiến mạng khó dùng hết bandwidth.

Network throughput thường được đo bằng bit mỗi giây (**bps**). Hình dưới minh họa dữ liệu truyền giữa client và server.

![Hình 9.2 — Thông lượng mạng](hinh/9-2.jpeg)

*Hình 9.2 — Client (máy khách), Message Packet (gói tin) và Server (máy chủ).*

**Storage throughput** cho biết tốc độ đọc dữ liệu từ thiết bị lưu trữ hoặc ghi dữ liệu vào đó. Chỉ số này thường được đo bằng MB/s và chịu ảnh hưởng của **input/output operations per second (IOPS)**, kích thước mỗi thao tác I/O, kiểu truy cập, độ sâu hàng đợi (**queue depth**) và giới hạn của thiết bị hoặc giao diện.

```text
Throughput (MiB/s) = (Kích thước I/O trung bình tính bằng byte × IOPS) / (1024 × 1024)
```

- **Kích thước I/O trung bình** là số byte trung bình mỗi lần đọc hoặc ghi. Giá trị này tùy workload. Database có thể dùng I/O nhỏ hơn workload streaming các tệp lớn.
- **IOPS** là số thao tác đọc hoặc ghi mà storage hoàn tất trong một giây. Giá trị thực tế phụ thuộc vào thiết bị, kiểu truy cập, queue depth và workload.
- **Throughput (MiB/s)** ước tính lượng dữ liệu đi vào hoặc ra khỏi storage mỗi giây từ IOPS và kích thước I/O trung bình.

Chia cho 1.024², tức 1.048.576, cho kết quả theo **MiB/s**. Một số dịch vụ lưu trữ hiển thị đơn vị này là **MB/s**. Hãy kiểm tra cách dịch vụ định nghĩa đơn vị trước khi so sánh số liệu.

Với 20.000 IOPS và kích thước I/O trung bình 4 KB, ví dụ trong sách tính theo 1 KB bằng 1.024 byte.

1. Đổi kích thước I/O sang byte: 4 × 1.024 = 4.096 byte.
2. Dùng công thức throughput theo MiB/s, lấy kích thước I/O nhân IOPS rồi chia cho 1.048.576.
3. Thay số: (4.096 × 20.000) / 1.048.576 = 81.920.000 / 1.048.576 = **78,125 MiB/s**.

Đây là giới hạn trên theo lý thuyết. Kết quả đo được có thể thấp hơn nếu thiết bị, giao diện, queue depth hoặc kiểu truy cập trở thành điểm nghẽn.

Ở cấp hệ điều hành, các chỉ số về storage, mạng, bộ nhớ và scheduler giúp xác định tài nguyên đang giới hạn throughput. Ở cấp database, có thể đo số giao dịch xử lý được mỗi giây. Ở cấp ứng dụng, có thể đếm số request hoặc job hoàn thành mỗi giây. Quản lý bộ nhớ, **garbage collection** và cách dùng cache đều có thể ảnh hưởng đến kết quả. Ngoài latency, throughput và bandwidth, concurrency cũng tác động đến hiệu năng ở nhiều tầng kiến trúc.

## Xử lý đồng thời (concurrency)

**Concurrency** cho phép ứng dụng xử lý tiến độ của nhiều tác vụ trong cùng một khoảng thời gian, thay vì chờ tác vụ trước hoàn tất mới bắt đầu tác vụ sau. Các tác vụ có thể thực thi xen kẽ trên một bộ xử lý hoặc chạy cùng lúc trên nhiều bộ xử lý. Điều này quan trọng với ứng dụng web phục vụ nhiều người dùng và workload xử lý khối lượng dữ liệu lớn. Dùng đúng cách giúp tận dụng tài nguyên tốt hơn, cải thiện thời gian phản hồi, throughput và khả năng mở rộng.

**Parallelism** (xử lý song song) cho phép nhiều thao tác thực sự chạy cùng lúc trên các bộ xử lý hoặc lõi khác nhau. Ví dụ, CPU một lõi có thể chuyển nhanh giữa các tác vụ để xử lý đồng thời. Với CPU nhiều lõi hoặc hệ thống phân tán, các phần công việc có thể chạy song song. Chia công việc nặng về tính toán thành các phần nhỏ có thể chạy độc lập giúp rút ngắn thời gian xử lý. Các ứng dụng xử lý tập dữ liệu lớn, tính toán phức tạp hoặc có thể chia thành những đơn vị độc lập được hưởng lợi về throughput và hiệu quả.

Trong Hình 9.3, concurrency giống giao lộ có đèn tín hiệu điều phối bốn hướng. Khi xe một hướng đang đi qua phần đường dùng chung, xe các hướng khác phải chờ. Parallelism giống các làn riêng, nơi nhiều xe có thể đi cùng lúc mà không cản nhau.

![Hình 9.3 — Concurrency và parallelism](hinh/9-3.jpeg)

*Hình 9.3 — Parallelism (xử lý song song) ở trên, concurrency (xử lý đồng thời) ở dưới.*

Database là thành phần trọng tâm của thiết kế kiến trúc và phải đáp ứng nhiều request đồng thời. Việc này phức tạp hơn khi một người đang đọc bản ghi trong lúc người khác cập nhật nó. Trong tình huống này, database cần đảm bảo người đọc chỉ thấy dữ liệu đã lưu hoàn chỉnh và thay đổi được **commit** trước khi người khác cập nhật bản ghi đó.

Concurrency chỉ cải thiện hiệu năng khi các hệ thống downstream chịu được tải. Nếu mọi request lập tức gọi database, payment gateway, search service hoặc model endpoint, hệ thống có thể chậm hơn khi lưu lượng tăng. **Backpressure** giúp giảm tốc độ nhận việc, đưa việc vào hàng đợi, từ chối request ưu tiên thấp hoặc chủ động giảm tải trước khi dependency gặp sự cố.

Ví dụ, nền tảng thương mại điện tử có thể nhận hàng nghìn order event trong đợt flash sale. Thay vì xử lý đồng bộ mọi tác vụ downstream, nền tảng có thể đưa cập nhật tồn kho, email xác nhận, cập nhật đề xuất sản phẩm và analytics event vào queue hoặc stream. Cách này bảo vệ luồng checkout và cho phép công việc chạy nền mở rộng độc lập. Agentic AI workflow cũng dùng nguyên tắc tương tự, với queue depth, giới hạn concurrency, timeout và retry policy để kiểm soát tool call và retrieval job.

## Áp dụng caching

Ở mục kiến trúc dựa trên cache trong [Chương 6 — Các mẫu thiết kế kiến trúc giải pháp](../chuong-06-cac-mau-thiet-ke-kien-truc/README.md), bạn đã tìm hiểu cách dùng **caching** ở nhiều tầng. Ngoài cache engine bên ngoài và công nghệ như CDN, hầu hết thành phần ứng dụng và hạ tầng đều có cơ chế cache riêng. Tận dụng cache ở từng tầng có thể giảm latency và cải thiện hiệu năng.

Ở cấp server, CPU có cache phần cứng để giảm thời gian truy cập bộ nhớ chính. CPU cache gồm **instruction cache** và **data cache**. Data cache giữ bản sao dữ liệu thường dùng. Ở tầng đĩa, hệ điều hành quản lý **page cache**, còn CPU cache do phần cứng quản lý. Page cache dùng một phần RAM đang rảnh để lưu dữ liệu thường dùng từ storage thứ cấp như HDD hoặc SSD, nhờ vậy truy cập nhanh hơn.

Trong ứng dụng cloud, có thể dùng CDN cache cho nội dung tĩnh và bán tĩnh, edge cache cho người dùng toàn cầu, application cache cho các tra cứu nghiệp vụ lặp lại, database cache cho các truy vấn thường dùng, và semantic cache hoặc prompt cache cho workload generative AI. Ví dụ, trang chi tiết sản phẩm có thể cache ảnh ở CDN, thuộc tính sản phẩm ở application cache, kết quả đọc tồn kho với **time-to-live (TTL)** ngắn và các bản tóm tắt sản phẩm do AI tạo qua prompt cache hoặc response cache nếu quy tắc nghiệp vụ cho phép.

Database engine và database service có thể cache trang dữ liệu, kế hoạch truy vấn, metadata hoặc kết quả truy vấn để giảm công việc lặp lại. Vị trí cache, chính sách loại bỏ mục cache (**eviction policy**), tính nhất quán và quy tắc **invalidation** tùy sản phẩm và cấu hình. Hãy xem xét các yếu tố này khi dựa vào database cache để đáp ứng yêu cầu về hiệu năng hoặc độ mới của dữ liệu.

Ở tầng mạng, **DNS cache** lưu tên miền và địa chỉ IP tương ứng trên máy để tra cứu nhanh hơn khi truy cập lại tên miền. Hệ điều hành quản lý cache này và giữ kết quả phân giải DNS gần đây. Chương 6 cũng đã giới thiệu cache phía client như browser cache và các cache engine như Memcached và Redis.

Latency, throughput, concurrency và caching là các yếu tố cần xem xét khi tối ưu hiệu năng kiến trúc. Từng tầng, từ mạng và server đến ứng dụng và database, đều có các giới hạn latency và concurrency cần xử lý.

Tối ưu hiệu năng có chi phí, nên hãy thiết kế theo mức mỗi ứng dụng thực sự cần. Chẳng hạn, ứng dụng giao dịch chứng khoán có thể nhạy đến mức độ trễ dưới một mili giây vẫn là vấn đề, còn website thương mại điện tử có thể chấp nhận khoảng vài giây. Mục tiếp theo trình bày cách chọn công nghệ ở từng tầng kiến trúc để đáp ứng các yêu cầu đó.

---

[Quay lại mục lục chương](README.md) · [Phần tiếp theo — Lựa chọn công nghệ và compute](02-lua-chon-compute.md), trang PDF 431.
