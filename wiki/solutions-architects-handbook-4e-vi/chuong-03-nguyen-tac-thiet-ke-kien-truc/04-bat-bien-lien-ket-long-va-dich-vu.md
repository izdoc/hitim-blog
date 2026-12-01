# Kiến trúc bất biến, liên kết lỏng và tư duy dịch vụ

[Nội dung chương](README.md) · Trang PDF gốc 134–141

## Xây dựng kiến trúc bất biến

Quản lý hạ tầng truyền thống thường gây lệch cấu hình theo thời gian. Máy được vá thủ công, phiên bản phần mềm khác nhau giữa môi trường, thay đổi nhỏ tích lũy dần. Việc xử lý lỗi phức tạp vì mỗi máy có thể hành xử khác nhau. Tổ chức ngại tắt tài nguyên ít dùng do chưa rõ máy nào quan trọng. Cập nhật trở nên rủi ro, khôi phục mất lâu hơn dự kiến.

Kiến trúc bất biến xem máy chủ là tài nguyên có thể thay thế. Khi ứng dụng, cấu hình thay đổi, triển khai máy mới từ image đáng tin và loại máy cũ. Thay thế toàn bộ phiên bản giúp giảm lệch cấu hình, tăng nhất quán, đơn giản hóa quay lui.

Tư duy thường được mô tả bằng hình ảnh “cattle, not pets”. Ý nghĩa là máy chủ cần được cấp nhanh, quản lý nhất quán, có thể loại bỏ hoặc thay thế mà tác động tổng thể nhỏ. Tránh tùy chỉnh, chăm sóc riêng đến mức từng máy trở thành thành phần khó thay. Cách làm tăng mở rộng, chống chịu, cho phép thích ứng nhanh với nhu cầu, phục hồi lỗi.

Để máy có thể thay thế, ứng dụng cần phi trạng thái để giữ trải nghiệm người dùng. Tránh ghi cứng IP máy hoặc tên DNS cơ sở dữ liệu để việc thay máy diễn ra an toàn. Xem hạ tầng dưới dạng mã, xây dựng phiên bản mới thay cho cập nhật trực tiếp trên hệ thống đang chạy.

Máy ảo giúp triển khai hạ tầng bất biến khả thi hơn. Bạn có thể tạo **golden image**, ảnh máy chuẩn, dùng để tạo phiên bản hạ tầng mới. Image đóng vai trò mẫu, chứa phần mềm, thiết lập bảo mật cần thiết. Luôn tạo máy mới từ mẫu chuẩn này. Khi xử lý lỗi, có thể loại máy hỏng, tạo máy thay thế từ image.

Cần sao lưu log để phân tích nguyên nhân gốc trước khi loại máy lỗi. Cùng một image nền còn giúp mọi môi trường nhất quán.

Golden image, container, pipeline CI/CD và IaC thường được dùng để xây dựng bất biến. Bạn tạo phiên bản mới, kiểm thử, triển khai nhất quán, thay máy cũ. Cách làm tăng khả năng lặp lại, quay lui, kiểm toán, nhất quán môi trường.

Với AI, AI tác nhân, môi trường phục vụ mô hình, dịch vụ điều phối và pipeline suy luận cần tái tạo được, nhất quán. Container mô hình hỏng hoặc sai cấu hình thì thay từ image đã biết thường an toàn hơn sửa tại chỗ. Triển khai bất biến hỗ trợ thử nghiệm có kiểm soát, thử phiên bản mô hình hoặc hành vi tác nhân mới và giữ môi trường ổn định.

Kiến trúc bất biến giảm rủi ro vận hành, tăng tốc chu kỳ triển khai, củng cố độ tin cậy. Nó kết hợp tự nhiên với nguyên tắc liên kết lỏng.

Liên kết lỏng cho các thành phần tương tác qua giao diện xác định rõ, đủ độc lập để thay đổi một phần ít kéo theo phần khác. Sự tách biệt tăng linh hoạt, mở rộng, cho phép từng thành phần phát triển, mở rộng, phục hồi riêng. Phần tiếp theo trình bày kỹ hơn.

## Tư duy liên kết lỏng

Ứng dụng truyền thống thường triển khai như hệ thống tích hợp chặt, mỗi máy có trách nhiệm riêng, phụ thuộc trực tiếp vào máy khác. Thành phần phụ thuộc mạnh tính sẵn sàng, hành vi của nhau. Một phần lỗi lập tức ảnh hưởng phần khác.

Hình dưới có nhóm máy web phụ thuộc trực tiếp toàn bộ máy ứng dụng và ngược lại.

![Hình 3.8 — Kiến trúc liên kết chặt](assets/hinh-3.8.jpg)

*Hình 3.8 — Kiến trúc liên kết chặt. [Bản dịch nhãn hình](CHU-TRONG-HINH.md).*

Một máy ứng dụng ngừng thì mọi máy web bắt đầu nhận lỗi vì yêu cầu vẫn đi đến máy không khỏe, có thể dẫn đến lỗi toàn hệ thống. Thêm, bớt máy tốn công vì phải thiết lập đúng mọi kết nối.

Có thể thêm lớp trung gian như bộ cân bằng tải hoặc hàng đợi để tự xử lý lỗi, mở rộng.

Hình sau đặt cân bằng tải giữa nhóm web và nhóm ứng dụng, chuyển hướng để yêu cầu luôn được máy ứng dụng khỏe phục vụ.

![Hình 3.9 — Liên kết lỏng bằng cân bằng tải](assets/hinh-3.9.jpg)

*Hình 3.9 — Kiến trúc liên kết lỏng bằng cân bằng tải. [Bản dịch nhãn hình](CHU-TRONG-HINH.md).*

Một máy ứng dụng ngừng thì cân bằng tải tự chuyển lưu lượng sang ba máy khỏe còn lại. Các nhóm máy có thể mở rộng độc lập, thay máy lỗi thuận lợi. Ứng dụng chịu lỗi tốt hơn vì phạm vi ảnh hưởng giới hạn trong một máy.

Liên kết lỏng cũng có thể dựa trên hàng đợi. Ví dụ, website xử lý ảnh cần lưu ảnh rồi xử lý mã hóa, thumbnail, bản quyền. Hình tiếp theo dùng hàng đợi giữa hệ thống, trao đổi thông điệp để chuyển công việc.

![Hình 3.10 — Liên kết lỏng bằng hàng đợi](assets/hinh-3.10.jpg)

*Hình 3.10 — Kiến trúc liên kết lỏng bằng hàng đợi. [Bản dịch nhãn hình](CHU-TRONG-HINH.md).*

Hàng đợi kết nối bất đồng bộ, một máy làm việc độc lập và tiếp tục xử lý thay vì chờ phản hồi từ máy khác. Bạn có thể tăng số máy nhận, xử lý thông điệp song song. Autoscaling có thể dừng máy dư khi hết ảnh cần xử lý.

Trong hệ thống phức tạp, liên kết lỏng hỗ trợ microservice, hướng sự kiện. Mỗi dịch vụ sở hữu một năng lực nghiệp vụ, giao tiếp qua API hoặc sự kiện rõ ràng. Hướng sự kiện cho phép dịch vụ phản ứng mà ít phụ thuộc trực tiếp vào bên phát, tăng mở rộng, cô lập lỗi, linh hoạt.

Với AI, AI tác nhân, bộ lập kế hoạch, bộ thực thi, dịch vụ bộ nhớ, tích hợp công cụ cần độc lập phù hợp. Tác nhân lập kế hoạch nên tương tác qua giao diện trừu tượng thay vì phụ thuộc cứng endpoint hoặc triển khai công cụ cụ thể. Nhờ vậy có thể thay mô hình, mở rộng worker, đổi công cụ mà ít cần viết lại quy trình. Liên kết lỏng cũng giới hạn phạm vi ảnh hưởng khi thành phần suy luận hoặc tích hợp ngoài lỗi. Chọn thành phần tích hợp theo mẫu lưu lượng, độ tin cậy, hành vi bên nhận.

| Thành phần | Phù hợp nhất | Sự đánh đổi |
|---|---|---|
| Cân bằng tải | Phân phối lưu lượng đồng bộ đến đích khỏe. | Định tuyến đơn giản, nhưng chưa có khả năng đệm công việc. |
| Hàng đợi | Tách bên tạo việc và worker xử lý bất đồng bộ. | Tăng chống chịu, thêm yêu cầu thiết kế xử lý trễ và thử lại. |
| Event bus | Phát sự kiện đến nhiều bên đăng ký. | Hỗ trợ mở rộng chức năng, cần hợp đồng sự kiện, quản trị. |
| API gateway | Cung cấp, bảo vệ API dịch vụ. | Tập trung chính sách, có thể thành nút nghẽn nếu thiết kế kém. |

*Bảng 3.3 — Trường hợp áp dụng các thành phần tạo liên kết lỏng.*

Liên kết lỏng tăng mở rộng, chịu lỗi, đơn giản hóa triển khai, cho phép thành phần phát triển độc lập. Đây là nền tảng của cloud-native, hướng sự kiện, AI phân tán.

## Tư duy theo dịch vụ

Sau liên kết lỏng, bước tiếp theo là hướng dịch vụ. Tư duy theo máy chủ tập trung phần cứng, vị trí hạ tầng, triển khai cố định. Tư duy theo dịch vụ tập trung năng lực nghiệp vụ, giao diện, phát triển độc lập.

Tư duy theo máy dễ dẫn đến phụ thuộc máy cụ thể, cơ sở dữ liệu dùng chung, cấu hình tĩnh. Tư duy dịch vụ xem mỗi chức năng là đơn vị độc lập, có trách nhiệm, hợp đồng giao tiếp rõ. Điều này tạo kiến trúc mở rộng, linh hoạt, chống chịu.

RESTful API thường trao đổi JSON hoặc XML qua HTTP. Nhiều microservice dùng REST; dịch vụ cũng có thể giao tiếp bằng thông điệp, giao thức khác. Ranh giới độc lập cho phép mở rộng một thành phần theo nhu cầu.

Trong minh họa monolith, mọi thành phần nằm trong một dịch vụ, triển khai trên một máy, gắn một cơ sở dữ liệu nên phụ thuộc chặt. Trong minh họa microservice, từng thành phần độc lập, có framework, cơ sở dữ liệu riêng, mở rộng riêng.

![Hình 3.11 — Kiến trúc nguyên khối và microservice](assets/hinh-3.11.jpg)

*Hình 3.11 — Kiến trúc nguyên khối và microservice. [Bản dịch nhãn hình](CHU-TRONG-HINH.md).*

Ví dụ thương mại điện tử cho phép khách đăng nhập, thêm hàng còn tồn vào giỏ, đặt hàng. Chuyển sang microservice có thể chia ứng dụng thành thành phần nhỏ độc lập, thuận lợi cho từng vòng cải tiến.

Mô-đun hóa giảm chi phí, quy mô, rủi ro của thay đổi. Mỗi thành phần trong ví dụ trở thành dịch vụ. Login có thể mở rộng độc lập vì khách đăng nhập thường xuyên để xem danh mục, trạng thái đơn. Order, Cart có thể ít lưu lượng hơn vì khách ít đặt hàng hơn.

Kiến trúc sư cần đánh giá microservice có phù hợp. Lợi ích rõ là phạm vi mã cần bảo trì nhỏ, dịch vụ tự chứa. Giám sát lại cần chi tiết hơn vì hệ thống phân tán. Mỗi dịch vụ hoạt động độc lập nên cần theo dõi từng dịch vụ và toàn hệ thống để có bức tranh sức khỏe, hiệu năng đầy đủ.

Trong khả năng thực tế, giữ các điều kiện phụ thuộc cần thiết bên trong ranh giới dịch vụ. Điều đó hỗ trợ liên kết lỏng, mở rộng độc lập, giới hạn phạm vi ảnh hưởng khi lỗi.

Với AI tác nhân, tác nhân lập kế hoạch, bộ thực thi, hệ thống bộ nhớ, tích hợp công cụ nên là dịch vụ độc lập, giao diện xác định. Có thể nâng mô hình, sửa logic suy luận, đổi nhà cung cấp công cụ mà ít cần viết lại quy trình. Hướng dịch vụ hỗ trợ thử nghiệm có kiểm soát, phát triển hệ thống thông minh an toàn.

Microservice hữu ích khi cần sở hữu, triển khai, mở rộng, phát hành độc lập. Monolith mô-đun có thể đơn giản hơn khi miền nghiệp vụ còn thay đổi, nhóm nhỏ, giao dịch liên kết chặt hoặc năng lực vận hành hạn chế. Trước khi chọn microservice, đánh giá tracing phân tán, lỗi mạng, nhất quán dữ liệu, tự động hóa triển khai, quyền sở hữu của các nhóm.

Tư duy dịch vụ đưa trọng tâm từ hạ tầng sang năng lực, gắn kiến trúc với chức năng kinh doanh, chuẩn bị cho mở rộng, tự động hóa, đổi mới liên tục.

Kiến trúc tốt xoay quanh dữ liệu. Phần sau trình bày cách đặt dữ liệu lên trước giúp quyết định vững chắc hơn.

[Tiếp theo — Dữ liệu và bảo mật](05-du-lieu-va-bao-mat.md)
