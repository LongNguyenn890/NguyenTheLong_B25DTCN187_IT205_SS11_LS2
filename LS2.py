# Dict employee gồm các key: employee_id, full_name, department, status
# Lỗi vì ko tồn tại key nào là 0
# Dict không truy cập phần tử bằng index
# Muốn lấy 'NV001' cần: employee['employee_id']
# Key đúng để lấy họ tên nhân viên là : full_name
# Chưa cập nhật được vì sai tên key
# Muốn cập nhật cần dùng key: status
# Dict không có phương thức append()
# Muốn thêm cần: employee['base_salary'] = 15000000
# lỗi vì key không tồn tại
# Muốn xóa phòng ban cần dùng key: department

# Thông tin nhân viên ban đầu
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

# Lấy mã nhân viên
employee_id = employee['employee_id']

# Lấy họ tên nhân viên
full_name = employee["full_name"]

# Cập nhật trạng thái nhân viên
employee["status"] = "official"

# Thêm lương cơ bản
employee['base_salary'] = 15000000

# Xóa phòng ban
del employee['department']

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)