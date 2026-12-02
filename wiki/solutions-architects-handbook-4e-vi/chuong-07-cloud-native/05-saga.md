# Saga pattern

> Nguồn: Chương 7, trang PDF 340–343.

**Saga pattern** là một phương án thay thế distributed transaction khi quy trình nghiệp vụ đi qua nhiều service, mỗi service sở hữu dữ liệu riêng.

**Two-phase commit (2PC)** truyền thống phối hợp một giai đoạn prepare, sau đó quyết định commit hoặc abort. Nó có thể phù hợp với giao dịch ngắn nếu mọi bên tham gia đều hỗ trợ. Tuy nhiên, thời gian chờ quyết định có thể giữ lock và các tài nguyên khác, nên không phù hợp với workflow kéo dài.

Saga chia quy trình đặt hàng hoặc đặt chỗ thành các **local transaction**. Mỗi service commit thay đổi của mình và kích hoạt bước tiếp theo. Nếu một bước sau thất bại, workflow có thể retry hoặc thực hiện **compensating action**, như giải phóng phần giữ chỗ hoặc hoàn tiền. Các service dần đạt được kết quả nghiệp vụ nhất quán, nhưng trạng thái trung gian có thể nhìn thấy được và compensation không phải là rollback chính xác về trạng thái cũ.

Trong hệ thống mà nhiều service cùng hoàn thành một hoạt động, chẳng hạn xử lý đơn hàng hay đặt vé máy bay, Saga phối hợp các bước và thực hiện bù trừ cho công việc đã hoàn thành nếu bước sau thất bại.

## Cách hoạt động

- **Decomposition — phân rã:** chia hoạt động cần thực hiện thành các bước hoặc transaction nhỏ, tách biệt. Mỗi bước tương ứng với hành động của một microservice cụ thể.
- **Compensation actions — hành động bù trừ:** xác định hành động bù trừ tương ứng cho từng bước. Nếu một bước thất bại hoặc phát sinh lỗi, thực hiện hành động bù trừ để đảo ngược tác động của các bước trước, đưa hệ thống về trạng thái nhất quán.
- **Coordinator — thành phần điều phối:** điều phối thứ tự các bước và hành động bù trừ. Coordinator khởi tạo saga, theo dõi tiến độ và bảo đảm các bước hoàn tất hoặc các hành động bù trừ cần thiết được thực hiện.
- **Local transactions — giao dịch cục bộ:** mỗi bước và hành động bù trừ của nó được đóng gói trong local transaction của microservice tương ứng. Điều này bảo đảm thao tác atomic bên trong từng microservice.
- **Eventual consistency — nhất quán sau cùng:** ngay cả khi có lỗi, hệ thống cuối cùng vẫn đạt trạng thái nhất quán, bằng cách hoàn thành hoạt động hoặc khôi phục tính nhất quán thông qua bù trừ.

## Ví dụ xử lý đơn hàng

Trong ứng dụng thương mại điện tử, Saga có thể xử lý toàn bộ luồng khi khách đặt hàng:

1. **Khởi tạo:** order service bắt đầu saga mới để xử lý đơn hàng.
2. **Các bước:** nhiều microservice thực hiện các bước như kiểm tra sản phẩm còn hàng, thu tiền, cập nhật tồn kho và thông báo cho khách.
3. **Hành động bù trừ:** nếu hết hàng, hoàn tiền hoặc giải phóng payment authorization, giải phóng phần tồn kho đã giữ và thông báo cho khách.
4. **Điều phối:** coordinator giám sát saga, bảo đảm từng bước được thực hiện thành công hoặc được bù trừ. Chẳng hạn, luồng đi từ kiểm tra hàng, đặt hàng, thu tiền đến chuẩn bị đơn để giao.
5. **Eventual consistency:** nếu bất kỳ bước nào thất bại, như thu tiền không thành công, các hành động bù trừ được kích hoạt để khôi phục trạng thái nhất quán.

Mỗi service trong Saga phát và lắng nghe event như hình dưới.

![Hình 7.4 – Trình tự Saga trong ứng dụng thương mại điện tử](hinh/7-4.jpg)

*Hình 7.4 – Trình tự Saga pattern cho ứng dụng thương mại điện tử.*

Khi một service hoàn thành phần transaction của mình, nó phát event kích hoạt service tiếp theo:

1. **Order Service** nhận yêu cầu tạo đơn hàng.
2. Order Service bắt đầu saga, tạo đơn ở trạng thái pending và phát `OrderCreated`.
3. **Payment Service** lắng nghe `OrderCreated`, xử lý thanh toán và phát `PaymentProcessed`.
4. **Stock Service** lắng nghe `PaymentProcessed`, kiểm tra hàng, giữ tồn kho và phát `StockReserved`.
5. **Shipping Service** lắng nghe `StockReserved`, lên lịch giao hàng và phát `ShipmentScheduled`.
6. Order Service lắng nghe `ShipmentScheduled` rồi cập nhật đơn thành completed.

Nếu một service không hoàn thành phần việc, nó phát compensating event để kích hoạt việc đảo ngược tác động của các bước trước. Ví dụ, Stock Service phát hiện không đủ hàng và phát `StockInsufficient`. Payment Service lắng nghe event này để hoàn tiền. Order Service cũng lắng nghe event đó để chuyển đơn sang failed.

Saga giải quyết bài toán nhất quán dữ liệu trong hệ thống phân tán, đặc biệt là microservices. Thay vì dựa vào một transaction lớn duy nhất xuyên qua các service, Saga chia thành chuỗi local transaction. Mỗi local transaction cập nhật cơ sở dữ liệu rồi phát event hoặc message cho biết thành công hay thất bại.

Tuy nhiên, Saga sử dụng eventual consistency: state trở nên nhất quán theo thời gian, không nhất thiết ngay lập tức. Việc triển khai có thể phức tạp vì phải xử lý các tình huống lỗi và bảo đảm compensating transaction đảo ngược đúng tác động trước đó. Thường cần cơ chế phối hợp chặt chẽ và hệ thống messaging vững chắc để quản lý giao tiếp bất đồng bộ giữa các service.

Saga chia hoạt động phức tạp thành các bước dễ quản lý và dùng compensation xử lý lỗi trong khi duy trì eventual consistency. Nó đòi hỏi phối hợp cẩn thận trong từng tình huống thất bại. Khi nhiều microservice cần xử lý song song rồi tổng hợp kết quả, có thể dùng fan-out/fan-in pattern.

---
[Trước: Microservices](04-microservices.md) · [Mục lục](README.md) · [Tiếp: Fan-out/fan-in](06-fan-out-fan-in.md)
