import random

full_name = input("Nhập tên bệnh nhân: ")
gender = input("Nhập giới tính: ")
year_btd = int(input("Nhập năm sinh: "))
phone_number = input("Nhập số điện thoại: ")
email = input("Nhập email: ")
symptom = input("Nhập triệu chứng ban đầu: ")
price = float(input("Nhập chi phí khám: "))

random_number = random.randint(100, 999)
patient_id = f"BN{year_btd}{random_number}"

print("\n--- THẺ BỆNH NHÂN ---")
print(f"Mã bệnh nhân: {patient_id}")

print(f"Tên: {full_name} ({type(full_name).__name__})")
print(f"Giới tính: {gender} ({type(gender).__name__})")
print(f"Năm sinh: {year_btd} ({type(year_btd).__name__})")
print(f"Điện thoại: {phone_number} ({type(phone_number).__name__})")
print(f"Email: {email} ({type(email).__name__})")
print(f"Triệu chứng: {symptom} ({type(symptom).__name__})")
print(f"Chi phí khám: {price} VND ({type(price).__name__})")