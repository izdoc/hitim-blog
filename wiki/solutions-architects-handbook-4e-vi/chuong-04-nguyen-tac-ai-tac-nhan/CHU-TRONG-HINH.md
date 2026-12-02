# Bản dịch chữ trong hình minh họa

[Nội dung chương](README.md)

Chín hình dưới giữ nguyên ảnh nhúng trong PDF. Bảng dịch các nhãn và mô tả để tra cứu khi đọc.

## Hình 4.1

| Nhãn | Diễn giải trong hình |
|---|---|
| Copilot hỗ trợ | Con người quyết định, AI đề xuất. |
| Tác nhân dùng công cụ | Một tác nhân gọi công cụ được duyệt. |
| Tác nhân dựa trên RAG | Kết quả truy xuất định hình quyết định và câu trả lời. |
| Điều phối bằng quy trình | Trạng thái quy trình quản lý các bước của tác nhân. |
| Lập kế hoạch và thực thi | Bộ lập kế hoạch chia nhỏ việc, bộ thực thi hành động. |
| Nhiều tác nhân | Tác nhân chuyên biệt cộng tác. |

## Hình 4.2

| Nhãn gốc | Tiếng Việt |
|---|---|
| Goal and policy context | Mục tiêu và ngữ cảnh chính sách |
| Planner | Bộ lập kế hoạch |
| Executor | Bộ thực thi |
| Critic / evaluator | Bộ phản biện / đánh giá |
| Short-term state | Trạng thái ngắn hạn |
| Long-term memory | Bộ nhớ dài hạn |
| Tool gateway | Cổng công cụ |

Mục tiêu, chính sách đi vào bộ lập kế hoạch. Bộ lập kế hoạch có trạng thái ngắn hạn, chuyển việc sang bộ thực thi. Sơ đồ nối bộ thực thi với bộ nhớ dài hạn và bộ đánh giá, nối bộ đánh giá đến cổng công cụ và cổng công cụ trở về bộ thực thi.

## Hình 4.3

| Mẫu | Nhãn gốc | Tiếng Việt |
|---|---|---|
| Giám sát tập trung | Centralized supervisor | Giám sát tập trung |
| Giám sát tập trung | Supervisor | Bộ giám sát |
| Giám sát tập trung | Research / Risk / Action | Nghiên cứu / Rủi ro / Hành động |
| Giám sát tập trung | Critic | Bộ phản biện |
| Nhóm phân cấp | Hierarchical teams | Nhóm phân cấp |
| Nhóm phân cấp | Lead agent | Tác nhân trưởng |
| Nhóm phân cấp | Task routing | Định tuyến tác vụ |
| Nhóm phân cấp | Domain lead / Ops lead | Đầu mối chuyên môn / Đầu mối vận hành |
| Nhóm phân cấp | Delegation | Giao việc |
| Nhóm phân cấp | Worker A / Worker B | Tác nhân thực thi A / B |
| Cộng tác ngang hàng | Peer collaboration | Cộng tác ngang hàng |
| Cộng tác ngang hàng | Agent A / B / C | Tác nhân A / B / C |
| Cộng tác ngang hàng | Shared context and policy boundary | Ranh giới ngữ cảnh chung và chính sách |
| Cộng tác ngang hàng | Shared state / Policy check | Trạng thái chung / Kiểm tra chính sách |

## Hình 4.4

| Tầng | Thành phần chính | Quyết định kiến trúc |
|---|---|---|
| Trải nghiệm | Giao diện chat, giao diện quy trình, hàng đợi rà soát, thông báo | Cách người dùng gửi mục tiêu, xem kế hoạch, duyệt và phản hồi. |
| Điều khiển | Kho đăng ký mục tiêu, bộ máy chính sách, trạng thái tác vụ, dịch vụ phê duyệt, dịch vụ kiểm toán | Tác nhân được làm gì, khi nào dừng, ghi quyết định thế nào. |
| Môi trường chạy tác nhân | Bộ lập kế hoạch, thực thi, phản biện, định tuyến, cổng mô hình | Thành phần nào dùng mô hình hoặc dịch vụ xác định, giao tiếp ra sao. |
| Tri thức và bộ nhớ | Kho vector, chỉ mục tài liệu, kho sự kiện, tóm tắt, metadata | Ngữ cảnh nào được lấy, lưu, tóm tắt, xóa và kiểm soát truy cập. |
| Công cụ và tích hợp | Cổng công cụ, bộ kết nối API, bus sự kiện, bộ máy quy trình | Hành động chỉ đọc, đảo ngược được, không đảo ngược hoặc cần phê duyệt. |
| Vận hành | Telemetry, đánh giá, ứng phó sự cố, giám sát chi phí | Cách theo dõi, cải thiện, giới hạn tốc độ và quay lui hành vi. |

## Hình 4.5

| Nguyên tắc | Quyết định liên quan trong hình |
|---|---|
| Tự chủ | Cấp rủi ro, phê duyệt, điều kiện dừng. |
| Mô-đun hóa | Bộ lập kế hoạch, thực thi, bộ nhớ, phản biện, công cụ. |
| Ngữ cảnh và bộ nhớ | Trạng thái ngắn hạn, bộ nhớ dài hạn, truy xuất. |
| Cộng tác | Bộ giám sát, phân cấp, hợp đồng ngang hàng, giao thức. |
| Suy luận | Vòng lập kế hoạch, hành động, rà soát. Kiểm tra quy tắc. Suy luận có công cụ. |
| Quản trị | Kiểm toán, minh bạch, drift, trách nhiệm giải trình. |

## Hình 4.6

| Tầng | Nhãn thành phần trong hình |
|---|---|
| Lớp điều khiển | Kho đăng ký mục tiêu, bộ máy chính sách, bộ lập kế hoạch, quy trình phê duyệt, log kiểm toán. |
| Lớp thực thi | Môi trường chạy tác nhân, dịch vụ bộ nhớ, cổng công cụ, dịch vụ API, nền tảng dữ liệu. |

Mũi tên đi từ lớp điều khiển xuống lớp thực thi.

## Hình 4.7

| Khối | Nội dung |
|---|---|
| Mục tiêu người dùng | Yêu cầu kinh doanh hoặc tác vụ do người dùng gửi. |
| Bộ lập kế hoạch | Chia mục tiêu thành bước và chọn hành động tiếp theo. |
| Bộ phản biện kế hoạch | Rà kế hoạch, kiểm tra rủi ro và yêu cầu sửa khi cần. |
| Bộ thực thi | Gọi công cụ, API, quy trình và dịch vụ được duyệt. |
| Bộ phản biện đầu ra | Xác minh đầu ra, bằng chứng và mức sẵn sàng hành động. |
| Bộ nhớ | Lấy ngữ cảnh đáng tin và lưu trạng thái tác vụ hữu ích. |
| Kết quả | Trả phản hồi, đề xuất hoặc hành động được phê duyệt. |
| Kiểm soát quản trị | Chính sách, phê duyệt, định danh, quyền, giám sát và log kiểm toán hướng dẫn mọi lớp. |

## Hình 4.8

**Người dùng và quy trình nghiệp vụ** tương tác với **ứng dụng tác nhân**, gồm copilot, tác nhân dùng công cụ, quy trình và hệ thống nhiều tác nhân. Ứng dụng dùng **lớp năng lực nền tảng dùng chung**. Các dịch vụ tái sử dụng giúp kiểm soát, lặp lại và quan sát hành vi.

| Khối | Nội dung |
|---|---|
| Cổng mô hình | Định tuyến yêu cầu đến mô hình đã duyệt, áp dụng chính sách sử dụng. Kiểm soát chi phí, độ trễ, phiên bản và trừu tượng hóa nhà cung cấp. |
| Kho đăng ký prompt và chính sách | Lưu prompt, chính sách, mẫu và phiên bản đã duyệt. Giúp hành vi rà soát, tái tạo và kiểm toán được. |
| Dịch vụ bộ nhớ | Quản lý bộ nhớ ngắn hạn, dài hạn, theo sự kiện và ngữ nghĩa. Giữ trạng thái bộ nhớ trong cơ chế quản trị. |
| Cổng công cụ | Cung cấp hợp đồng công cụ được quản trị. Đặt xác thực, phân quyền, kiểm tra và ghi log bên ngoài mô hình. |
| Dịch vụ đánh giá | Kiểm tra chất lượng, an toàn, mức bám nguồn, chính sách. Phát hiện đầu ra yếu trước khi thực thi hoặc hiển thị. |
| Khả năng quan sát tác nhân | Thu trace, lần gọi công cụ, quyết định, chi phí, kết quả. Nhóm vận hành theo dõi cả hành vi và hạ tầng. |
| Quản trị | Áp dụng định danh, quyền, phê duyệt, log kiểm toán, lưu giữ và kiểm soát thay đổi trên mọi dịch vụ. |

## Hình 4.9

| Phạm vi rà soát | Câu hỏi cần đặt ra |
|---|---|
| Mục tiêu kinh doanh | Mục tiêu có đo được không? Kết quả nào đủ để chọn kiến trúc tác nhân? |
| Loại kiến trúc | Vì sao chọn loại này? Phương án đơn giản hơn nào đã được cân nhắc và loại bỏ? |
| Mức tự chủ | Hành động nào tự thực hiện, có giám sát, cần duyệt hoặc bị cấm? |
| Trạng thái và bộ nhớ | Trạng thái tác vụ ở đâu? Loại bộ nhớ nào lưu bền? Xóa bằng cách nào? |
| Công cụ và API | Công cụ nào có sẵn? Đã xác định schema, quyền và idempotency chưa? |
| Quản trị | Ghi log những gì? Ai sở hữu quy trình? Phát lại quyết định thế nào? |
| Kiểm thử | Kịch bản, tình huống đối kháng và mô phỏng nào phải đạt trước khi phát hành? |
| Vận hành | Nhóm tạm dừng, quay lui, điều tra và cải thiện hệ thống thế nào? |
