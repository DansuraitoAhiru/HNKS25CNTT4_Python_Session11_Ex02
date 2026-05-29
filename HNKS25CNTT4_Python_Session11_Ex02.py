# code gốc
# Thông tin nhân viên ban đầu
# employee = {
#     "employee_id": "NV001",
#     "full_name": "Nguyễn Văn An",
#     "department": "Python Backend",
#     "status": "probation"
# }

# # Lấy mã nhân viên
# employee_id = employee[0]

# # Lấy họ tên nhân viên
# full_name = employee["name"]

# # Cập nhật trạng thái nhân viên
# employee["employee_status"] = "official"

# # Thêm lương cơ bản
# employee.append("base_salary", 15000000)

# # Xóa phòng ban
# del employee["team"]

# print("Mã nhân viên:", employee_id)
# print("Họ tên nhân viên:", full_name)
# print("Thông tin nhân viên sau xử lý:", employee)

# Phân tích lỗi:
# Dictionary employee gồm những key "empolyee_id", "full_name", "department", "status"
# employee_id = employee[0] gây lỗi vì dict ko tồn tại key 0
# Dictionary ko truy cập phần tử bằng index giống list
# Muốn lấy mã nhân viên "NV001", cần viết employee_id = employee[0]
# full_name = employee["name"] vì trong dict chỉ có key "full_name" chứ ko phải "name"
# Key đúng để lấy họ tên nhân viên là "full_name"
# employee["employee_status"] = "official" cập nhật sai vì đang lấy key sai, cái này là tao thêm phần tử mới luôn rồi
# Muốn cập nhật trạng thái nhân viên, cần dùng key "status"
# employee.append("base_salary", 15000000) gây lỗi vì dict ko có phương pháp append
# Muốn thêm lương cơ bản base_salary bằng 15000000, cần viết employee[]"base_salary"] = 15000000
# del employee["team"] gây lỗi vì trong dict ko có key "team"
# Muốn xóa thông tin phòng ban, cần dùng key "department"

# sửa
# Thông tin nhân viên ban đầu
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

# Lấy mã nhân viên
employee_id = employee["employee_id"]

# Lấy họ tên nhân viên
full_name = employee["full_name"]

# Cập nhật trạng thái nhân viên
employee["status"] = "official"

# Thêm lương cơ bản
employee["base_salary"] = 15000000

# Xóa phòng ban
del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)