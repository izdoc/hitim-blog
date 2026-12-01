# Bản dịch chữ trong hình minh họa

[Nội dung chương](README.md)

Ảnh giữ nguyên từ PDF. Dưới đây là bản dịch nhãn, mô tả và quan hệ trong từng hình. Tên sản phẩm, dịch vụ được giữ nguyên.

## Hình 2.1 — Luồng suy luận GenAI cơ bản

| Khối gốc | Tiếng Việt và mô tả trong khối |
|---|---|
| User prompt | Prompt người dùng. Câu hỏi, yêu cầu hoặc tác vụ. |
| Tokenization | Tách token. Đầu vào được chia thành token. |
| Internal representation | Biểu diễn nội bộ. Token được biểu diễn để mô hình xử lý. |
| Context assembly | Tập hợp ngữ cảnh. Chỉ dẫn, lịch sử, ngữ cảnh truy xuất. |
| Model inference | Suy luận mô hình. Mô hình xử lý ngữ cảnh sẵn có. |
| Next-token generation | Sinh token tiếp theo. Câu trả lời được tạo lần lượt từng token. |
| Controls | Kiểm soát. Hàng rào bảo vệ, trích nguồn, định dạng, định tuyến. |
| Response | Phản hồi. Trả cho người dùng câu trả lời hoặc đầu ra sẵn sàng cho hành động. |

Các mũi tên đi lần lượt theo thứ tự trong bảng.

## Hình 2.2 — Các khối thành phần hệ thống GenAI

| Lớp gốc, từ trên xuống | Bản dịch và nội dung trong lớp |
|---|---|
| Application and Experience | Ứng dụng và trải nghiệm. Chat, portal, API, quy trình, rà soát câu trả lời. |
| Intelligence | Trí tuệ. Mô hình nền tảng, logic prompt, suy luận, đánh giá. |
| Context and Data | Ngữ cảnh và dữ liệu. Nội dung doanh nghiệp, metadata, tìm kiếm vector, chất lượng dữ liệu. |
| Orchestration and Governance | Điều phối và quản trị. Cổng mô hình, kiểm tra chính sách, hàng rào bảo vệ, quy trình, kiểm toán. |
| Infrastructure and Compute | Hạ tầng và tính toán. Tính toán, lưu trữ, mạng, mở rộng, chống chịu, kiểm soát chi phí. |

## Hình 2.3 — Trợ lý tri thức doanh nghiệp với RAG

| Nhãn gốc | Bản dịch và chi tiết |
|---|---|
| Security and governance controls | Kiểm soát bảo mật và quản trị |
| IAM policies | Chính sách IAM |
| Guardrails | Hàng rào bảo vệ |
| Audit and monitoring | Kiểm toán và giám sát |
| User channel | Kênh người dùng, gồm giao diện chat, giao diện quy trình hoặc ứng dụng gọi API |
| API and access | API và truy cập, sử dụng Amazon API Gateway và kiểm soát định danh |
| Agent runtime | Môi trường chạy tác nhân, sử dụng Amazon Bedrock Agents hoặc AgentCore |
| Foundation model | Mô hình nền tảng, suy luận mô hình qua Amazon Bedrock |
| Enterprise knowledge layer | Lớp tri thức doanh nghiệp |
| Knowledge base | Cơ sở tri thức, sử dụng Amazon Bedrock Knowledge Bases |
| Amazon S3 — Documents | Tài liệu trong Amazon S3 |
| Vector index — OpenSearch vector store | Chỉ mục vector, kho vector OpenSearch |
| Structured data — Operational records | Dữ liệu có cấu trúc, các bản ghi vận hành |
| Request / response | Yêu cầu / phản hồi |
| Authorize | Cấp quyền |
| Invoke / model response | Gọi mô hình / phản hồi mô hình |
| Retrieve | Truy xuất |

Luồng đi từ kênh người dùng qua lớp API, truy cập tới môi trường chạy tác nhân. Tác nhân gọi mô hình, truy xuất cơ sở tri thức. Cơ sở tri thức kết nối tài liệu S3, chỉ mục vector, dữ liệu có cấu trúc. Các kiểm soát bảo mật, quản trị áp dụng xuyên suốt.

## Hình 2.4 — Các rủi ro chính

| Nhãn gốc | Tiếng Việt và biện pháp trong hình |
|---|---|
| Hallucination | Ảo giác. Bám nguồn đáng tin, có trích dẫn. |
| Data privacy | Quyền riêng tư dữ liệu. Bảo vệ dữ liệu nhạy cảm, thực thi quyền. |
| Cost growth | Chi phí tăng. Kiểm soát token, cache, theo dõi sử dụng. |
| Misuse and bias | Sử dụng sai và thiên lệch. Lọc nội dung, áp dụng kiểm soát AI có trách nhiệm. |
| Reliability | Độ tin cậy. Kiểm tra biến động đầu ra, có phương án dự phòng. |
| Over-reliance | Phụ thuộc quá mức. Duy trì con người rà soát quyết định rủi ro cao. |

## Hình 2.5 — Vòng lặp AI tác nhân

| Chữ gốc | Tiếng Việt |
|---|---|
| Agentic AI loop | Vòng lặp AI tác nhân |
| Set goal | Đặt mục tiêu |
| Plan | Lập kế hoạch |
| Act | Hành động |
| Observe | Quan sát |
| Learn or refine | Học hoặc tinh chỉnh |

Vòng lặp đi theo thứ tự đặt mục tiêu, lập kế hoạch, hành động, quan sát, học hoặc tinh chỉnh, rồi quay lại bước đặt mục tiêu.

## Hình 2.6 — Luồng quyết định

| Chữ gốc | Tiếng Việt |
|---|---|
| Start | Bắt đầu |
| Are the rules predictable? | Các quy tắc có thể dự đoán được không? |
| Are tool actions required? | Có cần thực hiện hành động qua công cụ không? |
| Is the goal adaptive and multi-step? | Mục tiêu có cần thích ứng và gồm nhiều bước không? |
| Yes / No | Có / Không |
| Use traditional system | Dùng hệ thống truyền thống |
| Use Generative AI | Dùng AI tạo sinh |
| Use AI agent | Dùng tác nhân AI |
| Use Agentic AI | Dùng AI tác nhân |

Nếu quy tắc dự đoán được, chọn hệ thống truyền thống. Nếu khó dự đoán, xét có cần công cụ không. Nếu chưa cần công cụ, chọn GenAI. Nếu cần công cụ, xét mục tiêu có thích ứng, nhiều bước không. Nếu chưa cần, chọn tác nhân AI. Nếu có, chọn AI tác nhân.
