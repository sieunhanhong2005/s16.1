# Danh sách chẩn đoán hiện tại của bệnh nhân Nguyễn Văn A
patient_diagnoses = ["Sốt Xuất Huyết"]

# Hàm chuẩn hóa tên bệnh và thêm vào hồ sơ
def add_diagnosis(raw_diagnosis, current_list):
    # 1. Chuẩn hóa chuỗi: Xóa khoảng trắng thừa và viết hoa chữ cái đầu mỗi từ
    # (Sử dụng method chaining và gán lại giá trị cho biến)
    normalized_diagnosis = raw_diagnosis.strip().title()
    
    # 2. Cập nhật danh sách: Thêm nguyên vẹn chuỗi đã chuẩn hóa vào list
    current_list.append(normalized_diagnosis)
    
    return current_list

# Bác sĩ nhập thêm một chẩn đoán mới bị lỗi định dạng
new_diagnosis = "   viEm phE QUan   "

# Gọi hàm để xử lý và cập nhật hồ sơ
updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)

# Hiển thị kết quả ra Console
print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)