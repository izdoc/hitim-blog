# Kiến trúc Pipes-and-Filters

> Nguồn: Chương 7, trang PDF 356–357.

**Pipes-and-Filters** chia một tác vụ phức tạp thành chuỗi bước hoặc giai đoạn xử lý nhỏ, độc lập. Mỗi giai đoạn thực hiện thao tác cụ thể trên input rồi truyền dữ liệu đã biến đổi sang giai đoạn tiếp theo qua một “pipe”. Các giai đoạn gọi là **filter**, còn thành phần kết nối gọi là **pipe**.

- **Filter:** đơn vị xử lý thực hiện thao tác cụ thể trên dữ liệu. Filter đọc input, xử lý và tạo output. Mỗi filter hoạt động độc lập, có thể được triển khai và kiểm thử riêng.
- **Pipe:** kết nối vận chuyển dữ liệu giữa các filter. Có thể là data stream đơn giản hoặc cơ chế phức tạp hơn như message queue, cung cấp buffering, synchronization và chuyển đổi định dạng dữ liệu.

Ưu điểm chính là độ vững chắc: pattern hỗ trợ **separation of concerns** và tính module, giúp hiểu, chỉnh sửa và bảo trì hệ thống phức tạp dễ hơn. Nó được sử dụng nhờ khả năng tái sử dụng, kết hợp, xử lý tuần tự và mở rộng.

Từng filter thực hiện một tác vụ riêng có thể được tái sử dụng trong nhiều ứng dụng, bảo đảm tính nhất quán và giảm thời gian phát triển. Khả năng kết hợp filter cho phép xây dựng chuỗi xử lý phức tạp và dễ điều chỉnh bằng cách sắp xếp lại filter. Dữ liệu đi qua pipeline theo trình tự rõ ràng, mỗi filter biến đổi từng bước, giúp hiểu và bảo trì hệ thống. Pattern cũng hỗ trợ scalability: filter có thể chạy song song và phân bố trên nhiều computational node để đáp ứng workload tăng lên.

## Ví dụ xử lý văn bản

Một pipeline đọc file văn bản, bỏ stop word, thực hiện **stemming** — đưa từ về dạng gốc — rồi đếm số lần xuất hiện của từng từ:

1. **Filter 1 — Read File:** đọc file và xuất các dòng văn bản.
2. **Filter 2 — Tokenize:** tách dòng thành từng từ.
3. **Filter 3 — Remove Stop Words:** bỏ các từ phổ biến như “and”, “the”, “is”…
4. **Filter 4 — Stemming:** đưa từ về dạng gốc, chẳng hạn “walking” thành “walk”.
5. **Filter 5 — Count Words:** đếm số lần xuất hiện của từng từ.

Các filter được nối bằng pipe vận chuyển dữ liệu giữa chúng. Pipeline đọc file, xử lý từng bước và xuất tần suất của các từ.

Pipes-and-Filters hỗ trợ hệ thống có tính module và dễ mở rộng bằng cách chia tác vụ phức tạp thành những filter nhỏ, độc lập, nối với nhau qua pipe.

Tiếp theo là **event-driven architecture (EDA)**, nơi event như hành động của người dùng hoặc message quyết định luồng chương trình. Các thành phần độc lập xử lý event bất đồng bộ, cho phép hệ thống phản ứng với thay đổi của workload.

---
[Trước: Queue-based architecture](09-queues.md) · [Mục lục](README.md) · [Tiếp: Event-driven architecture](11-event-driven.md)
