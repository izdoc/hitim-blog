# Đối chiếu nội dung Chương 7 với PDF

[Mục lục](README.md)

Nguồn: `Solutions Architects Handbook 4th Edition - 12Mb.pdf`, trang PDF **324–368**. Số trang dưới đây là số thứ tự trang trong file PDF, không phải số in ở chân trang. Ranh giới bài có thể dùng chung một trang khi đề mục chuyển giữa trang.

| Đề mục bản gốc | Trang PDF | Bản dịch |
|---|---|---|
| Cloud-Native Architecture Design Patterns — phần mở đầu | 324 | [Mở đầu](README.md) |
| What is cloud-native architecture? | 325–328 | [01](01-cloud-native.md) |
| Building serverless architecture | 328–330 | [02](02-serverless.md) |
| Considerations for serverless architecture | 330–332 | [02](02-serverless.md) |
| Building stateless and stateful architectural designs | 332–334 | [03](03-stateless-stateful.md) |
| Stateful architecture | 334 | [03](03-stateless-stateful.md) |
| Stateless architecture | 334–336 | [03](03-stateless-stateful.md) |
| Creating a microservice architecture | 336–340 | [04](04-microservices.md) |
| Saga pattern | 340–343 | [05](05-saga.md) |
| Fan-out/fan-in pattern | 343–344 | [06](06-fan-out-fan-in.md) |
| Benefits of the fan-out/fan-in pattern | 344–345 | [06](06-fan-out-fan-in.md) |
| Service mesh pattern | 345–349 | [07](07-service-mesh.md) |
| Reactive architecture | 349–352 | [08](08-reactive.md) |
| Building queue-based architecture | 352–353 | [09](09-queues.md) |
| Queuing chain pattern | 353–355 | [09](09-queues.md) |
| Job observer pattern | 355–356 | [09](09-queues.md) |
| Pipes-and-filters architecture | 356–357 | [10](10-pipes-and-filters.md) |
| Creating event-driven architecture | 358 | [11](11-event-driven.md) |
| Publisher/subscriber model | 358–359 | [11](11-event-driven.md) |
| Event stream model | 359–361 | [11](11-event-driven.md) |
| Backend for frontend pattern | 361–362 | [12](12-bff.md) |
| Applying cloud-native patterns to generative AI and agentic AI workloads | 362–365 | [13](13-ai-workloads.md) |
| Cloud-native architecture anti-patterns | 365–367 | [14](14-anti-patterns.md) |
| Summary | 367–368 | [15](15-tong-ket.md) |

## Hình minh họa

| Hình | Trang PDF | Bài chứa hình |
|---|---|---|
| 7.1 — Secure survey distribution | 329 | [Serverless](02-serverless.md) |
| 7.2 — Stateless application architecture | 335 | [Stateless/stateful](03-stateless-stateful.md) |
| 7.3 — Real-time voting application | 339 | [Microservices](04-microservices.md) |
| 7.4 — Saga sequence | 342 | [Saga](05-saga.md) |
| 7.5 — Legacy App Mesh | 348 | [Service mesh](07-service-mesh.md) |
| 7.6 — Ad-tracking | 352 | [Reactive](08-reactive.md) |
| 7.7 — Queuing chain | 354 | [Queue](09-queues.md) |
| 7.8 — Job observer | 356 | [Queue](09-queues.md) |
| 7.9 — Photo studio pub/sub | 358 | [Event-driven](11-event-driven.md) |
| 7.10 — Clickstream | 359 | [Event-driven](11-event-driven.md) |

Ảnh được trích từ PDF nguồn; [nhãn trong hình](NHAN-HINH.md) được dịch riêng. Toàn bộ ví dụ, danh sách thực hành, bước xử lý, cân nhắc và anti-pattern được giữ trong các bài tương ứng. Câu văn được diễn đạt tự nhiên bằng tiếng Việt; thuật ngữ, tên sản phẩm, event identifier và số hình được giữ để đối chiếu.

## Phạm vi kiểm tra

- Đã rà soát đủ đề mục từ mở đầu đến tổng kết, theo thứ tự nguồn.
- Đã giữ 14 cân nhắc serverless, 7 thực hành microservices, 7 bước bình chọn, 6 bước Saga theo event và 7 bước service mesh.
- Đã giữ 4 đặc điểm reactive, 5 bước triển khai, 6 bước queuing chain, 5 filter xử lý văn bản và 5 thách thức EDA.
- Đã giữ ví dụ BFF cho web/mobile/smart TV, phần AI workload và 10 anti-pattern.
- Đã kiểm tra hình và liên kết tương đối trong thư mục chương.

Đây là bản dịch nháp đã đối chiếu nội dung, không phải xác nhận biên tập song ngữ độc lập.
