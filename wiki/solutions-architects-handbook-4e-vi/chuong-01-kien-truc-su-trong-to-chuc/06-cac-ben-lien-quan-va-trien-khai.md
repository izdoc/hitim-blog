# Các bên liên quan, ràng buộc và triển khai giải pháp

[Nội dung chương](README.md) · Trang PDF gốc 73–78

## Hiểu và phối hợp các bên liên quan

Bên liên quan là bất kỳ ai có lợi ích hoặc mối quan tâm trực tiếp, gián tiếp đến dự án. Ngoài khách hàng và người dùng, họ có thể thuộc nhóm phát triển, bán hàng, tiếp thị, hạ tầng, mạng, hỗ trợ hoặc nhóm tài trợ dự án. Các bên liên quan có thể ở bên trong hoặc bên ngoài dự án. Bên trong gồm nhóm dự án, người bảo trợ, nhân viên, quản lý cấp cao. Bên ngoài gồm khách hàng, nhà cung ứng, nhà cung cấp giải pháp, đối tác, cổ đông, kiểm toán viên và cơ quan nhà nước đang quản lý.

Các bên thường hiểu cùng một vấn đề nghiệp vụ theo những cách khác nhau tùy bối cảnh. Lập trình viên có thể nhìn yêu cầu từ góc độ viết mã, còn kiểm toán viên nhìn từ góc độ tuân thủ, bảo mật.

Kiến trúc sư làm việc với cả bên kỹ thuật và bên ngoài kỹ thuật để dự án thành công. Họ cần hiểu yêu cầu từ nhiều góc nhìn, vì thế phải phối hợp nhiều nhóm liên quan. Công việc bao gồm diễn giải khái niệm kỹ thuật phức tạp cho người ngoài chuyên môn, đảm bảo nhóm kỹ thuật hiểu mục tiêu kinh doanh. Phối hợp tất cả các bên giúp giải pháp phù hợp mục tiêu kinh doanh rộng hơn và đáp ứng nhu cầu của mọi người một cách toàn diện, hiệu quả.

Kỹ năng giao tiếp, thương lượng tốt giúp kiến trúc sư xác định hướng đi tối ưu và giữ được sự đồng thuận. Họ làm cầu nối giữa nhóm kỹ thuật và nhóm ngoài kỹ thuật, thu hẹp khoảng cách giao tiếp. Khoảng cách này thường dẫn đến thất bại. Người làm nghiệp vụ nhìn từ góc độ tính năng, chức năng, trong khi nhóm phát triển cố gắng xây dựng giải pháp tương thích hơn về kỹ thuật, đôi khi thiên về yêu cầu phi chức năng.

Kiến trúc sư cần giúp hai nhóm có cùng cách hiểu, đảm bảo các tính năng đề xuất phù hợp về kỹ thuật. Họ hướng dẫn nhóm kỹ thuật khi cần và diễn đạt quan điểm của nhóm bằng ngôn ngữ đơn giản để mọi người đều hiểu.

## Hiểu các ràng buộc kiến trúc

Ràng buộc kiến trúc là một trong những phần khó nhất của thiết kế vì có thể hạn chế tính linh hoạt và đổi mới. Đảm bảo giải pháp mới tương thích về kỹ thuật với hệ thống hiện có có thể tốn nhiều công sức, nguồn lực. Ràng buộc ngân sách, nhân lực, tiến độ cũng ảnh hưởng đến chất lượng và phạm vi giải pháp. Việc vừa đáp ứng tiêu chuẩn ngành, quy định, vừa thỏa mãn nhu cầu chức năng đòi hỏi cân nhắc cẩn thận.

Kiến trúc sư phải quản lý ràng buộc và thương lượng giữa chúng để tìm phương án tối ưu. Các ràng buộc thường phụ thuộc nhau, tập trung quá nhiều vào một giới hạn có thể làm các giới hạn khác nặng hơn. Hình 1.5 thể hiện các ràng buộc phổ biến.

![Hình 1.5 — Các ràng buộc kiến trúc trong thiết kế giải pháp](assets/hinh-1.5.png)

*Hình 1.5 — Các ràng buộc kiến trúc trong thiết kế giải pháp. Hình gốc từ sách. [Bản dịch chữ trong hình](CHU-TRONG-HINH.md).*

Thiết kế giải pháp cần xem xét các ràng buộc sau.

| Ràng buộc | Câu hỏi cần làm rõ |
|---|---|
| Chi phí | Ngân sách dành cho triển khai là bao nhiêu? ROI kỳ vọng là bao nhiêu? |
| Chất lượng | Kết quả cần đáp ứng FR và NFR sát đến mức nào? Đảm bảo và theo dõi chất lượng bằng cách nào? |
| Thời gian | Khi nào phải bàn giao kết quả? Thời hạn có thể linh hoạt đến mức nào? |
| Phạm vi | Kỳ vọng cụ thể từ yêu cầu nghiệp vụ và khách hàng là gì? Xử lý và đáp ứng các khoảng trống yêu cầu ra sao? |
| Công nghệ | Có thể dùng công nghệ nào? Dùng công nghệ cũ hoặc mới cho phép linh hoạt ra sao? Nên tự xây dựng hay mua từ nhà cung cấp? |
| Rủi ro | Điều gì có thể xảy ra sai và giảm thiểu bằng cách nào? Các bên liên quan chấp nhận rủi ro ở mức nào? |
| Nguồn lực | Cần những gì để hoàn tất triển khai? Ai sẽ tham gia thực hiện? |
| Tuân thủ | Yêu cầu pháp luật địa phương nào ảnh hưởng giải pháp? Yêu cầu kiểm toán, chứng nhận là gì? |

Kiến trúc sư cần cân bằng các ràng buộc, phân tích sự đánh đổi giữa chúng. Chẳng hạn, tiết kiệm chi phí bằng cách giảm nhân lực có thể ảnh hưởng thời hạn bàn giao.

Cố đạt tiến độ với nguồn lực hạn chế có thể làm giảm chất lượng, từ đó tăng chi phí sửa lỗi ngoài dự kiến. Vì vậy, cân bằng chi phí, chất lượng, thời gian và phạm vi là thiết yếu. Phạm vi phình rộng, **scope creep**, là một trong những tình huống khó nhất, vì tác động tiêu cực đến các ràng buộc khác và làm tăng rủi ro bàn giao.

> **Ghi chú trong sách.** Scope creep là tình trạng mục tiêu và đầu ra dự án dần mở rộng nhưng nguồn lực, thời gian, ngân sách thường không tăng tương ứng.

Kiến trúc sư cần hiểu mọi khía cạnh của từng ràng buộc, xác định rủi ro phát sinh, lập kế hoạch giảm thiểu và tìm điểm cân bằng. Xử lý tốt scope creep hỗ trợ rất nhiều cho việc bàn giao đúng hạn.

## Lựa chọn công nghệ

Lựa chọn công nghệ là nhiệm vụ cốt lõi và có thể phức tạp nhất của kiến trúc sư giải pháp. Có rất nhiều công nghệ, và họ phải xác định công nghệ phù hợp cho giải pháp.

Kiến thức cần cả chiều rộng lẫn chiều sâu để đưa ra quyết định tốt nhất, vì bộ công nghệ được chọn có thể ảnh hưởng toàn bộ việc cung cấp sản phẩm.

Mỗi vấn đề có nhiều cách giải quyết bằng những công nghệ khác nhau. Kiến trúc sư cần ghi nhớ FR, NFR và xác định tiêu chí lựa chọn. Công nghệ phải được đánh giá từ nhiều góc độ, từ tích hợp framework, API khác đến đáp ứng hiệu năng, bảo mật.

Kiến trúc sư cần chọn công nghệ đáp ứng nhu cầu hiện tại và có thể mở rộng theo nhu cầu tương lai.

## Xây dựng POC và nguyên mẫu

Tạo nguyên mẫu có lẽ là một trong những phần thú vị nhất của công việc. Để lựa chọn công nghệ đã được kiểm chứng, kiến trúc sư cần làm POC trên nhiều bộ công nghệ, phân tích mức độ phù hợp với FR và NFR. POC thiết kế giải pháp là lúc kiến trúc sư xác định những khối thành phần tạo nên giải pháp.

Mục đích POC là đánh giá công nghệ bằng một tập con các chức năng quan trọng, giúp lựa chọn bộ công nghệ dựa trên năng lực thực tế. POC có vòng đời ngắn, phạm vi xem xét thường giới hạn trong nhóm chuyên gia của đội hoặc tổ chức.

Sau khi đánh giá nhiều nền tảng bằng POC, kiến trúc sư có thể xây dựng nguyên mẫu trên bộ công nghệ đã chọn. Nguyên mẫu phục vụ trình diễn, được giới thiệu cho khách hàng để xin kinh phí. POC và nguyên mẫu còn cách xa mức sẵn sàng production. Các sản phẩm này có chức năng hạn chế, tạo ra một khó khăn trong quá trình phát triển giải pháp.

## Thiết kế và cung cấp giải pháp

Kiến trúc sư bắt đầu thiết kế sau khi hiểu FR, NFR, ràng buộc và lựa chọn công nghệ. Trong Agile, đây là quá trình lặp, yêu cầu có thể thay đổi theo thời gian và thiết kế cần đáp ứng được.

Thiết kế cần tính đến tương lai, có các khối thành phần vững chắc và đủ linh hoạt để thích ứng với thay đổi từ nhu cầu người dùng hoặc tiến bộ công nghệ. Ví dụ, nếu nhu cầu tăng gấp 10 lần, ứng dụng cần mở rộng để đáp ứng với mức thay đổi kiến trúc hạn chế. Tương tự, khi ML hay blockchain được đưa vào để giải quyết vấn đề, kiến trúc cần tiếp nhận được. Một ví dụ là dùng AI xây dựng hệ thống đề xuất dựa trên dữ liệu hiện có của ứng dụng thương mại điện tử.

> **Ghi chú trong sách.** Kiến trúc sư cần thận trọng trước thay đổi lớn về yêu cầu và áp dụng kế hoạch giảm thiểu rủi ro.

Để thiết kế có khả năng đáp ứng tương lai, sách đề xuất xem xét kiến trúc microservice liên kết lỏng dựa trên RESTful API. Các kiến trúc này có thể mở rộng để đáp ứng yêu cầu mới và tích hợp dễ dàng. Chương 6, *Các mẫu thiết kế kiến trúc giải pháp*, và Chương 7, *Các mẫu thiết kế kiến trúc cloud-native*, sẽ trình bày thêm các thiết kế kiến trúc.

## Đảm bảo khả năng vận hành, bảo trì sau khi ra mắt

Kiến trúc sư giữ vai trò quan trọng đối với khả năng vận hành sản phẩm sau khi giải pháp ra mắt. Khi số người dùng và mức sử dụng tăng, họ cần biết cách mở rộng sản phẩm, đảm bảo tính sẵn sàng cao và duy trì trải nghiệm người dùng.

Trong tình huống ngoài dự kiến như ngừng dịch vụ, họ hướng dẫn nhóm hạ tầng, hỗ trợ CNTT và triển khai phần mềm thực hiện kế hoạch khôi phục sau thảm họa để duy trì quy trình kinh doanh. Giải pháp cần đáp ứng RPO, RTO của tổ chức. RPO xác định mức mất dữ liệu chấp nhận được theo thời gian, chẳng hạn mất dữ liệu trong 15 phút. RTO xác định thời gian hệ thống cần để hoạt động trở lại. Chương 11, *Các yếu tố cần xem xét về độ tin cậy kiến trúc*, trình bày thêm RTO và RPO.

Nếu hiệu năng giảm do nhu cầu tăng, kiến trúc sư hỗ trợ mở rộng ngang để giảm nghẽn ở ứng dụng hoặc mở rộng dọc để giảm nghẽn cơ sở dữ liệu. Chương 11 trình bày thêm các cơ chế mở rộng và tự phục hồi.

Kiến trúc sư lập kế hoạch đáp ứng yêu cầu mới của sản phẩm hiện có xuất phát từ cách sử dụng hoặc lý do khác. Quan sát hành vi người dùng có thể dẫn đến thay đổi NFR. Ví dụ, người dùng có thể rời trang khi thời gian tải quá ba giây. Kiến trúc sư xem xét vấn đề, hướng dẫn nhóm xử lý các tình huống sau phát hành.

## Mở rộng mức sử dụng giải pháp và truyền bá công nghệ

Truyền bá công nghệ là một phần rất thú vị của vai trò kiến trúc sư. Họ tăng mức độ sử dụng sản phẩm, nền tảng bằng cách chia sẻ trên diễn đàn công khai, viết blog về triển khai giải pháp và tổ chức workshop trình bày lợi ích tiềm năng, cách dùng nền tảng công nghệ.

Họ xây dựng sự ủng hộ rộng rãi cho công nghệ, góp phần hình thành tiêu chuẩn. Để đảm nhiệm tốt vai trò này, kiến trúc sư cần đam mê công nghệ, có khả năng nói trước công chúng và viết tốt.

[Tiếp theo — Agile, khó khăn và phát triển kỹ năng](07-agile-thach-thuc-va-ky-nang.md)
