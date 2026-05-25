'''
- cả student_name.strip() , student_name.title() , student_code.upper() , email.lower() 
đều không cho kết quả như mong muốn vì chuỗi bất biến , không thể thay đổi trực tiếp ,vì
thế cần phải tạo biến mới rồi mới sử dụng phương thức 
'''
student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  " 

a = student_name.strip().title() 
b =  student_code.strip().upper()
c = email.strip().lower()

print(f"Họ tên : {a}")
print(f"Mã học viên : {b}")
print(f"Email : {c}")