# Lựa chọn storage để tối ưu hiệu năng

[Mục lục chương](README.md) · Trang PDF 441–447, đến trước mục “Making a database choice”.

Storage đóng vai trò quan trọng đối với hiệu năng của ứng dụng. Một khái niệm cần chú ý là **data affinity**: chủ động đặt dữ liệu gần ứng dụng sử dụng nó để giảm độ trễ, cải thiện hiệu năng và truy xuất dữ liệu hiệu quả hơn.

Trong môi trường **multi-cloud** hoặc **hybrid cloud**, không phải toàn bộ storage đều cần nằm ngay cạnh application server. Hệ thống phân tán hiện đại có thể đặt dữ liệu ở nhiều nơi, từ hạ tầng **on-premises** đến các nhà cung cấp cloud khác nhau, mà vẫn giữ độ trễ và hiệu năng ở mức chấp nhận được. Điều này quan trọng với tổ chức dùng nhiều dịch vụ cloud hoặc có yêu cầu **data residency**, tức một số dữ liệu phải nằm trong khu vực địa lý hoặc phạm vi pháp lý nhất định.

Khi quyết định đặt storage gần application service hay ở một vị trí khác, hãy cân nhắc các yếu tố sau.

- **Yêu cầu về độ trễ (latency requirements).** Khoảng chờ chấp nhận được từ request đến response ảnh hưởng lớn đến nơi đặt dữ liệu. Ứng dụng cần truy cập dữ liệu theo thời gian thực có thể đòi hỏi storage có độ trễ rất thấp, thường dựa vào vị trí gần nhau về mặt vật lý hoặc đường mạng.
- **Chủ quyền dữ liệu và tuân thủ (data sovereignty and compliance).** Luật và quy định có thể giới hạn nơi dữ liệu được lưu và xử lý. Kiến trúc cần đáp ứng các yêu cầu đó.
- **Chi phí.** Lưu và truy cập dữ liệu qua nhiều vị trí hoặc nhiều cloud có thể phát sinh chi phí. Hãy cân bằng nhu cầu hiệu năng với ngân sách, đặc biệt khi có phí truyền dữ liệu ra khỏi cloud (**data egress fee**).
- **Băng thông và thông lượng (bandwidth and throughput).** Băng thông và thông lượng mạng thực tế giữa application server và storage ảnh hưởng đến hiệu năng. Chúng đủ cao có thể giảm tác động của một số vấn đề về độ trễ và cho phép linh hoạt hơn khi chọn nơi lưu.
- **Kiểu truy cập dữ liệu (data access pattern).** Hiểu dữ liệu nào được truy cập thường xuyên và dữ liệu nào hiếm khi được truy cập sẽ giúp chọn vị trí lưu phù hợp. Đặt dữ liệu thường dùng gần ứng dụng có thể rút ngắn thời gian truy cập.
- **Khôi phục sau thảm họa và tính sẵn sàng (disaster recovery and availability).** Để dữ liệu vẫn truy cập được khi có sự cố, có thể cần sao chép dữ liệu qua nhiều vị trí địa lý.

Trong kiến trúc multi-cloud, **caching**, **data replication** hoặc **edge computing** có thể giúp duy trì hiệu năng bằng cách giữ bản sao đã đồng bộ của dữ liệu quan trọng gần ứng dụng. Nhờ đó, ứng dụng có thể truy cập với độ trễ thấp ngay cả khi nguồn dữ liệu chính ở xa.

Hãy xem xét các yếu tố trên để cân bằng yêu cầu vận hành, hiệu năng, chi phí và tuân thủ. Mục tiêu là đáp ứng nhu cầu hiệu năng của ứng dụng trong các giới hạn về tổ chức, pháp lý và ngân sách. Bước đầu tiên là chọn cách tổ chức dữ liệu giữa **block storage**, **file storage** và **object storage**.

## Block storage và Storage Area Network (SAN)

**Block storage** chia dữ liệu thành các khối. Mỗi khối có ID riêng để hệ thống có thể đặt nó ở vị trí dễ truy cập. Các khối không mang metadata ở cấp tệp. Hệ điều hành trên server quản lý và sử dụng các khối trên ổ đĩa. Khi có yêu cầu đọc, hệ thống lưu trữ lấy các khối tương ứng và trả dữ liệu.

**Storage Area Network (SAN)** cung cấp block storage qua mạng. SAN thường dùng khi cần lưu lượng dữ liệu lớn và thường xuyên truy cập, chẳng hạn với database, email server, ứng dụng và virtual machine.

SAN là hệ thống lưu trữ hiệu năng cao, truyền dữ liệu ở cấp block giữa server và storage, phù hợp với ứng dụng phức tạp và tối quan trọng (**mission-critical**). Chi phí cao khiến SAN chủ yếu phù hợp với ứng dụng doanh nghiệp quy mô lớn cần độ trễ thấp.

Khi cấu hình block storage, bạn cần cân nhắc **HDD** và **SSD**. HDD có chi phí dung lượng thấp hơn nhưng có độ trễ cơ học và cần đáng kể điện năng cũng như làm mát. SSD lưu dữ liệu trên bộ nhớ bán dẫn và thường đạt độ trễ thấp hơn, IOPS cao hơn. Giá, độ bền ghi, hiệu năng cũng như yêu cầu về điện và làm mát thay đổi tùy thiết bị hoặc tầng dịch vụ.

## File storage và Network-Attached Storage (NAS)

**File storage** đã được dùng rộng rãi từ lâu. Dữ liệu được lưu dưới dạng tệp và sắp xếp trong các thư mục. Để truy xuất tệp, bạn cung cấp đường dẫn (**file path**). Đường dẫn có thể phức tạp khi tệp nằm trong nhiều tầng thư mục lồng nhau.

Mỗi tệp có một số metadata cơ bản như tên tệp, thời điểm tạo và các mốc thời gian cập nhật. Có thể hình dung một thư viện đặt sách lên kệ và ghi lại vị trí của từng cuốn để dễ tìm.

**Network-Attached Storage (NAS)** là hệ thống file storage kết nối qua mạng, cho nhiều client một nơi dùng chung để lưu và truy cập tệp. NAS có thể quản lý quyền truy cập, khóa tệp (**file locking**) và các cơ chế khác để bảo vệ dữ liệu khi có truy cập đồng thời. Nó phù hợp với chia sẻ tệp, thư mục cá nhân, kho nội dung và một số nhu cầu lưu trữ dài hạn. Các thư mục lồng quá sâu hoặc không gian tên (**namespace**) quá lớn có thể gây khó khăn cho một số hệ thống tệp. Nếu workload có hàng tỷ mục được định danh riêng hoặc cần metadata tùy chỉnh phong phú, object storage có thể phù hợp hơn, tùy dịch vụ và kiểu truy cập.

## Object storage và lưu trữ dữ liệu trên cloud

**Object storage** lưu dữ liệu cùng một định danh duy nhất và metadata có thể tùy chỉnh. Nó dùng **flat address space** (không gian địa chỉ phẳng). File storage dùng đường dẫn phân cấp, còn block storage định địa chỉ theo từng khối. Không gian địa chỉ phẳng giúp tìm và lấy dữ liệu dễ dàng dù dữ liệu nằm ở đâu. Object storage có thể hỗ trợ namespace rất lớn, với giới hạn quy mô và hiệu năng tùy từng dịch vụ.

Metadata có thể gồm tên, kích thước và mốc thời gian của object. Người dùng có thể bổ sung nhiều thông tin hơn so với các thẻ trong file storage. Có thể truy cập dữ liệu qua API và chi phí lưu trữ tương đối thấp. Object storage phù hợp nhất với lượng lớn dữ liệu phi cấu trúc. Thông thường, ghi hoặc thay thế object là thao tác trên cả object, dù một số dịch vụ hỗ trợ **multipart** hoặc có thao tác cập nhật riêng. Database cần block storage thường không thể dùng mô hình truy cập này để thay thế trực tiếp.

Dịch vụ như **Amazon Simple Storage Service (Amazon S3)** cung cấp object storage có khả năng mở rộng cao. Đặc tính về availability và durability phụ thuộc vào dịch vụ và **storage class** được chọn. Trong Amazon S3, mỗi object được truy cập qua một **key** duy nhất trong **bucket**. Có thể dùng **prefix** để tổ chức hoặc lọc các key.

Object storage cũng phát triển để phục vụ workload nhạy với hiệu năng. Sách lấy ví dụ **Amazon S3 Express One Zone**, được thiết kế cho dữ liệu truy cập thường xuyên cần độ trễ ổn định ở mức dưới 10 mili giây trong một **Availability Zone**. Loại storage này có thể hữu ích khi compute và dữ liệu cùng vị trí và ứng dụng cần giảm độ trễ truy cập object. Trước khi chọn cho workload production, hãy đánh giá availability, vị trí dữ liệu, replication, vòng đời dữ liệu và kiểu truy cập.

![Hình 9.5 — Các mô hình lưu trữ dữ liệu](hinh/9-5.jpeg)

*Hình 9.5 — Object storage lưu object kèm metadata và key duy nhất. File storage tổ chức tệp và thư mục theo cây phân cấp. Block storage dùng các khối có kích thước cố định do hệ thống lưu trữ quản lý.*

Block storage lưu dữ liệu trong các khối có thể định địa chỉ. Nó thường phù hợp với database hoặc ứng dụng cần truy cập **volume** với độ trễ thấp và tự quản lý filesystem hoặc cách bố trí block. File storage tổ chức dữ liệu theo cây thư mục và có thể cho nhiều client truy cập tệp dùng chung qua giao thức tệp.

Object storage đặt dữ liệu trong bucket và gắn mỗi object với định danh và metadata. Nó thường phục vụ nội dung tĩnh như hình ảnh và video, cũng như bản sao lưu, log và tập dữ liệu analytics dung lượng lớn. Ứng dụng thường truy cập object qua API. Với block storage, ứng dụng thường làm việc qua thiết bị block được gắn vào hệ thống. Hãy chọn theo kiểu truy cập, kích thước I/O, latency, throughput, nhu cầu chia sẻ, consistency, durability, khả năng khôi phục, quy mô namespace và chi phí.

**Direct-Attached Storage (DAS)** được gắn trực tiếp vào host server. Khả năng mở rộng, chia sẻ và tính sẵn sàng phụ thuộc vào thiết kế của host và storage. **Băng từ (magnetic tape)** vẫn hữu ích cho backup và lưu trữ dài hạn nhờ dung lượng và chi phí, nhưng độ trễ truy cập khiến nó không phù hợp với luồng tương tác của ứng dụng.

Ứng dụng mission-critical, chẳng hạn database giao dịch, thường cần throughput cao hơn và bảo vệ dữ liệu tốt hơn. Có thể đáp ứng bằng SAN, cloud block storage, replication do database quản lý hoặc kết hợp nhiều cơ chế.

Hãy chọn storage theo kiểu truy cập thực tế để đạt hiệu năng tốt nhất. Ví dụ, AWS có **Amazon Elastic Block Store (Amazon EBS)** cho block storage, **Amazon Elastic File System (Amazon EFS)** cho file storage qua mạng được quản lý và **Amazon S3** cho object storage. Microsoft Azure có **Azure Disk Storage** cho block storage, **Azure Files** cho chia sẻ tệp được quản lý và **Azure Blob Storage** cho object storage.

## Storage dành cho database

Chọn đúng storage giúp database vận hành hiệu quả. Quyết định phụ thuộc vào IOPS, kích thước database, vị trí địa lý của nơi truy cập dữ liệu và loại thao tác. Hai nhóm thao tác được nêu trong bảng là **Online Transaction Processing (OLTP)**, tức xử lý giao dịch trực tuyến, và **Online Analytical Processing (OLAP)**, tức xử lý phân tích trực tuyến.

| Loại storage | IOPS hoặc khả năng xử lý | Kích thước database phù hợp | Cân nhắc về vị trí | Use case phù hợp nhất | Mức độ phù hợp |
|---|---|---|---|---|---|
| SSD | Cao | Nhỏ đến lớn | Gần application server | OLTP và OLAP | Rất phù hợp với phần lớn database, đặc biệt khi cần IOPS cao và latency thấp. |
| HDD | Trung bình đến thấp | Lớn | Gần application server | OLAP quy mô lớn | Phù hợp với database lớn ít truy cập hoặc khi cần tiết kiệm chi phí. Không nên dùng cho hệ thống OLTP yêu cầu hiệu năng cao. |
| NAS | Thấp đến trung bình | Nhỏ đến vừa | Linh hoạt, có thể đặt ngoài cơ sở | OLAP và backup | Phù hợp với database có yêu cầu hiệu năng vừa phải hoặc dùng cho backup và lưu trữ dài hạn. |
| SAN | Cao | Lớn | Linh hoạt, ưu tiên đặt gần ứng dụng | OLTP và OLAP | Rất phù hợp với database lớn cần IOPS, throughput và khả năng mở rộng cao. Có thể dùng on-premises hoặc trên cloud. |
| Cloud storage | Thay đổi theo dịch vụ | Thay đổi theo dịch vụ | On-premises hoặc cloud, theo bảng gốc | OLTP và OLAP | Phù hợp với nhiều kích thước và loại database. Hiệu năng và mức độ phù hợp tùy dịch vụ cloud cụ thể. |

*Bảng 9.2 — So sánh các loại storage.*

Trong môi trường multi-cloud hoặc hybrid cloud, quyết định còn phụ thuộc vào chủ quyền dữ liệu và tuân thủ, kiểu truy cập đọc và ghi, độ trễ mạng, băng thông, khả năng phục hồi và chi phí. Những yếu tố này đặc biệt quan trọng khi database được truy cập qua **wide area network (WAN)**, vì khoảng cách và tắc nghẽn có thể làm giảm hiệu năng.

Sau khi chọn compute và storage, thành phần tiếp theo cần xem xét là database. Chọn database theo đúng nhu cầu có thể cải thiện hiệu năng ứng dụng và giảm độ trễ tổng thể.

---

[Phần trước — Lựa chọn compute](02-lua-chon-compute.md) · [Mục lục chương](README.md)

[Phần tiếp theo — Lựa chọn database](04-lua-chon-database.md), trang PDF 447.
