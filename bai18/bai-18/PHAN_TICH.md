Phân tích và thiết kế: kế hoạch tiết kiệm góp tăng dần
1. Input / Output
Hàm	Đầu vào (kiểu dữ liệu)	Trả về khi hợp lệ	Trả về trong các bẫy
savings_schedule	balance, goal, monthly, step (số)	List các tuple (tháng, số dư)	[] nếu đã đủ; None nếu dữ liệu sai hoặc không đạt sau 600 tháng
months_needed	balance, goal, monthly, step (số)	Số tháng (int)	0 nếu đã đủ; None nếu dữ liệu sai hoặc không khả thi
plan_message	balance, goal, monthly, step (số)	Chuỗi thông báo	Một trong ba thông báo tương ứng: đã đủ, không khả thi, dữ liệu không hợp lệ
2. Ba câu hỏi kiểm tra; độ sâu call stack; hàm viết bằng vòng lặp
Hàm	Cơ sở	Phần ghép	Tiến về cơ sở	Độ sâu lớn nhất
savings_schedule	Đạt mục tiêu hoặc tháng > 600	[(month, balance)] + result	month tăng 1 mỗi lần gọi	601 lời gọi hàm phụ
months_needed	Không dùng đệ quy	Không có	Không áp dụng	0
plan_message	Không dùng đệ quy	Không có	Không áp dụng	0
Cơ sở: Số dư đạt mục tiêu thì trả về []; tháng vượt 600 thì trả về None.
Mỗi lời gọi đệ quy tăng month thêm 1.
Có return để ghép kết quả các tháng.
Hai hàm còn lại dùng lại savings_schedule, không viết lại thuật toán tính lịch.
3. Đệ quy hay vòng lặp cho savings_schedule; giới hạn 600 tháng

Chọn đệ quy để luyện tập kiến thức về trường hợp cơ sở, lời gọi đệ quy và ghép kết quả.

Mỗi lần gọi, tháng tăng 1 nên tiến gần trường hợp cơ sở. Tuy nhiên, tối đa có 601 lời gọi, có nguy cơ vượt giới hạn đệ quy mặc định của Python.

Nếu giới hạn tăng lên 5.000 tháng, nên chuyển sang vòng lặp để tránh RecursionError và tiết kiệm bộ nhớ call stack.

4. Chạy tay bẫy 2

Số dư ban đầu: 0đ. Mục tiêu: 3.000.000đ. Góp đầu: -200.000đ. Tăng mỗi tháng: 100.000đ.

Tháng	Mức góp	Có góp?	Số dư
1	-200.000đ	Không	0đ
2	-100.000đ	Không	0đ
3	0đ	Không	0đ
4	100.000đ	Có	100.000đ
5. Độ phức tạp

Gọi m là số tháng thực hiện, tối đa 600.

Hàm	Thời gian	Bộ nhớ
savings_schedule	O(m)	O(m), gồm danh sách và call stack
months_needed	O(m)	O(m), do sử dụng lịch
plan_message	O(m)	O(m), do sử dụng lịch
Nghiên cứu mở rộng
Giới hạn độ sâu đệ quy, rủi ro khi nâng giới hạn

Python dùng giới hạn đệ quy để tránh chương trình gọi hàm quá sâu, gây tràn stack và ảnh hưởng đến sự ổn định của chương trình.

sys.getrecursionlimit() dùng để xem giới hạn hiện tại.

sys.setrecursionlimit() dùng để thay đổi giới hạn. Nếu đặt quá cao, chương trình có thể tràn stack và làm Python hoặc tiến trình bị lỗi nghiêm trọng thay vì chỉ báo RecursionError.

Giới hạn	Độ sâu chạy được
Mặc định	Điền kết quả chạy thực tế
5.000	Điền kết quả chạy thực tế

Phiên bản Python: Điền kết quả từ python --version.

Đề xuất khi nâng lên 5.000 tháng:

Nên chuyển savings_schedule sang vòng lặp for để tránh đệ quy quá sâu, hạn chế lỗi và giảm bộ nhớ sử dụng.
