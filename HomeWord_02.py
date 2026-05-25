print("--- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ---")
name_patient = input("Nhậo tên bệnh nhân: ")
weight = float(input("Nhập cân năngj bệnh nhân: "))

print("--- KIỂM TRA DỮ LIỆU LƯU TRỮ ---")
print("Bệnh nhân: ", name_patient)
print("Cân nặng: ", weight)

#Trưởng nhóm IT viết thêm dòng này để kiểm tra dữ liệu của cân nặng
print("CẢNH BÁO - Kiểu dữ liệu đang lưu là: ", type(weight))

# PHÂN TÍCH LỖI HỆ THỐNG (MAINTENANCE LOG)
# 1. Luồng thực thi (Trace): Nhập tên/cân nặng -> In kiểm tra -> In type(weight).
# 2. Đặc điểm hàm input(): Luôn trả về kiểu chuỗi (String/str) với mọi dữ liệu nhập.
# 3. Nguyên nhân lỗi: Thiếu ép kiểu (Type Casting). Người dùng nhập số nhưng
#    biến 'weight' lại lưu chuỗi (ví dụ: "70" thay vì 70), gây sai sót khi lưu trữ
#    và không thể tính toán toán học (như tính BMI, kiểm tra chỉ số sinh tồn).

#Cách khắc phục là sử dụng ép kiểu dữ liệu ngay tại chỗ nhập cân nặng