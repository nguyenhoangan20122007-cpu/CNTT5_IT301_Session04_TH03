Phân tích và thiết kế J&T Waybill Check CLI

Mỗi đơn đã nhận gồm mã vận đơn và tên người nhận. Khi mở ca, chương trình lấy bản sao của ba đơn mẫu. Mã được lưu ở dạng JT theo sau bởi đúng 10 chữ số. Chữ số cuối là chữ số kiểm tra Luhn.

Chức năng 1 – Kiểm tra mã vận đơn

Chọn 1 rồi nhập một mã. Chương trình bỏ khoảng trắng và dấu gạch ngang, đồng thời chuyển chữ cái sang chữ hoa. Ví dụ, jt 8402-1937-52 trở thành JT8402193752 và cho kết quả Mã JT8402193752 hợp lệ. Nếu mã có đúng dạng nhưng chữ số kiểm tra sai, chẳng hạn JT8402193753, chương trình in Mã JT8402193753 sai chữ số kiểm tra.

Nếu mã rỗng, thiếu hoặc thừa chữ số, sai tiền tố JT hoặc chứa chữ cái trong phần số, chương trình in Lỗi: Mã vận đơn phải gồm JT và 10 chữ số.

Chọn 2 rồi nhập chín chữ số đầu. Chương trình tính tổng Luhn của phần này với chữ số ngoài cùng bên phải được gấp đôi, vì chữ số kiểm tra sẽ đứng sau nó. Chữ số kiểm tra bằng phần dư của số đối của tổng khi chia cho 10. Ví dụ, 260455901 cho tổng 31, chữ số kiểm tra 9 và kết quả Mã đầy đủ: JT2604559019. Đầu vào sai cho thông báo Lỗi: Cần đúng 9 chữ số.

Chức năng 2 – Nhận đơn

Người dùng nhập mã và tên người nhận. Chương trình chuẩn hóa mã, kiểm tra dạng, kiểm tra Luhn rồi kiểm tra trùng trong danh sách đơn đã nhận. Tên người nhận được bỏ khoảng trắng ở hai đầu. Khi dữ liệu hợp lệ, đơn được thêm vào cuối danh sách. Ví dụ, nhận mã JT2604559019 cho Phạm Minh Thư trong ca mẫu sẽ in Đã nhận JT2604559019 cho Phạm Minh Thư. Có 4 đơn.

Mã sai dạng dùng thông báo như chức năng kiểm tra mã. Mã đúng dạng nhưng sai Luhn cho thông báo Lỗi: Mã vận đơn sai chữ số kiểm tra. Mã đã nhận cho thông báo như Lỗi: Mã JT8402193752 đã được nhận. Tên rỗng hoặc chỉ có khoảng trắng cho thông báo Lỗi: Người nhận không được để trống. Danh sách đơn giữ nguyên sau mỗi lỗi.

Chức năng 3 – Kiểm tra lô mã của đối tác

Người dùng nhập các mã cách nhau bằng dấu phẩy. Chương trình đếm mã đúng và in số mã hợp lệ trên tổng số mã. Ví dụ, lô có hai mã hợp lệ trong bốn mã sẽ in Hợp lệ 2/4 mã. Nếu có mã sai, chương trình in thêm một dòng bắt đầu bằng Mã sai: và liệt kê theo thứ tự nhập. Mã sai được hiển thị như lúc nhập sau khi bỏ khoảng trắng hai đầu.

Nếu nhập một dòng rỗng hoặc chỉ có khoảng trắng, chương trình in Hợp lệ 0/0 mã. Nếu mọi mã đều hợp lệ, chương trình chỉ in dòng thống kê. Một mục để trống giữa các dấu phẩy được tính là một mã sai.

Chức năng 4 – Xem đơn đã nhận

Người dùng chọn mục 4. Chương trình in từng đơn theo thứ tự nhận, gồm số thứ tự, mã vận đơn và tên người nhận. Ví dụ, dòng đầu là 1. JT8402193752 | Nguyễn Hoài An.

Chức năng 5 – Thoát

Người dùng chọn mục 5. Chương trình in Đã đóng ca nhận hàng. Tạm biệt! rồi kết thúc.

Luồng chương trình

Tạo danh sách đơn mẫu rồi hiển thị menu chính. Đọc lựa chọn, hỏi thêm dữ liệu nếu cần và gọi hàm nghiệp vụ. Các hàm trong van_don.py nhận dữ liệu qua tham số, trả giá trị hoặc báo ValueError. main.py thực hiện nhập liệu, in kết quả và hiển thị lỗi. Sau mỗi thao tác, chương trình quay lại menu chính. Menu phụ sai in Lựa chọn không hợp lệ. Menu chính sai in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.

Thiết kế đệ quy

clean. Trường hợp cơ sở là chuỗi rỗng hoặc có một ký tự. Chuỗi rỗng, dấu gạch ngang hoặc ký tự khoảng trắng cho chuỗi rỗng. Ký tự còn lại được đổi thành chữ hoa. Với chuỗi dài hơn, chia đôi chuỗi, làm sạch hai nửa bằng đệ quy rồi nối nửa trái trước nửa phải. Hai nửa đều ngắn hơn chuỗi ban đầu nên cuối cùng chạm trường hợp cơ sở.

luhn_sum. Trường hợp cơ sở là chuỗi không còn chữ số và trả 0. Ở mỗi tầng, lấy chữ số ngoài cùng bên phải. Nếu double là True, gấp đôi chữ số và trừ 9 khi kết quả lớn hơn 9. Cộng giá trị đó với kết quả đệ quy của phần bên trái, đồng thời đảo double cho lời gọi kế tiếp. Mỗi bước bỏ một chữ số nên hàm dừng khi chuỗi rỗng.

invalid_codes. Lô rỗng trả danh sách rỗng. Lô một mã thì chuẩn hóa và kiểm tra Luhn. Nếu hợp lệ, trả danh sách rỗng. Nếu sai dạng hoặc sai Luhn, trả danh sách chứa mã ban đầu đã bỏ khoảng trắng hai đầu. Với lô nhiều mã, chia lô thành hai nửa, lọc từng nửa rồi nối kết quả trái trước phải để giữ thứ tự. Mỗi nửa ngắn hơn lô ban đầu nên cuối cùng còn tối đa một mã.

Chạy tay luhn_sum("8402193752", False)

Tầng gọi | Chuỗi còn lại | Chữ số đang xét | Gấp đôi | Giá trị cộng

1 | 8402193752 | 2 | Không | 2

2 | 840219375 | 5 | Có | 10 − 9 = 1

3 | 84021937 | 7 | Không | 7

4 | 8402193 | 3 | Có | 6

5 | 840219 | 9 | Không | 9

6 | 84021 | 1 | Có | 2

7 | 8402 | 2 | Không | 2

8 | 840 | 0 | Có | 0

9 | 84 | 4 | Không | 4

10 | 8 | 8 | Có | 16 − 9 = 7

11 | Chuỗi rỗng | Không còn chữ số | Không | Trả về 0

Khi các lời gọi trả về, tổng là 2 + 1 + 7 + 6 + 9 + 2 + 2 + 0 + 4 + 7 = 40. Tổng chia hết cho 10 nên JT8402193752 có chữ số kiểm tra đúng.

Chi phí sao chép chuỗi khi làm sạch

Nếu mỗi lời gọi bỏ ký tự đầu bằng text[1:], chuỗi mới lần lượt dài n − 1, n − 2, ..., 1 và 0. Tổng số ký tự được sao chép chỉ riêng cho các lát cắt là n(n − 1)/2. Do đó cách này mất O(n²) thời gian sao chép và có độ sâu đệ quy O(n). Việc nối lại kết quả có thể tốn thêm O(n²) thời gian nếu hầu hết ký tự được giữ.

Bài làm chia đôi chuỗi. Các lát cắt ở mỗi tầng sao chép tối đa n ký tự và có O(log n) tầng. Tổng chi phí cắt và nối là O(n log n), còn độ sâu đệ quy là O(log n). Lô mã cũng được chia đôi để độ sâu đệ quy tăng theo log của số mã.
