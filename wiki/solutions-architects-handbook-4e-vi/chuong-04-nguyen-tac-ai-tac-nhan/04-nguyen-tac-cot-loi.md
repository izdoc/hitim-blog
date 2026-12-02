# Nguyên tắc kiến trúc cốt lõi

[Nội dung chương](README.md) · Trang PDF gốc 181–188

## Nguyên tắc kiến trúc cốt lõi

Các loại kiến trúc mô tả hình dạng của hệ thống. Các nguyên tắc sau hướng dẫn cách thiết kế có trách nhiệm trong mọi loại kiến trúc. Kiểm soát cần chặt hơn khi tự chủ và tác động kinh doanh tăng.

![Hình 4.5 — Các nguyên tắc và quyết định kiến trúc](assets/hinh-4.5.jpg)

*Hình 4.5 — Liên hệ nguyên tắc cốt lõi với quyết định kiến trúc. [Bản dịch nhãn hình](CHU-TRONG-HINH.md#hình-45).*

| Nguyên tắc | Quyết định kiến trúc |
|---|---|
| Tự chủ | Định nghĩa mục tiêu, phạm vi, cấp rủi ro, điều kiện dừng và phê duyệt. Kiểm tra hành động trong bối cảnh nghiệp vụ. |
| Mô-đun hóa | Tách bộ lập kế hoạch, thực thi, bộ nhớ, phản biện, cổng công cụ và chính sách để kiểm thử, thay thế, quản trị và mở rộng. |
| Ngữ cảnh và bộ nhớ | Thiết kế trạng thái phiên, bộ nhớ bền, truy xuất, thời gian lưu giữ và tóm tắt để duy trì tính liên tục, hạn chế lưu thông tin nhạy cảm quá mức. |
| Cộng tác | Xác định vai trò, cách điều phối, hợp đồng và trạng thái chung để giảm công việc trùng, xung đột và quyết định thiếu nhất quán. |
| Suy luận | Thiết kế vòng suy luận, kiểm tra chính sách xác định và bộ đánh giá để phát hiện kế hoạch yếu hoặc hành động thiếu căn cứ. |
| Quản trị | Xây dựng log kiểm toán, trách nhiệm giải trình, minh bạch, kiểm soát thiên lệch và drift để giải thích, bảo vệ và cải thiện hành vi tự chủ. |

Mô hình là một thành phần của thiết kế doanh nghiệp. Hệ thống còn cần ranh giới rõ, điểm kiểm soát, đánh giá và khả năng quan sát vận hành. Dùng các nguyên tắc như danh sách kiểm tra mức tự chủ, ngữ cảnh, trách nhiệm và kiểm soát để hệ thống an toàn, giải thích được và sẵn sàng production.

### Tự chủ và bám sát mục tiêu

Xác định mục tiêu và giới hạn hoạt động. Nêu rõ tác nhân được làm gì, điều gì bị cấm, khi nào phải dừng, khi nào xin duyệt và ghi hành động ra sao.

- **Ra quyết định độc lập.** Bắt đầu bằng hành động rủi ro thấp, đảo ngược được. Tác nhân hỗ trợ có thể phân loại ticket, soạn phản hồi. Tác nhân vận hành có thể thu chẩn đoán hoặc khởi động lại worker không trọng yếu. Hoàn tiền, đổi quyền, phê duyệt khoản vay hoặc sửa hạ tầng production cần kiểm soát chặt hơn.
- **Phân rã tác vụ và lập mục tiêu phân cấp.** Chia mục tiêu phức tạp thành các tác vụ quan sát được, có thể thử lại, kiểm thử, kiểm toán. Mỗi việc có người phụ trách, phụ thuộc, trạng thái, đầu vào, đầu ra và mức rủi ro. Mục tiêu cấp cao chia thành mục tiêu con, rồi thành việc thực thi được.
- **Cơ chế thưởng và tín hiệu củng cố.** Doanh nghiệp thường dùng tín hiệu kinh doanh và quản trị như tỷ lệ thành công, tỷ lệ duyệt, giảm thời gian xử lý, hài lòng khách, tỷ lệ qua chính sách và giảm chuyển cấp. Đánh giá nhiều chỉ số cùng nhau. Nếu chỉ tối ưu tốc độ, hệ thống có thể bỏ qua kiểm tra cần thiết.
- **Giám sát của con người.** Tích hợp ngay trong quy trình. Người duyệt nhận bằng chứng, kế hoạch, điểm rủi ro, kết quả chính sách và hành động đề xuất. Họ có thể duyệt, từ chối, chỉnh sửa hoặc yêu cầu thêm ngữ cảnh. Quyết định được ghi vào lịch sử kiểm toán và phản hồi.

Mức tự chủ cần được chứng minh bằng thiết kế, kiểm thử và quản trị. Bắt đầu từ mục tiêu hẹp, ranh giới rõ, giám sát chặt. Khi độ tin cậy tăng, mở rộng từng bước với đánh giá, chính sách, phê duyệt, giám sát và quay lui phù hợp. Tự chủ càng cao thì lớp điều khiển càng phải mạnh.

### Mô-đun hóa và khả năng kết hợp

Thiết kế mô-đun tách trách nhiệm để kiểm thử, thay thế, mở rộng và quản trị riêng. Cách này giảm phụ thuộc nhà cung cấp vì bộ lập kế hoạch, bộ đánh giá, bộ nhớ và cổng công cụ có thể thay đổi độc lập.

- **Mô-đun tái sử dụng, thay thế được.** Xác định đầu vào, đầu ra, quyền và tiêu chí đánh giá. Có thể thay tác nhân tóm tắt, trích xuất tài liệu, chấm rủi ro hoặc khắc phục mà ít tác động toàn nền tảng. Tương tự kiến trúc hướng dịch vụ, mỗi mô-đun sở hữu một năng lực và công bố hợp đồng.
- **Lập kế hoạch, thực thi, bộ nhớ và phản biện.** Thành phần lập kế hoạch xác định cần làm gì. Bộ thực thi làm việc đã duyệt. Bộ nhớ giữ ngữ cảnh, lịch sử hữu ích. Bộ phản biện đánh giá kế hoạch, kết quả, mức phù hợp chính sách. Tách các vai trò giúp ngăn thực thi mất kiểm soát, dễ chẩn đoán lỗi.
- **Thiết kế dễ tích hợp thành phần mới.** Thêm công cụ, mô hình, tác nhân, nguồn tri thức qua giao diện được quản trị. Đăng ký, phân cấp rủi ro, cấp quyền, giám sát và kiểm thử plugin, công cụ mới.

Khi trách nhiệm rõ, nhóm có thể thay bộ lập kế hoạch, mô hình hoặc bộ kết nối công cụ, cải thiện bộ nhớ hay tăng kiểm soát chính sách với ít thay đổi toàn hệ thống. Điều này quan trọng trong doanh nghiệp vì mô hình, API, quy định và nghiệp vụ thường đổi. Hãy tổ chức thành các khối tái sử dụng, có kiểm soát và dễ vận hành.

### Quản lý ngữ cảnh và bộ nhớ

Bộ nhớ là quyết định kiến trúc. Thiếu ngữ cảnh làm tác nhân lặp việc và mất tính liên tục. Lưu quá nhiều có thể ảnh hưởng quyền riêng tư, tăng chi phí và tạo ngữ cảnh cũ hoặc sai lệch. Xác định dữ liệu gì được nhớ, ai truy cập, lưu bao lâu, làm mới hoặc xóa thế nào.

- **Bộ nhớ ngắn hạn, dài hạn và theo sự kiện.** Ngắn hạn giữ trạng thái tác vụ hiện tại, tin nhắn gần đây, đầu ra trung gian, kết quả công cụ. Dài hạn giữ tri thức bền như sở thích người dùng, cách giải quyết trước, bài học dùng lại. Bộ nhớ theo sự kiện ghi chuỗi sự kiện, hành động, kết quả, hữu ích cho rà soát sự cố và kiểm toán.
- **Embedding vector và truy xuất ngữ cảnh.** Truy xuất vector tìm tri thức phù hợp qua tài liệu, ticket, chính sách, mã và hồ sơ. Dùng bộ lọc metadata như nguồn, chủ sở hữu, độ mật, vùng, ngày hiệu lực, phiên bản. Giới hạn truy xuất theo quyền người dùng và tác vụ.
- **Tóm tắt và giảm giá trị của ngữ cảnh theo thời gian.** Tóm tắt giảm kích thước nhưng có thể mất chi tiết. Dùng thận trọng cho ngữ cảnh rủi ro thấp và giữ liên kết nguồn cho quyết định quan trọng. Giảm trọng số hoặc xóa ngữ cảnh cũ để tránh dựa trên thông tin lỗi thời. Chính sách lưu giữ và xóa cần theo yêu cầu áp dụng.

Cung cấp đủ ngữ cảnh để hiểu mục tiêu, công việc hiện tại và thông tin liên quan, đồng thời kiểm soát dữ liệu lưu, thời gian giữ và người truy cập. Bộ nhớ có thể tăng tính liên tục, cá nhân hóa, chất lượng. Quản trị bộ nhớ từ đầu giúp xử lý rủi ro về quyền riêng tư, bảo mật và tuân thủ.

### Cộng tác và điều phối nhiều tác nhân

Khi quy trình qua nhiều chuyên môn hoặc miền nghiệp vụ, tác nhân chuyên biệt có thể làm việc cùng nhau. Thiết kế cách khám phá năng lực, trao đổi thông điệp, chia sẻ trạng thái, giải quyết bất đồng và chuyển cấp khi chưa chắc chắn.

- **Điều phối tập trung, phi tập trung.** Kiểu tập trung dùng bộ giám sát hoặc điều phối để giao việc, quản lý trạng thái. Cách này dễ quản trị và kiểm toán cho quy trình doanh nghiệp. Kiểu phi tập trung cho phép tương tác linh hoạt hơn, đồng thời cần cơ chế giải quyết bất đồng và giám sát mạnh hơn. Nhiều doanh nghiệp dùng mô hình lai.
- **Agent2Agent (A2A) và Model Context Protocol (MCP).** A2A giúp các tác nhân độc lập khám phá năng lực và cộng tác. Định nghĩa định danh, người sở hữu tác vụ, trạng thái, xác thực và phân quyền. MCP chuẩn hóa kết nối ứng dụng AI với công cụ, dữ liệu, prompt, tài nguyên bên ngoài. Giới hạn quyền công cụ, kiểm tra yêu cầu và theo dõi truy cập để giảm rủi ro bảo mật, lộ dữ liệu. Quản trị ứng dụng vẫn cần thiết. Chương 8 trình bày cách đặt kiểm soát trong quy trình, cổng công cụ. Chương 10 đi sâu triển khai bảo mật.
- **Xử lý xung đột và đồng thuận.** Khi tác nhân bất đồng, có thể dùng quyết định của giám sát, điểm tin cậy, bỏ phiếu, thứ tự ưu tiên theo luật, chuyển người xử lý hoặc yêu cầu thêm bằng chứng. Với quy trình chịu quản lý, giữ lại bất đồng và ghi cách giải quyết thay vì âm thầm lấy trung bình các đề xuất.

Xem điều phối là bài toán hệ thống phân tán. Mỗi tác nhân có trách nhiệm rõ, ngữ cảnh chung được kiểm soát, hành động truy vết được và kết quả có thể rà soát. Nhờ vậy hệ thống dễ quản trị, cải tiến và vận hành an toàn hơn.

### Suy luận và ra quyết định

Thiết kế suy luận xác định đường đi từ mục tiêu đến hành động. Kết hợp suy luận của mô hình với kiểm tra xác định, truy xuất, quy tắc, đánh giá. Mô hình diễn giải ngữ cảnh mơ hồ, đề xuất kế hoạch. Dịch vụ xác định thực thi chính sách và ngưỡng.

- **Chuỗi suy nghĩ và vòng suy luận.** Ưu tiên thiết kế vòng quan sát ngữ cảnh, lập bước kế tiếp, hành động qua giao diện đã duyệt, đánh giá kết quả, cập nhật trạng thái. Lưu lý do theo nghiệp vụ, bằng chứng và quyết định làm hồ sơ kiểm toán.
- **Suy luận có công cụ hỗ trợ.** Tác nhân có thể dùng máy tính, cơ sở dữ liệu, tìm kiếm, thực thi mã, hệ thống quy trình hoặc dịch vụ chuyên ngành. Kiểm soát qua schema, quyền, xác thực dữ liệu và log. Tác nhân xác định công cụ phù hợp, nền tảng quyết định có cho phép gọi hay không.
- **Kết hợp suy luận ký hiệu và mạng nơ-ron.** Mô hình nơ-ron xử lý mơ hồ, ngôn ngữ, tóm tắt, lập kế hoạch. Suy luận ký hiệu xử lý chính sách, ngưỡng, điều kiện hợp lệ và kiểm tra xác định. Ví dụ, mô hình đọc ý nghĩa hợp đồng, còn bộ máy luật kiểm tra có các điều khoản bắt buộc.

Bằng chứng, kiểm tra chính sách và đánh giá cần hỗ trợ quyết định. Câu trả lời tự tin vẫn cần chứng minh quy trình, kết luận. Hệ thống cần trình bày dữ liệu đã dùng, quy tắc đã kiểm tra, phương án đã cân nhắc và lý do đề xuất. Thiết kế quyết định như quy trình có kiểm soát, xác minh hành động quan trọng và cho phép rà soát, cải tiến kết quả.

### Quản trị, đạo đức và an toàn

Quản trị xác định người sở hữu tác nhân, người duyệt thay đổi, cách rà quyết định, xử lý sự cố và chứng minh hành vi tự chủ được kiểm soát.

- **AI có trách nhiệm và giám sát.** Xác định rõ vai trò con người. Họ có thể là người rà soát, xử lý ngoại lệ hoặc quyết định cuối trong hệ thống rủi ro cao.
- **Minh bạch và kiểm toán.** Ghi mục tiêu, kế hoạch, trạng thái, bằng chứng truy xuất, kiểm tra chính sách, lần gọi công cụ, phê duyệt, phiên bản mô hình hoặc dịch vụ, kết quả. Người có quyền phải dựng lại được diễn biến.
- **Xử lý thiên lệch, drift và hành vi ngoài dự kiến.** Hệ thống có thể thay đổi hành vi khi quy tắc, dữ liệu, người dùng, công cụ hoặc mô hình đổi. Theo dõi chất lượng, vi phạm chính sách, tỷ lệ chuyển cấp, sửa lỗi và khác biệt kết quả khi có yêu cầu công bằng. Kiểm thử phòng vệ đối với prompt injection, lộ dữ liệu, dùng sai công cụ và tự chủ quá mức. Sách dẫn tài liệu về prompt injection, lộ thông tin nhạy cảm, xử lý đầu ra chưa phù hợp và quyền hành động quá rộng. Các tài liệu này bổ sung cho đánh giá thiên lệch và drift. [OWASP Top 10 cho ứng dụng LLM](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/) · [Ánh xạ sang biện pháp kiểm soát của AWS](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/owasp-top-ten.html)
- **Khung trách nhiệm giải trình.** Mỗi quy trình cần người sở hữu về kinh doanh, kỹ thuật, rủi ro và vận hành. Xác định vai trò trước triển khai. Tổ chức cần biết ai chịu trách nhiệm về hành động và ai có quyền thay đổi hành vi hệ thống.

Đưa quản trị, đạo đức và an toàn vào từ đầu. Xác định ai chịu trách nhiệm, dữ liệu được dùng, quyền hành động và cách theo dõi theo thời gian. Điều này đặc biệt quan trọng với quyết định ảnh hưởng khách hàng, nhân viên, tài chính, y tế hoặc tuân thủ. Kiến trúc cần hữu ích, minh bạch, công bằng, an toàn và kiểm soát được để giảm rủi ro vận hành.

[Tiếp theo — Kiến trúc tham chiếu và yêu cầu phi chức năng](05-kien-truc-tham-chieu-va-nfr.md)
