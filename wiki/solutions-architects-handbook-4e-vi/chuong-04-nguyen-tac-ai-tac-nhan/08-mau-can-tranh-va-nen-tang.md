# Các mẫu thiết kế cần tránh và dịch vụ nền tảng

[Nội dung chương](README.md) · Trang PDF gốc 201–206

## Các mẫu thiết kế AI tác nhân cần tránh

Khi tổ chức áp dụng nhanh, một số mẫu sai thường lặp lại. Chúng có thể chạy được khi trình diễn nhưng không đáp ứng yêu cầu doanh nghiệp. Điểm chung là giao cho mô hình những trách nhiệm thuộc về kiến trúc, gồm quản lý trạng thái, thực thi chính sách, bảo mật công cụ, kiểm soát quy trình và kiểm toán.

- **Kiến trúc chỉ dựa vào prompt.** Chỉ dẫn prompt có thể đủ cho bản thử đơn giản. Hệ thống doanh nghiệp cần thực thi bên ngoài mô hình các quy tắc nghiệp vụ, trạng thái, bộ nhớ, quyền công cụ và yêu cầu kiểm toán. Ví dụ, prompt tác nhân hoàn tiền yêu cầu xin quản lý duyệt nếu vượt 500 USD. Nếu API hoàn tiền thiếu kiểm tra phê duyệt, quyết định sai hoặc chỉ dẫn độc hại trong tin nhắn vẫn có thể khiến hệ thống trả tiền. Dịch vụ hoàn tiền phải kiểm tra số tiền, quyền người gọi và hồ sơ phê duyệt trước khi thực thi. Dùng prompt để hướng dẫn tác nhân và đặt cơ chế kiểm soát ở lớp điều khiển, gồm trạng thái quy trình, dịch vụ chính sách, cổng công cụ và log kiểm toán.
- **Một tác nhân ôm quá nhiều việc.** Khi một thành phần lập kế hoạch, lấy thông tin, gọi công cụ, quản lý bộ nhớ, đánh giá và ra quyết định, việc kiểm thử, gỡ lỗi, cải tiến, mở rộng và cô lập lỗi đều khó hơn. Tách bộ lập kế hoạch, thực thi, phản biện, bộ nhớ, tác nhân chuyên trách và kiểm tra chính sách để mỗi phần rõ vai trò, cập nhật độc lập.
- **Truy cập trực tiếp cơ sở dữ liệu.** Tác nhân có thể đi qua đường không có lớp bảo mật ứng dụng, kiểm tra dữ liệu và kiểm toán. Ngay quyền đọc cũng có thể lấy dữ liệu nhạy cảm hoặc dùng dữ liệu ngoài bối cảnh đã duyệt. Quyền ghi tăng rủi ro vì có thể sửa bản ghi thiếu kiểm tra hoặc duyệt. Dùng API được quản trị, view chỉ đọc hoặc cổng công cụ để áp dụng xác thực, phân quyền, lọc, ghi log và luật nghiệp vụ trước khi truy cập dữ liệu.
- **Tự chủ thiếu giới hạn.** Tác nhân có thể vượt mức chấp nhận rủi ro khi thử lại bước nguy hiểm, tiêu quá nhiều tiền, gọi quá nhiều công cụ hoặc tiếp tục khi đáng lẽ phải dừng. Điều này đặc biệt nguy hiểm khi ảnh hưởng khách hàng, thanh toán, production hoặc quyết định chịu quản lý. Đặt điều kiện dừng, cấp rủi ro, ngưỡng phê duyệt, ngân sách, đường chuyển cấp và cách quay lui. Tăng tự chủ khi quan sát, đảo ngược và quản trị được.
- **Bộ nhớ thiếu quản trị.** Thông tin nhạy cảm, cũ hoặc sai có thể ảnh hưởng quyết định sau. Rủi ro về riêng tư, bảo mật, tuân thủ cao nếu bộ nhớ có dữ liệu khách, nhân viên, lâm sàng, tài chính hoặc quyết định nội bộ. Dữ liệu cũ, không liên quan cũng giảm chất lượng. Phân loại bộ nhớ, áp dụng lưu giữ và xóa, tóm tắt cẩn thận, kiểm soát truy cập và làm rõ cách sử dụng cho người dùng, kiểm toán viên.
- **Thiếu vòng đánh giá.** Chất lượng có thể giảm âm thầm cho đến khi người dùng, kiểm toán viên hoặc sự cố phát hiện. Hệ thống có thể đề xuất kém, vi phạm chính sách, tăng chi phí hoặc lỗi ở tình huống mới sau khi đổi mô hình, prompt, công cụ hay dữ liệu. Xác thực liên tục bằng kiểm thử kịch bản, bộ đánh giá, phản hồi người dùng, kiểm thử hồi quy, kiểm thử phòng vệ và giám sát production.

Kiến trúc tin cậy cần ranh giới rõ, thành phần mô-đun, quyền công cụ và dữ liệu có quản trị, bộ nhớ có kiểm soát, đánh giá liên tục. Tìm các dấu hiệu trên từ lúc rà thiết kế. Thay mẫu sai bằng kiểm soát rõ giúp an toàn, dễ vận hành và sẵn sàng production.

## Dịch vụ nền tảng AI tác nhân doanh nghiệp

Khi chuyển từ thí điểm riêng lẻ sang nhiều ứng dụng, các dịch vụ nền tảng dùng lại trở nên quan trọng. Nếu mỗi nhóm tự xây bộ nhớ, tích hợp công cụ, quản lý prompt, đánh giá, ghi log, kiểm soát dễ thiếu nhất quán và bàn giao chậm hơn. Cung cấp năng lực dùng chung một lần, cho phép nhóm ứng dụng phối hợp các dịch vụ theo nhu cầu quy trình. Nền tảng có thể cung cấp cổng mô hình, kho đăng ký prompt và chính sách, bộ nhớ, cổng công cụ, đánh giá, khả năng quan sát và dịch vụ phê duyệt.

![Hình 4.8 — Dịch vụ nền tảng dùng lại](assets/hinh-4.8.jpg)

*Hình 4.8 — Dịch vụ nền tảng có thể dùng lại cho AI tác nhân. [Bản dịch nhãn hình](CHU-TRONG-HINH.md#hình-48).*

Người dùng và quy trình tương tác với ứng dụng như copilot, tác nhân dùng công cụ, tác nhân quy trình, hệ thống nhiều tác nhân. Các ứng dụng dùng lớp năng lực nền tảng chung để kết nối mô hình, prompt, bộ nhớ, công cụ và đánh giá.

### Cổng mô hình

Cổng trừu tượng hóa nhà cung cấp, phiên bản mô hình. Định tuyến dựa trên loại tác vụ, chi phí, độ trễ, yêu cầu riêng tư và chất lượng. Phân loại đơn giản có thể dùng mô hình nhỏ. Lập kế hoạch phức tạp có thể cần mô hình mạnh hơn. Việc chịu quản lý có thể cần mô hình được phê duyệt cho loại dữ liệu. Ghi phiên bản mô hình, prompt, token, độ trễ, lỗi để gỡ lỗi, quản chi phí. Nếu phiên bản mới gây hồi quy, có thể chuyển lưu lượng về phiên bản trước trong lúc điều tra.

### Kho đăng ký prompt và chính sách

Quản lý prompt và chính sách như tài nguyên có phiên bản. Kho prompt giữ prompt đã duyệt, mẫu, chỉ dẫn hệ thống, ví dụ và phiên bản. Kho chính sách giữ luật nghiệp vụ, ngưỡng duyệt, hành động bị cấm và luật định tuyến. Phiên bản hóa giúp rà lại, tái tạo hành vi. Khi ngân hàng đổi ngưỡng phê duyệt khoản vay hoặc đơn vị y tế đổi tiêu chí phê duyệt trước, lưu phiên bản chính sách ứng với từng quyết định. Nhờ vậy có thể kiểm toán và phát lại hồ sơ lịch sử.

### Dịch vụ bộ nhớ

Cung cấp cách lưu và lấy ngữ cảnh có quản trị. Tách trạng thái ngắn hạn khỏi bộ nhớ bền. Phân loại theo độ nhạy, chủ sở hữu, thời gian lưu và quyền truy cập. Hỗ trợ tóm tắt, xóa, sửa. Thiếu dịch vụ chung, bộ nhớ dễ nằm rải rác trong log, cơ sở dữ liệu vector, prompt và bảng ứng dụng. Cung cấp API rõ để tác nhân yêu cầu thao tác qua giao diện có kiểm soát. Ví dụ, tác nhân hỗ trợ lưu tóm tắt hồ sơ đã xử lý. Chi tiết thanh toán đầy đủ hoặc giấy tờ định danh nhạy cảm cần chính sách cho phép mới được lưu.

### Cổng công cụ

Cung cấp công cụ đã duyệt và chặn truy cập trực tiếp vào hệ thống doanh nghiệp. Kiểm tra schema, quyền, giới hạn tốc độ, ghi log kiểm toán, định tuyến tới backend phù hợp. Phân loại công cụ theo rủi ro. Tìm kiếm chỉ đọc cần kiểm soát khác công cụ sửa dữ liệu khách. Hành động đảo ngược được khác hành động không đảo ngược. Thao tác đặc quyền trên hạ tầng cần xác thực, phê duyệt và kế hoạch quay lui chặt hơn. Đưa phân loại rủi ro công cụ vào rà kiến trúc.

### Dịch vụ đánh giá và khả năng quan sát

Dịch vụ đánh giá kiểm tra đầu ra, hành động theo tiêu chí mong đợi, gồm bám nguồn, tuân thủ, đầy đủ, nội dung độc hại, lộ dữ liệu riêng tư, kết quả nghiệp vụ. Dịch vụ quan sát giữ trace mục tiêu, kế hoạch, lời gọi công cụ và mô hình, sự kiện truy xuất, phê duyệt, lỗi, kết quả. Khi người dùng không hài lòng hoặc luồng lỗi, trace giúp tìm nguyên nhân từ truy xuất, lập kế hoạch, thực thi, chính sách, mô hình hoặc đầu vào. Nhờ đó cải tiến có hệ thống.

Lớp nền tảng dùng chung hỗ trợ mở rộng từ thử nghiệm sang áp dụng có quản trị. Tổ chức cung cấp một bộ dịch vụ nhất quán cho truy cập mô hình, prompt, bộ nhớ, tích hợp, đánh giá và giám sát. Kiến trúc sư có thể giảm trùng lặp, tăng bảo mật, giúp hành vi tác nhân dễ rà, vận hành và cải tiến giữa nhiều ứng dụng.

[Tiếp theo — Đối soát sổ cái và rà soát kiến trúc](09-doi-soat-so-cai-va-ra-soat.md)
