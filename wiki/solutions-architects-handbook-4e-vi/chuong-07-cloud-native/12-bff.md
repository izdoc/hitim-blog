# Backend for Frontend pattern

> Nguồn: Chương 7, trang PDF 361–362.

**Backend for Frontend (BFF)** là cách tiếp cận kiến trúc cloud-native điều chỉnh backend service cho từng loại frontend cụ thể. Pattern xuất hiện để đáp ứng độ phức tạp ngày càng tăng của ứng dụng web và mobile hiện đại. Nó tạo backend service riêng cho từng frontend hoặc trải nghiệm người dùng, nhằm đơn giản hóa phát triển frontend và tối ưu response theo yêu cầu riêng của từng giao diện.

Các đặc điểm chính:

- **API phù hợp từng frontend:** mỗi frontend, như web, mobile hoặc smart TV, có BFF riêng. API chỉ cung cấp dữ liệu frontend cần, ở định dạng phù hợp. Nhờ đó giảm nhu cầu biến đổi dữ liệu ở frontend và tối ưu API response.
- **Đơn giản hóa phát triển frontend:** frontend developer có thể phối hợp chặt chẽ với BFF, cải thiện cộng tác và rút ngắn chu kỳ phát triển. BFF có thể viết cùng ngôn ngữ với frontend để developer dễ hiểu và sửa backend hơn.
- **Chuyển giao phần xử lý phức tạp:** BFF có thể xử lý authentication, tổng hợp dữ liệu và error handling, vốn sẽ làm frontend nặng hơn. Việc chuyển các trách nhiệm này giảm công việc cho frontend và giúp trải nghiệm mượt mà hơn.
- **Phát triển độc lập:** mỗi BFF có thể thay đổi riêng, giúp triển khai cập nhật và tính năng cho một frontend mà không ảnh hưởng các frontend khác. BFF đóng vai trò adapter giữa frontend và core backend service, giảm tác động khi một trong hai tầng thay đổi.

## Ví dụ thương mại điện tử

Một ứng dụng có frontend web, mobile và smart TV:

- **Web BFF:** cung cấp chi tiết sản phẩm, đánh giá và đề xuất. Tổng hợp dữ liệu từ các backend service như thông tin sản phẩm, hồ sơ người dùng và recommendation engine, rồi chuyển sang định dạng phù hợp để hiển thị trên web.
- **Mobile BFF:** cung cấp chế độ xem sản phẩm đơn giản hơn, đánh giá và đề xuất tối ưu cho mobile. Xử lý các việc như thay đổi kích thước ảnh cho màn hình nhỏ; tổng hợp và điều chỉnh dữ liệu theo nhu cầu riêng của mobile frontend.
- **Smart TV BFF:** cung cấp thông tin sản phẩm, đánh giá và đề xuất phù hợp màn hình TV. Biến đổi dữ liệu để đáp ứng màn hình lớn và cách điều hướng đơn giản hơn, đồng thời tổng hợp dữ liệu theo yêu cầu của smart TV frontend.

BFF riêng cho từng frontend giúp ứng dụng tối ưu trải nghiệm trên nhiều nền tảng, đơn giản hóa phát triển frontend và giảm độ phức tạp của backend service.

Pattern cung cấp API phù hợp từng giao diện, chuyển phần tích hợp thích hợp ra khỏi frontend và cho phép từng backend phục vụ frontend phát triển độc lập.

---
[Trước: Event-driven architecture](11-event-driven.md) · [Mục lục](README.md) · [Tiếp: Generative AI và agentic AI](13-ai-workloads.md)
