# Các anti-pattern trong kiến trúc cloud-native

> Nguồn: Chương 7, trang PDF 365–367.

Trong cloud-native architecture, cũng như thiết kế hệ thống nói chung, có những thực hành được xem là **anti-pattern**: cách làm có vẻ hữu ích nhưng thường không đạt kỳ vọng, thậm chí gây hại cho ứng dụng. Các anti-pattern phổ biến cần tránh gồm:

- **Single point of failure:** xảy ra khi lỗi của một thành phần có thể làm sập toàn hệ thống. Cần redundancy và failover để xử lý lỗi có kiểm soát. Ví dụ, ứng dụng chỉ phụ thuộc một database instance, không backup hay replication, có nguy cơ lỗi toàn hệ thống nếu instance dừng. Cấu hình cơ sở dữ liệu dự phòng với replication và automatic failover giúp tránh tình huống này.
- **Manual scaling:** thêm hoặc bớt tài nguyên thủ công để đáp ứng nhu cầu có thể tốn thời gian, dễ sai và kém hiệu quả. Hãy dùng serverless service với auto-scaling để tự điều chỉnh số instance. Ví dụ, dịch vụ streaming đột ngột có nhiều người xem trong sự kiện lớn; mở rộng thủ công có thể không đủ nhanh. Serverless hoặc auto-scaling giúp tăng tài nguyên nhanh và thu hẹp khi nhu cầu giảm.
- **Tightly coupled services:** trong microservices, các service cần loosely coupled để hoạt động độc lập. Phụ thuộc chặt làm hệ thống dễ hỏng, khó bảo trì và phát triển. Chẳng hạn, payment service và shipping service gắn quá chặt khiến thay đổi ở một bên tác động ngoài ý muốn đến bên còn lại. Ranh giới và API rõ ràng cho phép chúng phát triển riêng.
- **Rủi ro bảo mật:** bỏ qua thực hành bảo mật có thể dẫn tới rò rỉ dữ liệu, truy cập trái phép, API bị phơi lộ và tự động hóa không an toàn. Cần least privilege, mã hóa dữ liệu at rest và in transit, bảo vệ secret, kiểm tra input và giám sát hành vi đáng ngờ. Với ứng dụng AI, cũng phải bảo vệ prompt, retrieved context, model output và quyền truy cập tool khỏi việc lạm dụng.
- **Không monitoring hoặc logging:** đây là các công cụ cần thiết để chẩn đoán lỗi, tối ưu hiệu năng và hiểu hành vi hệ thống. Theo dõi application health và giữ log hỗ trợ chẩn đoán. Khi ứng dụng chậm, bằng chứng này giúp tìm nguyên nhân như network latency tăng, thiếu tài nguyên hoặc lỗi ứng dụng.
- **Bỏ qua network latency:** độ trễ mạng ảnh hưởng hiệu năng hệ thống phân tán. Thiết kế cần xử lý ảnh hưởng này có kiểm soát. Trong nền tảng thương mại điện tử microservices, độ trễ giữa service có thể làm chậm việc xem sản phẩm hoặc checkout. Caching, data replication và giao tiếp bất đồng bộ giúp giảm tác động.
- **Thiếu kiểm thử:** kiểm thử phù hợp bảo đảm ứng dụng hoạt động đúng và phát hiện lỗi trước production. Ứng dụng cloud-native xử lý dữ liệu người dùng cần unit test, integration test và end-to-end test toàn diện để xác nhận xử lý đúng, tránh mất hoặc hỏng dữ liệu và kiểm tra tích hợp giữa các service.
- **Over-optimization:** tối ưu quá sớm làm mã phức tạp và khó bảo trì. Một cấu trúc dữ liệu tùy chỉnh được tối ưu cao có thể chỉ cải thiện hiệu năng chút ít nhưng khiến mã khó hiểu, khó bảo trì và khó thích ứng với thay đổi sau này.
- **Không cân nhắc chi phí:** cloud service có thể đắt nếu quản lý không phù hợp. Cần theo dõi và tối ưu sử dụng tài nguyên để tránh chi phí bất ngờ. Chạy VM lớn 24/7 cho ứng dụng có nhu cầu biến động là ví dụ tốn kém. Auto-scaling và serverless giúp điều chỉnh tài nguyên theo nhu cầu để tối ưu chi phí.
- **Truy cập AI và automation không được kiểm soát:** hệ thống cloud-native ngày càng có nhiều AI assistant, automation workflow và agentic component. Nếu chúng tự gọi tool, truy vấn dữ liệu hoặc kích hoạt workflow mà thiếu kiểm soát rõ ràng, sẽ phát sinh rủi ro bảo mật, tuân thủ, chi phí và vận hành. Cần quản trị truy cập AI qua API đã chấp thuận, policy check, rate limit, audit log, phê duyệt của con người cho hành động rủi ro cao và evaluation liên tục.

Tránh các anti-pattern giúp kiến trúc duy trì khả năng mở rộng, dễ bảo trì và an toàn. Hãy tiếp tục rà soát thiết kế, vận hành và monitoring khi ứng dụng phát triển.

---
[Trước: Generative AI và agentic AI](13-ai-workloads.md) · [Mục lục](README.md) · [Tiếp: Tổng kết](15-tong-ket.md)
