# Nền tảng kiến trúc giải pháp và vai trò kiến trúc sư

[Nội dung chương](README.md) · Trang PDF gốc 44–50

## Mở đầu

Chào mừng bạn đến với ấn bản thứ tư của *Solutions Architect's Handbook*. Vai trò kiến trúc sư giải pháp tiếp tục thay đổi khi các tổ chức hiện đại hóa ứng dụng, sử dụng nền tảng đám mây, khai thác dữ liệu hiệu quả hơn và đưa AI tạo sinh cùng AI tác nhân vào quy trình nghiệp vụ thực tế. Chương này đặt nền tảng bằng cách giải thích kiến trúc sư giải pháp làm gì, vai trò này khác nhau ra sao giữa các tổ chức và những kỹ năng giúp bạn thành công.

Kiến trúc sư giải pháp làm việc cùng các nhóm nghiệp vụ, sản phẩm, kỹ thuật, bảo mật, vận hành và lãnh đạo để chuyển mục tiêu kinh doanh thành giải pháp công nghệ có thể triển khai. Bạn phân tích yêu cầu, xác định ràng buộc, đánh giá sự đánh đổi, đề xuất phương án kiến trúc và hướng dẫn các nhóm trong quá trình triển khai, vận hành. Trong ấn bản thứ tư, bạn cũng sẽ thấy mức độ trưởng thành trong việc sử dụng đám mây, GenAI và AI tác nhân thay đổi cách kiến trúc sư kiểm chứng ý tưởng, quản trị hệ thống và thiết kế hướng đến kết quả thực tế.

Chương này trình bày các chủ đề sau.

- Kiến trúc giải pháp là gì?
- Kiến trúc giải pháp trên đám mây công cộng.
- Vai trò của kiến trúc sư giải pháp.
- Sự phát triển của vai trò kiến trúc sư giải pháp trong thời đại AI tạo sinh.
- Tìm hiểu trách nhiệm của kiến trúc sư giải pháp.
- Kiến trúc sư giải pháp trong tổ chức Agile.
- Những khó khăn thường gặp trong vai trò kiến trúc sư giải pháp.
- Lộ trình nghề nghiệp và phát triển kỹ năng dành cho kiến trúc sư giải pháp.

Kết thúc chương này, bạn sẽ hiểu vai trò, các trách nhiệm chính và những kỹ năng kiến trúc sư giải pháp cần phát triển. Bạn cũng sẽ thấy kiến trúc đám mây, AI tạo sinh và AI tác nhân đang thay đổi cách kiến trúc sư đánh giá phương án, truyền đạt quyết định và hướng dẫn triển khai các giải pháp hiện đại.

> **Ghi chú trong sách — Tải bản PDF.** Khi mua sách, bạn nhận được bản PDF không có DRM, bộ mã nguồn và nhiều quyền lợi riêng. Để mở các quyền lợi này, hãy làm theo phần “Quyền lợi miễn phí đi kèm sách” trong Lời nói đầu.

## Kiến trúc giải pháp là gì?

Cách hiểu về kiến trúc giải pháp có thể khác nhau tùy góc nhìn của từng chuyên gia và tổ chức. Về cốt lõi, kiến trúc giải pháp là việc xác định và hình dung các khía cạnh của một giải pháp kinh doanh, đồng thời xem xét cả yếu tố chiến lược lẫn các hoạt động, giao dịch cụ thể.

Ở góc độ chiến lược, kiến trúc sư giải pháp xây dựng tầm nhìn dài hạn cho một ứng dụng phần mềm. Tầm nhìn này giúp giải pháp tiếp tục phù hợp, thích ứng được với thay đổi trong tương lai và có thể mở rộng để đáp ứng nhu cầu người dùng, khối lượng công việc ngày càng tăng.

Ở góc độ triển khai trước mắt, kiến trúc giải pháp tập trung vào nhu cầu hiện tại của doanh nghiệp. Công việc này bao gồm thiết kế ứng dụng đủ khả năng xử lý khối lượng công việc hiện có và giải quyết hiệu quả những vấn đề hằng ngày của tổ chức.

Phạm vi kiến trúc giải pháp còn bao gồm toàn bộ hệ thống, từ hạ tầng, mạng, bảo mật, yêu cầu tuân thủ đến vận hành, chi phí và độ tin cậy.

Bằng cách xem xét các yếu tố này, kiến trúc sư giải pháp tạo ra một bản thiết kế tổng thể để hướng dẫn phát triển và triển khai giải pháp. Bản thiết kế vừa đáp ứng nhu cầu hiện tại của doanh nghiệp, vừa tạo nền tảng cho sự phát triển và thành công về sau.

## Lợi ích của kiến trúc giải pháp

Kiến trúc giải pháp quan trọng vì nhiều lý do. Trước hết, nó tạo nền tảng vững chắc cho việc phát triển phần mềm doanh nghiệp. Khi dự án lớn hơn và các nhóm làm việc ở nhiều địa điểm, một kiến trúc được xác định rõ giúp hệ thống phát triển bền vững về lâu dài và các nhóm phối hợp hiệu quả.

Kiến trúc giải pháp đáp ứng những nhu cầu đa dạng của giải pháp trong khi vẫn phù hợp với bối cảnh kinh doanh chung. Nó bao quát nền tảng công nghệ, các thành phần ứng dụng, yêu cầu dữ liệu, nhu cầu nguồn lực và các yêu cầu phi chức năng quan trọng, gọi tắt là **NFR — Non-Functional Requirements**. Các NFR bao gồm khả năng mở rộng, độ tin cậy, hiệu năng, tính sẵn sàng, bảo mật và khả năng bảo trì. Xem xét đầy đủ các yếu tố này giúp giải pháp đáp ứng tiêu chuẩn và kỳ vọng cần thiết.

![Hình 1.1 — Các đặc tính có lợi của kiến trúc giải pháp](assets/hinh-1.1.png)

*Hình 1.1 — Các đặc tính có lợi của kiến trúc giải pháp. Hình gốc từ sách. [Bản dịch chữ trong hình](CHU-TRONG-HINH.md).*

Hình trên thể hiện các đặc tính sau của một kiến trúc giải pháp tốt.

- **Gắn kết kinh doanh với công nghệ.** Kiến trúc sư chuyển mục tiêu kinh doanh thành định hướng kỹ thuật mà các nhóm có thể thiết kế, xây dựng, bảo vệ và vận hành.
- **Khả năng dự báo khi triển khai.** Kiến trúc rõ ràng giúp các nhóm hiểu phạm vi, các phụ thuộc, thứ tự thực hiện, rủi ro và các mốc triển khai.
- **Khả năng mở rộng và thích ứng.** Kiến trúc giúp giải pháp phát triển theo nhu cầu người dùng, tính năng mới, nhu cầu tích hợp và sự thay đổi trong ưu tiên kinh doanh.
- **Quản lý rủi ro và tuân thủ.** Việc rà soát kiến trúc giúp phát hiện sớm rủi ro về bảo mật, quyền riêng tư, tính sẵn sàng, quy định và vận hành trong vòng đời triển khai.
- **Tối ưu chi phí và lợi tức đầu tư, ROI.** Quyết định kiến trúc ảnh hưởng đến chi phí hạ tầng, giấy phép, công sức vận hành, cơ hội tự động hóa và hiệu quả đầu tư dài hạn.
- **Phối hợp các bên liên quan.** Sơ đồ kiến trúc, hồ sơ quyết định và thảo luận về sự đánh đổi giúp các nhóm nghiệp vụ, sản phẩm, kỹ thuật, bảo mật và vận hành có chung cách hiểu.

Sau phần tổng quan về kiến trúc giải pháp và lợi ích, chúng ta xem kiến trúc giải pháp thay đổi ra sao trên đám mây công cộng.

## Kiến trúc giải pháp trên đám mây công cộng

Kiến trúc đám mây công cộng hiện là một phần kiến thức nền tảng của nhiều kiến trúc sư giải pháp. Các nhà cung cấp đám mây cung cấp theo nhu cầu những dịch vụ tính toán, lưu trữ, mạng, cơ sở dữ liệu, phân tích, bảo mật, AI và vận hành. Điều này thay đổi tư duy kiến trúc vì bạn còn phải thiết kế cho khả năng co giãn, dịch vụ được quản lý, tự động hóa, khả năng chống chịu và kiểm soát chi phí, bên cạnh hạ tầng cố định.

Bạn cần nắm sự khác nhau ở mức tổng quan giữa đám mây công cộng, đám mây riêng và đám mây lai. Đám mây công cộng cung cấp hạ tầng dùng chung do nhà cung cấp quản lý và cho phép tiếp cận dịch vụ nhanh chóng. Đám mây riêng cho một tổ chức quyền kiểm soát môi trường lớn hơn. Mô hình lai kết nối hệ thống tại chỗ với dịch vụ đám mây công cộng khi khối lượng công việc, dữ liệu, độ trễ, yêu cầu tuân thủ hoặc các phụ thuộc hệ thống cũ đòi hỏi hai môi trường cùng hoạt động.

Tư duy cloud-native cũng thay đổi cách thiết kế ứng dụng hiện đại. Bạn có thể sử dụng container, hàm serverless, cơ sở dữ liệu được quản lý, tích hợp hướng sự kiện, dịch vụ quan sát hệ thống và nền tảng AI, bên cạnh việc triển khai máy ảo. AI tác nhân đặt thêm các câu hỏi về quyền truy cập mô hình, quyền sử dụng công cụ, truy xuất ngữ cảnh, trạng thái quy trình, phê duyệt của con người, giám sát và khả năng kiểm toán. Chương 5, *Di chuyển lên đám mây và thiết kế kiến trúc đám mây lai*, sẽ trình bày sâu hơn các chủ đề kiến trúc đám mây và AI này.

## Vai trò của kiến trúc sư giải pháp

Kiến trúc sư giải pháp giữ vai trò thiết yếu trong việc xác định cách tổ chức và triển khai một giải pháp. Họ thiết kế hệ thống tổng thể cùng cách các hệ thống tích hợp với nhau giữa các nhóm. Họ làm việc với các bên liên quan phía nghiệp vụ để xác định kết quả mong đợi và giúp nhóm kỹ thuật hiểu rõ mục tiêu triển khai.

Hình 1.2 thể hiện vòng đời triển khai giải pháp. Kiến trúc sư giải pháp tham gia tất cả các giai đoạn thiết kế và triển khai.

![Hình 1.2 — Vòng đời triển khai giải pháp](assets/hinh-1.2.png)

*Hình 1.2 — Vòng đời triển khai giải pháp. Hình gốc từ sách. [Bản dịch chữ trong hình](CHU-TRONG-HINH.md).*

Vòng đời gồm các giai đoạn sau, mỗi giai đoạn đều có sự tham gia của kiến trúc sư giải pháp.

1. **Yêu cầu và tầm nhìn kinh doanh.** Làm việc với các bên liên quan phía nghiệp vụ để hiểu tầm nhìn của họ.
2. **Phân tích yêu cầu và tầm nhìn kỹ thuật.** Phân tích yêu cầu, xác định tầm nhìn kỹ thuật để thực hiện chiến lược kinh doanh.
3. **Làm nguyên mẫu và đề xuất.** Lựa chọn công nghệ thông qua việc xây dựng bản kiểm chứng ý tưởng, gọi là **POC — Proof of Concept**, và trình diễn nguyên mẫu.
4. **Thiết kế giải pháp.** Xây dựng thiết kế phù hợp với tiêu chuẩn tổ chức, phối hợp với những nhóm chịu ảnh hưởng.
5. **Phát triển.** Làm việc cùng nhóm phát triển, đóng vai trò cầu nối giữa nghiệp vụ và kỹ thuật.
6. **Tích hợp và kiểm thử.** Đảm bảo giải pháp cuối cùng hoạt động như mong đợi, đáp ứng mọi yêu cầu chức năng và phi chức năng.
7. **Triển khai.** Phối hợp với nhóm phát triển và nhóm triển khai để đưa hệ thống vào sử dụng thuận lợi, hướng dẫn xử lý các vấn đề phát sinh.
8. **Vận hành và bảo trì.** Đảm bảo có ghi log và giám sát, hướng dẫn mở rộng hệ thống và khôi phục sau thảm họa khi cần.

Vòng đời này có tính lặp. Sau khi ứng dụng chạy trên môi trường production và được khách hàng sử dụng, phản hồi có thể tạo ra yêu cầu mới, góp phần định hình tầm nhìn sản phẩm cho những lần cải tiến tiếp theo.

Kiến trúc sư giải pháp chịu trách nhiệm chính ở giai đoạn thiết kế giải pháp với các công việc sau.

- Ghi lại các tiêu chuẩn của giải pháp.
- Xác định thiết kế tổng thể.
- Xác định cách tích hợp giữa các hệ thống.
- Xác định các giai đoạn thực hiện giải pháp.
- Xác định phương pháp triển khai.
- Xác định phương pháp giám sát và cảnh báo.
- Ghi lại ưu điểm và nhược điểm của các lựa chọn thiết kế.
- Ghi lại yêu cầu kiểm toán và tuân thủ.

Họ còn hỗ trợ quản lý dự án ước lượng nguồn lực, chi phí, xác định tiến độ, các cột mốc, đợt phát hành và kế hoạch hỗ trợ. Họ tham gia từ thiết kế đến bàn giao, ra mắt giải pháp, giúp nhóm phát triển vượt qua trở ngại bằng chuyên môn và góc nhìn tổng thể.

Tùy quy mô và độ phức tạp, một nhóm có thể cần nhiều kiến trúc sư giải pháp. Cuốn sách đề cập vai trò này theo nghĩa chung, nhưng trong thực tế bạn sẽ gặp nhiều chức danh tùy cơ cấu tổ chức, chẳng hạn kiến trúc sư giải pháp doanh nghiệp, kiến trúc sư phần mềm hoặc kiến trúc sư kỹ thuật. Các phần tiếp theo làm rõ nét riêng của từng chức danh. Trách nhiệm giữa các vai trò có thể chồng lấn tùy tổ chức.

Có thể phân kiến trúc sư giải pháp thành hai nhóm, tổng quát và chuyên sâu. Kiến trúc sư tổng quát có kiến thức rộng trên nhiều lĩnh vực kỹ thuật, hiểu toàn diện các khía cạnh kiến trúc và đưa ra định hướng tổng thể. **Kiến trúc sư giải pháp chuyên sâu — Specialist Solutions Architect, SSA** có chuyên môn sâu về lĩnh vực cụ thể, chẳng hạn dữ liệu lớn, bảo mật, mạng hoặc một ngành nghề, để đưa ra hướng dẫn chi tiết trong chuyên môn đó.

Trong nhiều trường hợp, kiến trúc sư tổng quát phối hợp với các SSA theo yêu cầu và độ phức tạp của dự án. Sự phối hợp này tận dụng được chuyên môn sâu và giữ kiến trúc tổng thể nhất quán, tích hợp tốt.

Sự hiện diện của cả hai nhóm tạo cách tiếp cận cân bằng, toàn diện đối với kiến trúc giải pháp. Các quyết định và đề xuất vừa phù hợp nhu cầu dự án, vừa có chiều rộng lẫn chiều sâu kiến thức.

[Tiếp theo — Các vai trò tổng quát](02-cac-vai-tro-tong-quat.md)
