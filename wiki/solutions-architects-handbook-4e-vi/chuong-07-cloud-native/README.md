# Chương 7 · Các mẫu thiết kế kiến trúc Cloud-Native

[Mục lục sách](../README.md)

Bản dịch nháp trọn Chương 7, trang PDF 324–368, theo thứ tự đề mục của bản gốc; gồm 15 bài và 10 hình gốc. Thuật ngữ chuyên ngành được giữ bằng tiếng Anh và giải thích bằng tiếng Việt khi xuất hiện.

## Mở đầu

Khi thiết kế ứng dụng hiện đại, kiến trúc cloud-native giúp bạn xây dựng hệ thống có thể mở rộng, phục hồi, thay đổi và vận hành hiệu quả trên đám mây. Việc chuyển ứng dụng lên hạ tầng đám mây chỉ là bước đầu. Cloud-native còn sử dụng managed services (dịch vụ được quản lý), tự động hóa, API, event (sự kiện), observability (khả năng quan sát), các biện pháp bảo mật và thực hành vận hành để đội ngũ cung cấp năng lực nghiệp vụ nhanh hơn và an toàn hơn.

Chương này trình bày các design pattern phổ biến, những điểm cần cân nhắc trong thực tế và các anti-pattern cần tránh. Bạn cũng sẽ thấy các mẫu này tạo nền tảng cho ứng dụng generative AI, quy trình agentic AI, phân tích thời gian thực và hệ thống hướng sự kiện như thế nào.

Các chủ đề theo thứ tự bản gốc gồm:

1. [Kiến trúc cloud-native là gì?](01-cloud-native.md)
2. [Xây dựng kiến trúc serverless](02-serverless.md)
3. [Xây dựng kiến trúc stateless và stateful](03-stateless-stateful.md)
4. [Xây dựng kiến trúc microservice](04-microservices.md), gồm [Saga](05-saga.md), [fan-out/fan-in](06-fan-out-fan-in.md) và [service mesh](07-service-mesh.md)
5. [Kiến trúc reactive](08-reactive.md)
6. [Xây dựng kiến trúc dựa trên queue](09-queues.md), gồm queuing chain và job observer
7. [Kiến trúc Pipes-and-Filters](10-pipes-and-filters.md)
8. [Xây dựng kiến trúc event-driven](11-event-driven.md)
9. [Mẫu Backend for Frontend](12-bff.md)
10. [Áp dụng cloud-native pattern cho generative AI và agentic AI](13-ai-workloads.md)
11. [Các anti-pattern trong kiến trúc cloud-native](14-anti-patterns.md)

Sau chương này, bạn sẽ hiểu cách chọn pattern dựa trên khả năng mở rộng, độ tin cậy, bảo mật, chi phí, mức trưởng thành trong vận hành và nhu cầu kinh doanh. Bạn cũng sẽ hiểu cách dùng chúng cho các ứng dụng có AI trong khi vẫn đáp ứng yêu cầu quản trị và vận hành.

## Tài liệu đối chiếu

- [Tổng kết chương](15-tong-ket.md)
- [Đối chiếu đề mục và trang PDF](DOI-CHIEU.md)
- [Bản dịch nhãn trong 10 hình](NHAN-HINH.md)

Hình, ví dụ và tên dịch vụ giữ theo bản gốc. Các diễn đạt hoặc tên gọi cũ của nguồn không được âm thầm thay bằng thiết kế mới. Đây là bản dịch nháp đã rà soát theo nguồn; chưa qua biên tập song ngữ độc lập.
