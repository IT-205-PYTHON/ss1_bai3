# 1. Phân tích bài toán
# a. Bối cảnh

# Hiện tại bộ phận lễ tân của phòng khám đang tiếp nhận bệnh nhân bằng phương pháp thủ công:

# Ghi sổ giấy
# Phát số thứ tự bằng tay
# Khó kiểm tra và tra cứu
# Dễ sai sót khi chuyển bệnh nhân đến khoa/phòng khám

# Do đó cần xây dựng một module CLI giúp:

# Tiếp nhận thông tin bệnh nhân nhanh chóng
# Chuẩn hóa dữ liệu
# Tự động tạo Phiếu khám bệnh điện tử
# 2. Phân tích Input / Output
# a. Input (Dữ liệu đầu vào)

# Hệ thống yêu cầu nhân viên lễ tân nhập 3 thông tin bắt buộc:

# Thông tin	Kiểu dữ liệu	Ví dụ
# Họ và tên bệnh nhân	String	Nguyễn Văn A
# Mã bệnh án	String	BN1024, BA9901
# Khoa/Phòng khám	String	Khoa Nội, Phòng Khám Mắt
# b. Output (Dữ liệu đầu ra)

# Sau khi nhập xong, hệ thống hiển thị Phiếu khám bệnh điện tử theo đúng chuẩn định dạng:

# ========================================
#         PHIẾU KHÁM BỆNH ĐIỆN TỬ
# ========================================
# Bệnh nhân : Nguyễn Văn A
# Mã BA     : BN1024
# Chuyển tới: Khoa Nội
# ========================================
# Tiếp nhận bệnh nhân thành công!
# 3. Đề xuất giải pháp
# a. Ý tưởng xử lý

# Chương trình hoạt động theo các bước:

# Hiển thị giao diện CLI
# Nhập thông tin bệnh nhân
# Lưu dữ liệu vào biến
# Tạo phiếu khám bệnh điện tử
# Hiển thị kết quả xác nhận
# b. Các hàm sử dụng
# Hàm	Chức năng
# input()	Nhập dữ liệu từ bàn phím
# print()	Hiển thị dữ liệu ra màn hình
# strip()	Xóa khoảng trắng dư thừa
# f-string	Định dạng chuỗi hiển thị
# 4. Thiết kế thuật toán (Pseudocode)
# Bắt đầu chương trình

# Hiển thị tiêu đề chương trình

# Nhập họ tên bệnh nhân
# Lưu vào biến ho_ten

# Nhập mã bệnh án
# Lưu vào biến ma_benh_an

# Nhập khoa/phòng khám
# Lưu vào biến khoa_kham

# Hiển thị phiếu khám bệnh điện tử:
#     - Họ tên
#     - Mã bệnh án
#     - Khoa/phòng khám

# Hiển thị thông báo tiếp nhận thành công

# Kết thúc chương trình
# 5. Mô tả các bước thực hiện tuần tự
# Bước 1:

# Khởi động chương trình CLI.

# Bước 2:

# Hệ thống yêu cầu nhân viên lễ tân nhập:

# Họ tên bệnh nhân
# Mã bệnh án
# Khoa/phòng khám
# Bước 3:

# Hệ thống tiếp nhận và lưu dữ liệu.

# Bước 4:

# Tạo Phiếu khám bệnh điện tử theo định dạng chuẩn.

# Bước 5:

# Hiển thị thông báo xác nhận tiếp nhận thành công.




# (2) TRIỂN KHAI CODE PYTHON
name_patient= input('Nhập họ và tên: ');
id_patient = input('Nhập mã bệnh án: ');
clinic = input('Nhập Khoa/Phòng Khám: ');

print('-- Phiếu khám bệnh điện tử -- ');
print('Bệnh nhân: ',name_patient,' - Mã BA: ',id_patient,' - Chuyển tới: ',clinic);