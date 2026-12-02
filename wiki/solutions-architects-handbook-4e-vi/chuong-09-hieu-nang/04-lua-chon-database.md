# Lựa chọn database để tối ưu hiệu năng

[Mục lục chương](README.md) · Trang PDF 447–452, đến trước mục “Improving network performance”.

Bạn có thể muốn chuẩn hóa trên một nền tảng chung và dùng cùng một loại database để dễ quản lý. Tuy nhiên, từng nhu cầu dữ liệu có thể phù hợp với một giải pháp khác nhau. Chọn sai database có thể làm tăng độ trễ và giảm hiệu năng hệ thống.

Lựa chọn database phụ thuộc vào yêu cầu của ứng dụng về tính sẵn sàng (**availability**), khả năng mở rộng (**scalability**), cấu trúc dữ liệu, thông lượng (**throughput**) và độ bền dữ liệu (**durability**). Trong số các yếu tố cần cân nhắc, **access pattern** (kiểu truy cập) có thể ảnh hưởng lớn đến việc chọn công nghệ. Hãy xem có bao nhiêu người dùng và dữ liệu được truy cập thường xuyên đến mức nào, rồi tối ưu database theo cách ứng dụng thực sự dùng dữ liệu.

Database thường có các tùy chọn cấu hình theo workload. Hãy xem xét bộ nhớ, cache, tối ưu storage và các thiết lập liên quan. Cũng cần đánh giá khả năng mở rộng, sao lưu (**backup**), khôi phục (**recovery**) và bảo trì. Các mục dưới đây trình bày những công nghệ database có thể đáp ứng các nhu cầu khác nhau của ứng dụng.

## Database OLTP

Hầu hết database quan hệ truyền thống hỗ trợ **Online Transaction Processing (OLTP)**, tức xử lý giao dịch trực tuyến. Database giao dịch là một trong những cách lâu đời và phổ biến nhất để lưu và xử lý dữ liệu ứng dụng. Ví dụ gồm Oracle, Microsoft SQL Server, MySQL, PostgreSQL, MariaDB và Amazon Aurora. Dịch vụ được quản lý như Amazon RDS chạy các relational database engine được hỗ trợ.

Kiểu truy cập thường gặp trong OLTP là tra theo ID để lấy một tập dữ liệu nhỏ. Trong một database transaction, toàn bộ các cập nhật liên quan được hoàn tất cùng nhau. Nếu không thể hoàn tất, không cập nhật nào trong transaction được ghi nhận.

Mô hình quan hệ hỗ trợ các giao dịch nghiệp vụ phức tạp trong ứng dụng ngân hàng, giao dịch chứng khoán và thương mại điện tử. Nó cũng cho phép tổng hợp dữ liệu và viết truy vấn phức tạp bằng nhiều phép **join** giữa các bảng.

Khi tối ưu database quan hệ, hãy xem xét các tầng sau.

- **Database server:** compute, bộ nhớ, storage và mạng.
- **Hệ điều hành:** storage volume, quản lý volume và kích thước block.
- **Database engine:** cấu hình engine và phân vùng khi cần.
- **Thiết kế database:** schema, index và view.

Mở rộng database quan hệ có thể khó vì **vertical scaling** (tăng tài nguyên cho một hệ thống) cuối cùng sẽ chạm giới hạn của hệ thống hoặc dịch vụ đã chọn.

Dùng **read replica** để phân tải đọc. Chuyển truy vấn đọc từ primary database sang một hoặc nhiều replica giúp tăng năng lực đọc của hệ thống. Để mở rộng tải ghi, có thể áp dụng **sharding**, tức chia database lớn thành các phần nhỏ hơn, mỗi shard chứa một tập con dữ liệu. Phân bố các shard trên nhiều server hoặc instance giúp chia tải ghi và có thể cải thiện hiệu năng ghi. Một số engine và dịch vụ cũng hỗ trợ xử lý phân tán hoặc **horizontal scaling** (mở rộng theo chiều ngang), kèm các đánh đổi về tính nhất quán và vận hành.

[Chương 6 — Các mẫu thiết kế kiến trúc giải pháp](../chuong-06-cac-mau-thiet-ke-kien-truc/README.md) đã trình bày cách mở rộng database quan hệ trong mục xử lý database trong kiến trúc ứng dụng.

OLTP phù hợp với các ứng dụng giao dịch lớn và phức tạp. Khi cần truy vấn và tổng hợp lượng dữ liệu lớn, kho dữ liệu giao dịch có thể không phù hợp bằng các lựa chọn khác. Sự phát triển của Internet cũng tạo ra nhiều dữ liệu phi cấu trúc. Một số kiểu truy cập dữ liệu phi cấu trúc hoặc bán cấu trúc có thể khó xử lý hiệu quả bằng mô hình quan hệ. Khi đó, hãy cân nhắc database phi quan hệ (**NoSQL**).

## Database phi quan hệ

Mạng xã hội, **Internet of Things (IoT)**, dữ liệu **clickstream** và log tạo ra nhiều dữ liệu phi cấu trúc hoặc bán cấu trúc với schema thường xuyên thay đổi. Các nhóm bản ghi có thể có cấu trúc khác nhau. Ép dữ liệu vào schema cố định của database quan hệ có thể tốn công, tạo nhiều giá trị null hoặc khiến một phần dữ liệu bị bỏ mất.

Database phi quan hệ, thường gọi là **NoSQL** (“Not Only SQL” hoặc “Non-SQL”), cho phép lưu và quản lý dữ liệu với các ràng buộc schema linh hoạt hơn, tùy mô hình database. Một số mô hình có thể lưu các bản ghi với số cột khác nhau trong cùng một bảng. Các sản phẩm NoSQL dùng nhiều mô hình dữ liệu khác nhau, nên khả năng truy vấn, tính nhất quán, indexing và transaction cũng khác nhau.

NoSQL có thể lưu lượng dữ liệu lớn và cho độ trễ truy cập thấp. Nhiều hệ thống được thiết kế để scale ngang bằng cách thêm node, với cơ chế và đánh đổi tùy sản phẩm. NoSQL có thể phù hợp để lưu dữ liệu phiên người dùng, giúp ứng dụng giữ **stateless** và scale ngang mà vẫn duy trì trải nghiệm người dùng. Có thể xây ứng dụng phân tán trên database NoSQL với độ trễ thấp và khả năng mở rộng tốt. Một số sản phẩm hỗ trợ transaction, **secondary index**, phép tổng hợp hoặc join giới hạn. Những sản phẩm khác có thể cần **denormalization** (phi chuẩn hóa dữ liệu) hoặc kết hợp dữ liệu ở tầng ứng dụng.

Cassandra, HBase và MongoDB là các lựa chọn NoSQL có thể triển khai theo cluster hoặc dùng dưới dạng dịch vụ được quản lý. Theo ví dụ trong sách, **Amazon DynamoDB** là database NoSQL được quản lý, thiết kế để đạt độ trễ ở mức một chữ số mili giây khi mở rộng. **Amazon DynamoDB Accelerator (DAX)** có thể phản hồi trong vài micro giây đối với các lượt đọc đủ điều kiện được phục vụ từ cache.

OLTP đáp ứng tốt workload giao dịch, còn việc quét và tổng hợp nhiều dữ liệu thường cần cách xử lý khác. **Data warehouse** phục vụ nhu cầu phân tích. Nếu chạy truy vấn phân tích cùng nơi với workload ứng dụng, hai loại công việc có thể tranh nhau tài nguyên. Nền tảng OLAP được thiết kế để đáp ứng nhu cầu này.

## Database OLAP

Database OLTP và NoSQL có thể phục vụ workload ứng dụng. Với phân tích quy mô lớn, người ta thường dùng data warehouse hỗ trợ **Online Analytical Processing (OLAP)**, tức xử lý phân tích trực tuyến. Truy vấn phân tích có thể quét nhiều bản ghi nhưng chỉ trả về vài cột hoặc giá trị tổng hợp. Data warehouse hiện đại dùng **columnar storage** (lưu trữ theo cột) và **massively parallel processing (MPP)** (xử lý song song quy mô lớn) để tăng tốc công việc này.

Database lưu theo hàng đặt các giá trị của một bản ghi cạnh nhau. Columnar storage nhóm các giá trị theo cột. Nhờ nén dữ liệu và chỉ đọc các cột cần thiết, truy vấn có thể xử lý ít dữ liệu hơn. Chẳng hạn, để tính doanh số hàng tồn kho trong một tháng, bảng đơn hàng có thể có hàng trăm cột nhưng phép tổng hợp chỉ cần cột mua hàng. Với cách lưu theo cột, phần tổng hợp chỉ cần quét dữ liệu của cột đó, thay vì đọc cả hàng như với cách lưu theo hàng. Lượng dữ liệu phải quét giảm và truy vấn có thể chạy nhanh hơn.

Với MPP, dữ liệu được phân tán trên các **worker node** và truy vấn được gửi tới **leader node**. Theo mô hình minh họa của sách, leader node dựa vào **partition key** để phân phối công việc tới các worker node. Mỗi node xử lý song song một phần truy vấn. Leader node thu kết quả truy vấn con, tổng hợp rồi trả kết quả cuối cùng. Cách xử lý song song này giúp tăng tốc truy vấn trên tập dữ liệu lớn.

Sách nêu IBM Netezza và Microsoft SQL Server làm ví dụ về phần mềm có thể triển khai trên máy ảo, và Snowflake là lựa chọn theo hướng **cloud-native**. AWS cung cấp **Amazon Redshift**, một dịch vụ data warehouse quy mô petabyte sử dụng định dạng theo cột và kiến trúc MPP. Chương 15 (*Data Engineering for Solution Architecture*) sẽ nói thêm về xử lý và phân tích dữ liệu.

Khi cần tìm một lỗi cụ thể trong lượng log lớn hoặc xây công cụ tra cứu tài liệu, ứng dụng cần có chức năng tìm kiếm dữ liệu.

## Xây dựng chức năng tìm kiếm dữ liệu

Bạn thường cần tìm trên một khối lượng dữ liệu lớn để xử lý sự cố nhanh hoặc rút ra thông tin hữu ích cho nghiệp vụ. Tìm kiếm trên dữ liệu ứng dụng giúp truy cập và phân tích thông tin chi tiết từ nhiều góc nhìn. Để đáp ứng cả độ trễ thấp và throughput cao, hãy dùng **search engine**.

**Elasticsearch** là công cụ tìm kiếm và phân tích được xây dựng trên **Apache Lucene**. Lucene là thư viện phần mềm mã nguồn mở, miễn phí và là nền tảng của nhiều công cụ tìm kiếm phổ biến. **ELK Stack**, gồm Elasticsearch, Logstash và Kibana, hỗ trợ khám phá dữ liệu quy mô lớn và tự động lập chỉ mục để tìm kiếm.

Nhiều công cụ trực quan hóa và phân tích được xây quanh Elasticsearch. **Logstash** phối hợp với Elasticsearch để thu thập, chuyển đổi và phân tích lượng lớn log ứng dụng. **Kibana** kết nối sẵn với Elasticsearch để tạo dashboard và phân tích dữ liệu đã lập chỉ mục. Có thể triển khai Elasticsearch trên virtual machine và mở rộng theo chiều ngang bằng cách thêm node vào cluster. AWS cung cấp **Amazon OpenSearch Service**, dịch vụ tìm kiếm và phân tích được quản lý dựa trên OpenSearch. Hãy xác minh khả năng tương thích và yêu cầu migration trước khi dùng Elasticsearch và OpenSearch thay thế cho nhau.

Với ứng dụng generative AI và trợ lý tri thức, hiệu năng tìm kiếm thường bao gồm **vector search** và **hybrid retrieval**. Hãy đánh giá **embedding model**, kích thước đoạn văn bản (**chunk size**), bộ lọc metadata, độ mới của index, **recall** (khả năng tìm đủ kết quả liên quan), độ trễ khi xếp hạng lại (**reranking latency**) và lọc theo quyền truy cập. Một retrieval layer trả đúng context nhanh có thể mang lại trải nghiệm tốt hơn so với việc trả nhiều tài liệu hơn nhưng làm mỗi request chậm thêm vài giây.

Ứng dụng có thể kết hợp nhiều công nghệ database cho các thành phần khác nhau để tối ưu hiệu năng. Database quan hệ OLTP phù hợp với giao dịch phức tạp. NoSQL có thể phù hợp để lưu và xử lý dữ liệu phi cấu trúc hoặc bán cấu trúc, hoặc khi kiểu truy cập cần độ trễ thấp trên nhiều khu vực địa lý và truy vấn phức tạp được xử lý ở tầng ứng dụng, chẳng hạn trong game. Để phân tích dữ liệu có cấu trúc ở quy mô lớn, hãy cân nhắc OLAP trong data warehouse.

Mạng là thành phần kiến trúc tiếp theo cần xem xét. Nó kết nối server, service và người dùng. Cách thiết kế mạng ảnh hưởng trực tiếp đến hiệu năng ứng dụng.

---

[Phần trước — Lựa chọn storage](03-lua-chon-storage.md) · [Mục lục chương](README.md)

[Phần tiếp theo — Cải thiện hiệu năng mạng](05-hieu-nang-mang.md), trang PDF 452.
