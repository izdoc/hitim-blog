# Tính dễ sử dụng, khả năng tiếp cận và thiết kế cho sự phát triển

[Nội dung chương](README.md) · Trang PDF gốc 145–151

## Xây dựng ứng dụng dễ dùng và dễ tiếp cận

Hai thuộc tính này ảnh hưởng đáng kể trải nghiệm. **Usability**, tính dễ sử dụng, thể hiện ứng dụng dễ hiểu, trực quan khi tương tác, có giao diện thân thiện, điều hướng rõ, hoàn thành tác vụ hiệu quả. **Accessibility**, khả năng tiếp cận, giúp người có các dạng khuyết tật khác nhau sử dụng ứng dụng.

### Đạt tính dễ sử dụng

Bạn muốn người dùng duyệt ứng dụng liền mạch, tìm mọi thứ thuận lợi đến mức gần như không để ý mình đang điều hướng. Đó là mục tiêu của tính dễ sử dụng cao.

Thuộc tính này liên quan tốc độ học logic điều hướng ở lần đầu, khả năng khắc phục khi thao tác sai, mức hiệu quả khi hoàn thành việc. Ứng dụng phức tạp, nhiều tính năng chỉ có giá trị khi được dùng hiệu quả. Mục tiêu là giao diện trực quan, thân thiện, khiến chức năng dễ hiểu, dễ tiếp cận với mọi người. Nghiên cứu người dùng, kiểm thử khả dụng là thiết yếu để xác định, kiểm chứng trải nghiệm hiệu quả.

### Đạt khả năng tiếp cận

Ứng dụng thường nhắm người dùng toàn cầu hoặc khu vực địa lý lớn. Người dùng khác nhau về điều kiện công nghệ, khả năng thể chất. Thiết kế mang tính bao trùm giúp tiếp cận cả người mạng chậm, thiết bị cũ, có hạn chế thể chất.

Kiến trúc sư phải đưa khả năng tiếp cận vào thiết kế. Đôi khi cần tạo phiên bản ứng dụng khác để đáp ứng.

Có thể cần nhận dạng giọng nói, điều hướng bằng giọng nói, phóng to màn hình, đọc nội dung thành tiếng để hỗ trợ người khó sử dụng do hạn chế thị giác, thính giác.

Bản địa hóa cung cấp ngôn ngữ phù hợp từng vùng như tiếng Tây Ban Nha, Quan thoại, Đức, Hindi, Nhật, giúp người dùng toàn cầu điều hướng bằng ngôn ngữ địa phương.

Hình 3.12 thể hiện sự hài lòng khách hàng là thành phần quan trọng trong tính dễ dùng, khả năng tiếp cận.

![Hình 3.12 — Sự hài lòng từ tính dễ dùng và khả năng tiếp cận](assets/hinh-3.12.jpg)

*Hình 3.12 — Sự hài lòng của khách hàng nhờ tính dễ sử dụng và khả năng tiếp cận. [Bản dịch nhãn hình](CHU-TRONG-HINH.md).*

Bạn phải hiểu người dùng để đạt hai thuộc tính có quan hệ chặt này; khả năng tiếp cận là thành phần của tính dễ sử dụng. Trước thiết kế, kiến trúc sư nên cùng product owner nghiên cứu bằng phỏng vấn, khảo sát, lấy phản hồi bản mô phỏng giao diện. Hiểu giới hạn người dùng, cung cấp chức năng hỗ trợ trong phát triển.

Quyết định kiến trúc tác động trực tiếp qua những lựa chọn sau.

- Hỗ trợ trình đọc màn hình, điều hướng bàn phím.
- Cho phép tương tác giọng nói, chuyển giọng nói thành chữ.
- Đảm bảo độ tương phản, bố cục dễ đọc.
- Giao diện nhẹ cho mạng băng thông thấp.
- Bản địa hóa, nội dung đa ngôn ngữ.

Kiến trúc mở rộng cần hỗ trợ quốc tế hóa nội dung, định dạng tiền tệ, múi giờ, tuân thủ từng khu vực.

Trong ứng dụng AI, tính dễ dùng còn gồm khả năng giải thích, sự rõ ràng. Người dùng cần hiểu điều đang diễn ra, tin tưởng kết quả của đề xuất AI hay quyết định tự động. Đặc biệt, AI tác nhân phải phản hồi rõ hành động đã thực hiện, đề xuất đã tạo, quyết định đã đưa ra. Minh bạch tăng niềm tin, chấp nhận sử dụng.

Hai thuộc tính thúc đẩy sự hài lòng. Cần hiểu người dùng sớm, đảm bảo kiến trúc phát triển cùng nhu cầu. Chất lượng kỹ thuật luôn gắn với trải nghiệm con người.

Đây là vấn đề kiến trúc vì ảnh hưởng cấu trúc frontend, phân phối nội dung, bản địa hóa, ngân sách hiệu năng, design system, luồng định danh, quan sát, tuân thủ. Cổng y tế cần công nghệ hỗ trợ, tải trang nhanh, đa ngôn ngữ, phiên an toàn, thành phần nhất quán trên web, di động.

Khi ra mắt, nhóm nên lên kế hoạch A/B test, đưa phần nhỏ lưu lượng đến tính năng mới, hiểu phản ứng. A/B test so sánh hai phiên bản ứng dụng để đánh giá hiệu quả, chọn phương án tốt hơn. Sau ra mắt, cần cơ chế phản hồi liên tục qua biểu mẫu hoặc hỗ trợ khách hàng để cải thiện thiết kế.

Người dùng tiếp tục thay đổi nên kiến trúc cần đáp ứng nhu cầu tăng. Điều đó đòi hỏi khả năng mở rộng chức năng, thích ứng tương lai, được trình bày tiếp theo.

## Kiến trúc đáp ứng tương lai, mở rộng và tái sử dụng được

Doanh nghiệp liên tục phát triển. Ứng dụng cần tăng quy mô, thêm tính năng, tích hợp, đáp ứng kỳ vọng mới. Thiết kế tốt cho phép linh hoạt phát triển mà hạn chế phải làm lại toàn bộ kiến trúc mỗi lần kinh doanh thay đổi.

Đáp ứng tương lai nghĩa là hệ thống thích ứng với thay đổi với gián đoạn tối thiểu. Bắt đầu bằng mô-đun hóa, liên kết lỏng ở nơi phù hợp. Kiến trúc RESTful hoặc hàng đợi có thể tạo giao tiếp liên kết lỏng giữa mô-đun, ứng dụng. Chương 6 trình bày thêm các loại kiến trúc. Ở đây là ví dụ đơn giản về tính linh hoạt.

Để mô-đun hóa, tổ chức thường muốn nền tảng có các nhóm tính năng rồi phát hành thành ứng dụng riêng. Điều này cần thiết kế tái sử dụng.

Hình 3.13 minh họa kiến trúc API trong thương mại điện tử. Các dịch vụ danh mục, đơn hàng, thanh toán, giao hàng độc lập, ứng dụng người dùng chọn kết hợp tùy nhu cầu. Khách dùng trình duyệt, di động đặt đơn cần danh mục để duyệt sản phẩm, đơn hàng để đặt, thanh toán để trả tiền.

Dịch vụ danh mục, đơn hàng kết nối giao hàng để đưa hàng đến cửa khách. Cửa hàng vật lý dùng POS, nhân viên quét mã vạch, đặt đơn thay khách, thu tiền. Khách nhận hàng tại chỗ nên luồng này chưa cần dịch vụ giao hàng.

![Hình 3.13 — Kiến trúc API có thể mở rộng chức năng](assets/hinh-3.13.jpg)

*Hình 3.13 — Kiến trúc mở rộng chức năng dựa trên API. [Bản dịch nhãn hình](CHU-TRONG-HINH.md).*

Reward API minh họa tích hợp API bên thứ ba. Có thể mở rộng thiết kế để cung cấp quyền lợi khi mua hàng, giữ khách hiện tại, thu hút khách mới. Dịch vụ thanh toán được dùng lại cho đặt hàng trực tuyến, tại cửa hàng; cũng có thể dùng cho thẻ quà tặng, dịch vụ ăn uống hoặc dịch vụ khác của tổ chức.

Thiết kế đáp ứng tương lai còn liên quan API, framework. Mô-đun hóa, trừu tượng, giao diện rõ giúp thêm chức năng với mức viết lại mã hiện có thấp. Tách trách nhiệm rõ cho dịch vụ phát triển độc lập.

| Khái niệm | Ý nghĩa | Trọng tâm kiến trúc |
|---|---|---|
| Khả năng mở rộng chức năng | Thêm năng lực mới với mức thiết kế lại hạn chế. | Phiên bản API, điểm cắm mở rộng, sự kiện, ranh giới miền. |
| Khả năng tái sử dụng | Dùng thành phần trong nhiều bối cảnh. | Dịch vụ, thư viện dùng chung, mẫu, năng lực nền tảng. |
| Khả năng tương tác | Giao tiếp với hệ thống khác. | Hợp đồng, giao thức, định danh, định dạng dữ liệu, quản trị. |
| Khả năng chuyển đổi môi trường | Chuyển giữa môi trường, nhà cung cấp. | Trừu tượng, container, tiêu chuẩn mở, cô lập phụ thuộc. |

*Bảng 3.4 — Các khái niệm cho kiến trúc sẵn sàng phát triển trong tương lai.*

Với AI, AI tác nhân, bạn có thể muốn thêm nhà cung cấp mô hình, cải thiện chiến lược suy luận, tích hợp công cụ, đổi bộ nhớ. Gắn chặt vào endpoint hoặc quy trình cụ thể khiến thay đổi tốn kém, rủi ro. Lớp trừu tượng quanh gọi mô hình, giao diện công cụ, điều phối hỗ trợ thử nghiệm, đổi mới, giữ ổn định.

Kiến trúc tái sử dụng chuẩn bị tích hợp hệ sinh thái. Khi tổ chức phối hợp đối tác, nền tảng bên thứ ba, API cần giao diện an toàn, ổn định. Mở rộng chức năng kết hợp tương tác giúp kết nối hệ sinh thái rộng hơn với ít thiết kế lại. Mục tiêu là thiết kế cho tiến hóa, giúp hệ thống thích ứng thuận lợi khi nhu cầu đổi.

Mở rộng ứng dụng thường cần trao đổi dữ liệu, giao dịch với sản phẩm khác. Khả năng tương tác cho phép dùng năng lực hệ thống lân cận để thêm tính năng. Phần tiếp theo giải thích cách thiết kế tương thích.

[Tiếp theo — Tương tác, chuyển đổi môi trường và tự động hóa](07-tuong-tac-chuyen-doi-va-tu-dong-hoa.md)
