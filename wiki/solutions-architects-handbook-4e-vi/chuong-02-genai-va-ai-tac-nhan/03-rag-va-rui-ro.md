# Tình huống doanh nghiệp với RAG và quản lý rủi ro GenAI

[Nội dung chương](README.md) · Trang PDF gốc 95–100

## Tạo nội dung và tri thức bằng RAG trong doanh nghiệp

Một trong những điểm khởi đầu phổ biến, thực tế khi doanh nghiệp tiếp nhận GenAI là tạo nội dung, tri thức theo nhu cầu riêng. Kiến trúc sư thường gặp tình huống này sớm vì nó đem lại giá trị kinh doanh dễ thấy với độ phức tạp tương đối thấp.

Nhiều tổ chức dành nhiều thời gian để tạo, tìm kiếm, tóm tắt thông tin. Công việc gồm viết nội dung tiếp thị, chuẩn bị tài liệu nội bộ, trả lời khách hàng, tạo tài liệu đào tạo và tìm kiếm trong lượng tri thức doanh nghiệp lớn. GenAI hỗ trợ bằng câu trả lời tự nhiên dựa trên thông tin hiện có.

Ví dụ thường gặp là trợ lý tri thức nội bộ. Nhân viên khó tìm đúng thông tin phân tán trong wiki, tài liệu, email, hệ thống ticket. Trợ lý GenAI có thể trả lời câu hỏi ngôn ngữ tự nhiên bằng cách truy xuất, tóm tắt thông tin liên quan, thay cho việc nhân viên tìm thủ công trên nhiều hệ thống. Điều này nâng năng suất, giảm phụ thuộc chuyên gia cho câu hỏi thường ngày.

Một tình huống phổ biến khác là tạo nội dung cho nhóm tiếp thị, truyền thông. GenAI hỗ trợ soạn blog, mô tả sản phẩm, email, nội dung mạng xã hội. Con người vẫn cần rà soát, nhưng thời gian tạo bản nháp đầu tiên giảm đáng kể, giúp nhóm tập trung vào sáng tạo, sự phù hợp thương hiệu và thông điệp chiến lược.

Hỗ trợ khách hàng cũng thường áp dụng cách này. GenAI tạo câu trả lời tự nhiên hơn, có xét ngữ cảnh, giúp xử lý câu hỏi phổ biến, hướng dẫn quy trình và chuyển vấn đề phức tạp cho nhân viên khi cần. Về kiến trúc, cách làm giảm tải vận hành, duy trì trải nghiệm khách hàng nhất quán.

> **Ghi chú trong sách.** Trong các tình huống này, GenAI hỗ trợ, tăng năng lực cho con người. Trách nhiệm của kiến trúc sư là xác định rõ nơi sử dụng AI, nơi cần người kiểm chứng và cách giám sát đầu ra về chất lượng, tuân thủ.

Trong ứng dụng doanh nghiệp, quyền truy cập nguồn dữ liệu và hệ thống nghiệp vụ của mô hình cần được kiểm soát. Luồng ứng dụng cần kiểm soát truy cập người dùng, chuyển yêu cầu tới tác nhân, gọi mô hình nền tảng, truy xuất tri thức doanh nghiệp đáng tin cậy và ghi nhận hoạt động để quản trị, kiểm toán. Sơ đồ sau minh họa kiến trúc đơn giản bằng dịch vụ AWS.

> **Ghi chú đối chiếu bản gốc.** Đoạn trang PDF 96 có thêm cụm “retrieves the foundation model” ngay sau “invokes the FM”. Có thể hiểu sát chữ là “truy xuất mô hình nền tảng”; bản dịch dùng cách diễn đạt gọi mô hình trong luồng trên, còn cụm gốc được giữ tại đây để tiện đối chiếu.

![Hình 2.3 — Trợ lý tri thức doanh nghiệp sử dụng RAG](assets/hinh-2.3.png)

*Hình 2.3 — Trợ lý tri thức doanh nghiệp sử dụng RAG. Hình gốc từ sách. [Bản dịch chữ trong hình](CHU-TRONG-HINH.md).*

Yêu cầu đi vào qua kênh được kiểm soát như giao diện chat, giao diện quy trình hoặc ứng dụng gọi API. Lớp API, truy cập xác thực yêu cầu, định tuyến đến môi trường chạy tác nhân. Tác nhân gọi FM qua Amazon Bedrock, truy xuất ngữ cảnh đáng tin từ lớp tri thức doanh nghiệp, có thể gồm tài liệu Amazon S3, chỉ mục vector, dữ liệu vận hành có cấu trúc. Chính sách IAM, hàng rào bảo vệ, log kiểm toán và giám sát áp dụng xuyên suốt để hệ thống an toàn, truy vết được, dễ vận hành production.

Mẫu này phù hợp các nguyên tắc mở rộng, liên kết lỏng, bảo mật, tự động hóa. Lớp GenAI kết nối lỏng với backend qua API, cho phép mở rộng độc lập từng thành phần, phát triển hệ thống và giữ quy trình hiện có hoạt động ổn định. Khi nhu cầu tăng, bạn có thể mở rộng ngang, tối ưu hiệu năng, duy trì độ tin cậy.

Sơ đồ cũng nhấn mạnh bảo mật, quản trị. Chương 10 trình bày việc áp dụng bảo mật ở mọi lớp. Với tạo tri thức doanh nghiệp, cần xác thực, phân quyền, che dữ liệu, log kiểm toán, kiểm tra tuân thủ trước khi trả kết quả. Dữ liệu doanh nghiệp thô cần được bảo vệ bằng kiểm soát phù hợp. Kiến trúc sư phải xác định ranh giới tin cậy, chính sách truy cập dữ liệu rõ ràng.

Về vận hành, kiến trúc cần được giám sát, cải tiến liên tục. Theo dõi độ trễ, chất lượng phản hồi, token sử dụng, chi phí, chất lượng truy xuất, xử lý lỗi. Đo chất lượng trên tập tác vụ đại diện đã rà soát, chấm câu trả lời về độ chính xác thực tế, liên quan, đầy đủ, bám nguồn được phê duyệt và tuân thủ chính sách. Trong production, lấy mẫu cho người rà soát, theo dõi sửa lỗi, chuyển cấp và người dùng có hoàn thành tác vụ không. So sánh các chỉ số sau mỗi thay đổi mô hình, prompt, pipeline truy xuất. Tự động hóa, khả năng quan sát giúp trợ lý tin cậy dưới tải doanh nghiệp, duy trì trải nghiệm người dùng.

Chương 8 phát triển nền tảng này thành mẫu phức tạp hơn, có thể suy luận, lập kế hoạch, tích hợp nhiều dịch vụ và hoạt động tự chủ trong ràng buộc xác định. Hành trình đi từ tạo nội dung, tri thức theo nhu cầu đến hệ thống AI thông minh, tin cậy, đạt mức doanh nghiệp và phù hợp mục tiêu kinh doanh.

## Rủi ro GenAI và biện pháp giảm thiểu bằng kiến trúc

GenAI mang lại lợi ích và rủi ro cần hiểu rõ. Một số rủi ro phát sinh khi triển khai trong doanh nghiệp, như quyền riêng tư dữ liệu, chi phí tăng, kiểm soát truy cập yếu, phụ thuộc quá mức. Một số khác xuất hiện khi tổ chức huấn luyện, tinh chỉnh mô hình, gồm huấn luyện thiếu ổn định, mode collapse, overfitting, biểu diễn tiềm ẩn kém và thiếu sót đánh giá.

Sơ đồ nêu các rủi ro doanh nghiệp chính. Bảng tiếp theo gắn rủi ro với biện pháp kiến trúc thực tế và yêu cầu giám sát của con người.

![Hình 2.4 — Các rủi ro chính trong kiến trúc GenAI](assets/hinh-2.4.png)

*Hình 2.4 — Các rủi ro chính trong kiến trúc GenAI. Hình gốc từ sách. [Bản dịch chữ trong hình](CHU-TRONG-HINH.md).*

Cần quản lý cả độ chính xác câu trả lời, quyền riêng tư, chi phí, sử dụng sai, độ tin cậy và nguy cơ người dùng quá phụ thuộc đầu ra. Kiến trúc sư xử lý bằng nguồn đáng tin, kiểm soát quyền, quản lý token, cơ chế AI có trách nhiệm, phương án dự phòng và người rà soát quyết định rủi ro cao.

| Rủi ro | Ví dụ | Biện pháp kiến trúc | Giám sát của con người |
|---|---|---|---|
| Ảo giác | Mô hình trả lời tự tin nhưng thiếu bằng chứng. | RAG, dẫn nguồn, kiểm chứng câu trả lời, chuyển sang phương án dự phòng khi thiếu bằng chứng. | Rà soát câu trả lời liên quan quy định, tài chính, ảnh hưởng khách hàng. |
| Quyền riêng tư dữ liệu | Lộ dữ liệu nhạy cảm của khách hàng, nhân viên hoặc dữ liệu thuộc quản lý chuyên ngành. | Lọc theo định danh, che dữ liệu, mã hóa, cô lập, log kiểm toán. | Chuyên viên quyền riêng tư hoặc tuân thủ rà soát việc sử dụng dữ liệu rủi ro cao. |
| Chi phí tăng | Prompt dài, gọi lặp lại, cửa sổ ngữ cảnh lớn làm tăng chi phí. | Ngân sách token, cache, định tuyến mô hình, tóm tắt, bảng theo dõi sử dụng. | Nghiệp vụ phê duyệt triển khai quy mô lớn hoặc tự động hóa chi phí cao. |
| Độ tin cậy biến động | Prompt tương tự tạo đầu ra khác hoặc cách diễn đạt thiếu nhất quán. | Mẫu chuẩn, kiểm tra bằng logic xác định, kiểm chứng schema, kiểm thử hồi quy. | Rà soát khi thay đổi lời văn ảnh hưởng ý nghĩa pháp lý, tuân thủ, khách hàng. |
| Sử dụng sai và thiên lệch | Nội dung gây hại, thiên lệch, vi phạm chính sách. | Lọc nội dung, kiểm tra chính sách, bộ phân loại an toàn, chuyển cấp. | Rà soát quyết định nhạy cảm, thông tin gửi ra ngoài. |
| Huấn luyện thiếu ổn định | Huấn luyện mô hình riêng hành xử khó dự đoán hoặc không hội tụ. | Theo dõi chỉ số huấn luyện, điều chỉnh siêu tham số, dùng tập kiểm chứng, quay lại phiên bản trước. | Chủ sở hữu mô hình phê duyệt trước khi đưa lên production. |
| Mode collapse | GAN hoặc mô hình tạo sinh tạo đầu ra ít đa dạng. | Đánh giá đa dạng, điều chỉnh chiến lược huấn luyện, kiểm tra trên mẫu đại diện. | Chuyên gia rà soát dữ liệu tổng hợp dùng cho nghiệp vụ hoặc huấn luyện mô hình. |
| Biểu diễn tiềm ẩn kém | VAE hoặc không gian embedding không nắm bắt mẫu hữu ích. | Đánh giá chất lượng không gian tiềm ẩn, sai số tái tạo, phân cụm, giá trị cho tác vụ tiếp theo. | Nhóm khoa học dữ liệu rà soát trước khi dựa vào hiểu biết được tạo ra. |

*Bảng 2.3 — Rủi ro doanh nghiệp và biện pháp giảm thiểu khi dùng GenAI.*

Hiểu rủi ro giúp thiết kế hệ thống có năng lực, được kiểm soát, an toàn, phù hợp tiêu chuẩn doanh nghiệp. Khi kiến trúc nâng mức tự động hóa, việc quản lý rủi ro càng quan trọng. Các phần tiếp theo xem rủi ro ảnh hưởng quá trình chuyển từ GenAI đơn giản sang kiến trúc AI tác nhân có kiểm soát, hướng mục tiêu ra sao.

[Tiếp theo — AI tác nhân và vòng lặp hoạt động](04-ai-tac-nhan-va-vong-lap.md)
