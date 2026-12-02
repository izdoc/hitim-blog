# Tổng kết Chương 9

[Mục lục chương](README.md) · Trang PDF 472–473.

Trong chương này, bạn đã xem xét các yếu tố hiệu năng định hình kiến trúc ứng dụng, gồm **latency**, **throughput**, **concurrency**, **caching** và những đánh đổi khi chọn compute, storage, database và mạng. Chương cũng trình bày hiệu năng ứng dụng di động, workload có sử dụng AI, kiểm thử hiệu năng và giám sát trên production.

Với workload phân tán hoặc có AI, hãy xác định **latency budget** và đo toàn bộ đường đi của request. Tùy nhu cầu workload, hãy dùng **backpressure**, mở rộng dựa trên hàng đợi (**queue-based scaling**), chọn compute và storage phù hợp, dùng caching và model routing, đồng thời đo từng bước. Hãy chọn cách tối ưu dựa trên yêu cầu đo được và cân bằng hiệu năng với chi phí, tính nhất quán, độ bền dữ liệu và độ phức tạp vận hành.

Chương tiếp theo trình bày cách bảo mật ứng dụng bằng **authentication** (xác thực) và **authorization** (phân quyền). Bạn sẽ tìm hiểu cách bảo vệ dữ liệu khi lưu trữ (**at rest**) và khi truyền tải (**in transit**), bảo vệ ứng dụng trước các mối đe dọa và tấn công, cũng như đáp ứng yêu cầu tuân thủ ngay từ lúc thiết kế. Chương đó cũng đề cập đến kiểm toán bảo mật, cảnh báo, giám sát và tự động hóa.

---

[Phần trước — Giám sát hiệu năng](09-giam-sat-hieu-nang.md) · [Mục lục chương](README.md) · [Mục lục sách](../README.md)
