print('-- HỆ THÔNG TIẾP NHẬN BỆNH NHÂN --');
name_patient = input('Nhập tên bệnh nhân: ');
age = int(input('Mời bạn nhập tuổi: '));
symptom = input('Mời bạn nhập triệu chứng: ');

# Lỗi nằm ở phần print cuối cùng: đã in sai biến.

# Sửa lại phần print cuối cùng để in đúng biến đã nhập.
print('-- PHIẾU KHÁM BỆNH --');
print('Tên bệnh nhân: ', name_patient);
print('Tuổi: ', age);
print('Triệu chứng: ', symptom);