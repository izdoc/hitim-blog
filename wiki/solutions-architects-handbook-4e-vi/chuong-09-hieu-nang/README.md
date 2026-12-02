# Chương 9 — Các yếu tố cần xem xét về hiệu năng

[Mục lục sách](../README.md) · [Chương trước — Các mẫu thiết kế ứng dụng Agentic AI](../chuong-08-agentic-ai/README.md)

**Đã dịch hết chương.** Bản dịch nháp bao phủ trang PDF 422–473, từ phần mở đầu đến tổng kết.

## Mở đầu

Ứng dụng tải chậm có thể làm gián đoạn giao dịch, khiến ít người sử dụng hơn và làm mất doanh thu. Vì vậy, hiệu năng ứng dụng là một trong những yếu tố quan trọng nhất khi thiết kế giải pháp. Nó ảnh hưởng đến khả năng thu hút thêm người dùng cho sản phẩm.

Chương trước trình bày cách các design pattern Agentic AI hỗ trợ giải quyết những bài toán nghiệp vụ phức tạp. Chương này giới thiệu các cách tối ưu hiệu năng ở từng tầng và thành phần của kiến trúc. Bạn cũng sẽ tìm hiểu lựa chọn công nghệ ảnh hưởng đến hiệu năng theo thời gian như thế nào.

## Nội dung chương

1. [Nguyên tắc thiết kế kiến trúc hiệu năng cao](01-nguyen-tac-hieu-nang.md) — trang PDF 422.
2. Lựa chọn công nghệ để tối ưu hiệu năng — trang PDF 431.
   - [Lựa chọn compute, container và serverless](02-lua-chon-compute.md).
   - [Lựa chọn storage](03-lua-chon-storage.md) — trang PDF 441.
   - [Lựa chọn database](04-lua-chon-database.md) — trang PDF 447.
   - [Cải thiện hiệu năng mạng](05-hieu-nang-mang.md) — trang PDF 452.
3. [Các yếu tố về hiệu năng của ứng dụng di động](06-hieu-nang-ung-dung-di-dong.md) — trang PDF 458.
4. [Các yếu tố về hiệu năng của ứng dụng Generative AI và Agentic AI](07-hieu-nang-generative-va-agentic-ai.md) — trang PDF 460.
5. [Kiểm thử hiệu năng](08-kiem-thu-hieu-nang.md) — trang PDF 469.
6. [Quản lý hoạt động giám sát hiệu năng](09-giam-sat-hieu-nang.md) — trang PDF 471.
7. [Tổng kết](10-tong-ket.md) — trang PDF 472.

Đến cuối chương, bạn sẽ hiểu các chỉ số ở cấp ứng dụng như **latency** (độ trễ), **throughput** (thông lượng) và **concurrency** (khả năng xử lý đồng thời). Bạn cũng sẽ biết cách liên hệ chúng với các chỉ số ở từng tầng kiến trúc, gồm mức sử dụng CPU và bộ nhớ ở tầng compute, **IOPS** ở tầng lưu trữ, độ trễ truy vấn ở tầng database, cùng băng thông và độ trễ ở tầng mạng. Những chỉ số này giúp bạn chọn công nghệ và xác định nơi cần cải thiện hiệu năng.
