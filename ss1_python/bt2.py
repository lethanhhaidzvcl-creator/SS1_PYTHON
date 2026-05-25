# Do input luôn in ra kiểu chuỗi, nếu muốn nhập số thì phải ép kiểu về số.

print("-- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN --")
name_patient = input("Nhập tên bệnh nhân: ")
weight = float(input("Nhập cân nặng (kg): ")) # Ép kiểu về số thực (float) vì cân nặng có thể có phần thập phân.

print("-- KIỂM TRA DỮ LIỆU LƯU TRỮ --")
print("Tên bệnh nhân: ", name_patient)
print("Cân nặng: ", weight)

print("CẢNH BÁO - Kiểu dữ liệu của cân nặng: ", type(weight))