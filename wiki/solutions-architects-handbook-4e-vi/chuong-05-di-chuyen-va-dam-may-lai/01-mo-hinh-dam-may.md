# Mô hình triển khai và dịch vụ đám mây

[Mục lục chương](README.md) · Trang PDF 214–220

Di chuyển lên đám mây giúp doanh nghiệp triển khai nhanh hơn, mở rộng ứng dụng, giảm ràng buộc hạ tầng, tăng khả năng phục hồi và chuẩn bị nền tảng cho dữ liệu, phân tích và AI. Kiến trúc sư cần xem cả hiện đại hóa ứng dụng, bảo mật, chi phí, kết nối lai, tuân thủ và năng lực vận hành. AI có thể đọc tài liệu, tìm phụ thuộc, soạn runbook, rà mã và tạo ca kiểm thử. Nhóm vẫn cần xác minh đề xuất, bảo vệ dữ liệu nhạy cảm, đặt chốt phê duyệt và quyết định theo rủi ro kinh doanh.

Chương đi từ mô hình đám mây, kiến trúc cloud-native qua chiến lược và các bước di chuyển, rồi đến tối ưu ứng dụng, kiến trúc lai, đa đám mây và CloudOps.

## Đám mây công cộng, riêng và lai

- **Công cộng.** Nhà cung cấp cấp máy ảo, ứng dụng, cơ sở dữ liệu, mạng và lưu trữ theo yêu cầu qua giao diện web hoặc API. Tính phí theo mức sử dụng có thể giảm tài nguyên nhàn rỗi. Sách ví mô hình này như dùng điện và trả tiền theo đơn vị tiêu thụ. Nhà cung cấp quản lý phần hạ tầng phía dưới, còn doanh nghiệp tiếp cận được cơ sở dữ liệu quản lý sẵn, phân tích, ML, GenAI, container, serverless, bảo mật và giám sát.
- **Riêng.** Một tổ chức sở hữu hoặc sử dụng riêng môi trường đám mây, có thể mở rộng trung tâm dữ liệu hiện hữu. Trong đám mây công cộng, hạ tầng vật lý có thể dùng chung và được cách ly logic. Khi giấy phép hoặc tuân thủ yêu cầu, khách hàng có thể chọn tài nguyên vật lý dành riêng.
- **Lai.** Kết nối đám mây công cộng với tài nguyên tại chỗ hoặc môi trường riêng. Các ràng buộc thường gặp gồm phụ thuộc hệ thống cũ, giấy phép, độ trễ, nơi lưu dữ liệu và tuân thủ. Ứng dụng, dữ liệu, định danh và vận hành cần phối hợp trong cả giai đoạn di chuyển lẫn sau đó.

Doanh nghiệp cũng có thể dùng nhiều nhà cung cấp để đáp ứng khả năng phục hồi, quy định, dữ liệu hoặc cần dịch vụ đặc thù. Mô hình này làm tăng độ phức tạp vận hành. Chọn theo yêu cầu workload, độ nhạy cảm dữ liệu và mục tiêu kinh doanh.

## Kiến trúc giải pháp trên đám mây công cộng

Đám mây công cộng có thể chuyển một phần chi phí vốn ban đầu (CapEx) thành chi phí vận hành (OpEx), giúp doanh nghiệp và startup thử nghiệm với khoản đầu tư ban đầu nhỏ hơn. Kiến trúc sư nhìn toàn bộ giải pháp, từ giao diện, nền tảng phát triển đến máy chủ, lưu trữ, cơ sở dữ liệu, tự động hóa, bàn giao và mạng.

### Kiến trúc đám mây công cộng

Môi trường ảo hóa có thể truy cập qua Internet hoặc kết nối riêng. Một số dịch vụ mở rộng hạ tầng đám mây đến cơ sở khách hàng, như AWS Outposts. Hạ tầng đa khách thuê chia sẻ năng lực tính toán và lưu trữ, với cách ly phần mềm và mạng logic. VPC tạo ranh giới mạng riêng tương tự trung tâm dữ liệu logic. Lưu trữ công cộng dùng dự phòng và sao chép qua nhiều trung tâm để tăng độ bền và sẵn sàng.

![Hình 5.1 — Các mô hình dịch vụ đám mây](assets/hinh-5.1.jpg)

*Hình 5.1 — Trách nhiệm theo mô hình dịch vụ. [Bản dịch nhãn](CHU-TRONG-HINH.md#hình-51).*

| Mô hình | Phân chia trách nhiệm trong hình |
|---|---|
| Tại chỗ | Khách hàng quản lý toàn bộ các tầng. |
| IaaS | Nhà cung cấp quản lý máy chủ, ảo hóa, lưu trữ và mạng. Khách hàng quản lý hệ điều hành, runtime, ứng dụng và dữ liệu. |
| PaaS | Nhà cung cấp quản lý thêm hệ điều hành và runtime, cả bảo trì và vá nền tảng. Nhóm ứng dụng tập trung logic nghiệp vụ và dữ liệu. |
| SaaS | Nhà cung cấp vận hành phần mềm sẵn dùng cùng các tầng bên dưới. Ví dụ trong sách gồm ChatGPT, Claude, Salesforce, ServiceNow, Microsoft 365 và Google Workspace. |

FaaS cung cấp hàm thực thi theo yêu cầu, ví dụ AWS Lambda, và hỗ trợ kiến trúc serverless được trình bày ở Chương 7. Ranh giới trong hình mô tả các tầng nhà cung cấp vận hành. Quyền người dùng, cấu hình và cách bảo vệ dữ liệu vẫn cần xác định theo trách nhiệm chia sẻ của dịch vụ.

### Các nhà cung cấp phổ biến

Sách dẫn ước tính thị trường hạ tầng đám mây năm 2025 đạt 419 tỷ USD. Quý IV/2025, AWS, Microsoft và Google có tỷ trọng ước tính 28%, 21% và 14%, cộng lại 63%. Số liệu quý kết thúc ngày 31/03/2026 được sách dẫn lần lượt là AWS 37,6 tỷ USD (+28% so cùng kỳ), Google Cloud 20 tỷ (+63%) và Intelligent Cloud của Microsoft 34,7 tỷ (+28%). Đó là số liệu phân khúc kinh doanh có phạm vi khác nhau, Microsoft không công bố riêng doanh thu Azure. [Nguồn ước tính Synergy Research Group](https://www.srgresearch.com/articles/genai-helps-drive-quarterly-cloud-revenues-to-119-billion-as-growth-rate-jumped-yet-again-in-q4) · [Số liệu theo bài dẫn trong sách](https://www.crn.com/news/cloud/2026/aws-vs-google-cloud-vs-microsoft-azure-q1-earnings-face-off)

- **AWS.** Nhiều dịch vụ hạ tầng và dữ liệu được quản lý, ví dụ Amazon Bedrock và Bedrock AgentCore cho mô hình và tác nhân. Đánh giá kết nối hệ thống, quản trị hành động tác nhân, vùng và chi phí.
- **Azure.** Đáng xem xét khi tổ chức dùng nhiều định danh, công cụ năng suất và nền tảng ứng dụng Microsoft. Sách lấy Microsoft Foundry Agent Service làm ví dụ. Đánh giá mức phù hợp với định danh, dữ liệu, bảo mật và kết nối lai.
- **Google Cloud.** Đáng cân nhắc khi dữ liệu phân tích, học máy và cloud-native là trọng tâm. Sách nêu Gemini Enterprise Agent Platform. Đánh giá pipeline dữ liệu, nền tảng ứng dụng, kiểm soát truy cập và vận hành.

So sánh vùng cung cấp, mô hình giá, tuân thủ, vị trí dữ liệu, tích hợp, bảo mật, khả năng phục hồi, lựa chọn mô hình AI, hệ sinh thái đối tác, hỗ trợ, tổng chi phí và kỹ năng đội ngũ. Thị phần là thông tin nền khi đánh giá từng workload.

[Tiếp theo — Kiến trúc cloud-native](02-cloud-native.md)
