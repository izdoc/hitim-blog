# Quản lý hoạt động giám sát hiệu năng

[Mục lục chương](README.md) · Trang PDF 471–472, đến trước “Summary”.

**Performance monitoring** giúp phát hiện vấn đề và chủ động giảm ảnh hưởng đến người dùng cuối.

Hãy thiết lập **performance baseline** (mốc hiệu năng) và cảnh báo cho đội ngũ khi chỉ số vượt ngưỡng. Ví dụ, một ứng dụng di động có thể đặt mục tiêu tải trong 3 giây ở một percentile và khoảng thời gian đo đã thống nhất. Cảnh báo có thể kích hoạt một hành động tự động đã được kiểm thử, chẳng hạn thêm node vào cluster ứng dụng web để giảm tải request trên mỗi node.

Hãy theo dõi các chỉ số mức dịch vụ như p50, p90, p95 và p99 latency, tỷ lệ lỗi, mức bão hòa tài nguyên (**saturation**), queue depth, cache hit ratio, thời gian chờ database và thời gian model inference. Độ trễ theo **percentile** giúp thấy trải nghiệm của những người nhận phản hồi chậm nhất, vốn có thể bị che khuất nếu chỉ nhìn số trung bình. Với tính năng AI, theo dõi thêm thời gian retrieval, kích thước prompt, time to first token, tổng thời gian sinh nội dung, thời lượng tool call và thời gian hoàn thành workflow.

Có thể dùng công cụ bên thứ ba như **Splunk** hoặc dịch vụ AWS như **Amazon CloudWatch** để thu thập metric của ứng dụng và hạ tầng khi đã cấu hình instrumentation và tích hợp cần thiết.

Có hai cách giám sát chính.

- **Active monitoring (giám sát chủ động).** Mô phỏng hoạt động người dùng bằng các kịch bản đã biết để tái hiện trải nghiệm và phát hiện vấn đề sớm. Dữ liệu ứng dụng và workload luôn thay đổi, nên cần duy trì hoạt động này liên tục, song song với passive monitoring. Chạy trên các môi trường development, test và production để phát hiện vấn đề trước khi ảnh hưởng đến người dùng.
- **Passive monitoring (giám sát thụ động).** Thu thập dữ liệu từ hoạt động thực tế để phát hiện các mẫu chưa biết theo thời gian thực. Với ứng dụng web, có thể thu metric từ trình duyệt cùng thông tin vị trí địa lý, loại trình duyệt và loại thiết bị để hiểu trải nghiệm người dùng và hiệu năng theo khu vực. Giám sát bao gồm tiếp nhận, xử lý và trực quan hóa lượng lớn dữ liệu.

Hiệu năng luôn đi kèm chi phí. Ứng dụng nội bộ như chấm công và nhân sự có thể cần mức hiệu năng thấp hơn sản phẩm hướng ra bên ngoài như thương mại điện tử. Ứng dụng giao dịch có thể cần hiệu năng rất cao và yêu cầu đầu tư nhiều hơn. Hãy cân bằng độ bền dữ liệu (**durability**), tính nhất quán (**consistency**), chi phí và hiệu năng theo nhu cầu của ứng dụng. Các chương sau sẽ giới thiệu thêm phương pháp và công cụ giám sát. Chương 12 (*Operational Excellence Considerations*) sẽ đi sâu vào monitoring và cảnh báo.

Theo dõi và cải thiện hiệu năng đòi hỏi thu thập nhiều dữ liệu và phân tích các mẫu. Hiểu **access pattern** giúp chọn cách tối ưu phù hợp. Duy trì active monitoring cùng passive monitoring giúp ứng dụng giữ hiệu năng ổn định.

---

[Phần trước — Kiểm thử hiệu năng](08-kiem-thu-hieu-nang.md) · [Mục lục chương](README.md) · [Phần tiếp theo — Tổng kết](10-tong-ket.md)
