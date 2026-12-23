Phân tích và thiết kế: thứ tự lên máy bay Vietjet

1. Input / Output
- Chức năng 1: Xem thứ tự lên máy bay
  Dữ liệu nhập (kiểu): Danh sách hành khách (list)
  Kết quả in ra khi hợp lệ: Danh sách khách đã xếp theo nhóm, hàng và chữ ghế
  Thông báo trong các bẫy: Không còn khách chờ

- Chức năng 2: Check-in hành khách
  Dữ liệu nhập (kiểu): Mã vé, nhóm, ghế (str)
  Kết quả in ra khi hợp lệ: Đã check-in VJ1007
  Thông báo trong các bẫy:
    Mã vé phải có dạng VJ và 4 chữ số
    Hành khách đã check-in: VJ1007
    Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường
    Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F
    Ghế 31F đã có người

- Chức năng 3: Mời khách lên máy bay
  Dữ liệu nhập (kiểu): Số khách k (int)
  Kết quả in ra khi hợp lệ: Mời lên máy bay: VJ1004, VJ1002
  Thông báo trong các bẫy: Số khách phải từ 1 đến <n>

- Chức năng 4: Thoát
  Dữ liệu nhập (kiểu): Lựa chọn 4 (int)
  Kết quả in ra khi hợp lệ: Kết thúc chương trình
  Thông báo trong các bẫy: Không có

2. Luồng chương trình
- Khởi tạo danh sách 6 hành khách mẫu
- Hiển thị menu và nhận lựa chọn
- Thực hiện chức năng tương ứng
- Kiểm tra, chuẩn hóa dữ liệu và xử lý lỗi
- Quay lại menu cho đến khi người dùng chọn 4

3. Khóa so sánh ba tiêu chí
- Nhóm: Hỗ trợ đặc biệt = 0, SkyBoss = 1, Thường = 2
- Hàng ghế: Dùng số âm để xếp hàng lớn trước
- Chữ ghế: Xếp tăng dần từ A đến F
- Khóa so sánh: (uu_tien_nhom, -hang_ghe, chu_ghe)
- Ví dụ: Khách Thường ghế 31F có khóa (2, -31, "F")

4. Insertion sort: giải thuật, lưu đồ, chạy tay
- Giải thuật: Sao chép danh sách, duyệt từ phần tử thứ hai, dịch các khách có khóa lớn hơn sang phải rồi chèn khách vào đúng vị trí. Không thay đổi danh sách gốc
- Lưu đồ: Bắt đầu -> Sao chép danh sách -> So sánh khóa -> Dịch phần tử -> Chèn đúng vị trí -> Lặp đến hết -> Kết thúc
- Chạy tay: Giả sử danh sách ban đầu theo thứ tự mã vé (viết tắt bỏ VJ)
  Ban đầu: [1001, 1002, 1003, 1004, 1005, 1006]
  Lượt 1: [1002, 1001, 1003, 1004, 1005, 1006]
  Lượt 2: [1002, 1003, 1001, 1004, 1005, 1006]
  Lượt 3: [1004, 1002, 1003, 1001, 1005, 1006]
  Lượt 4: [1004, 1002, 1005, 1003, 1001, 1006]
  Lượt 5: [1004, 1002, 1006, 1005, 1003, 1001]
- Kết quả: Danh sách được xếp đúng theo nhóm ưu tiên, hàng ghế giảm dần và chữ ghế tăng dần