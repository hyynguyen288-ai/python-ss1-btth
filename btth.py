import random

patient_name = input('Nhập tên bệnh nhân: ')
sex = input('Nhập giới tính: ')
dob = int(input('Nhập năm sinh: '))
telephone = input('Nhập số điện thoại: ')
email = input('Nhập email: ')
symptom = input("Triệu chứng ban đầu: ")
expense = float(input('Chi phí khám'))


random_number = random.randint(100, 999)
patient_id = f'BN{dob}{random_number}'

print("---THẺ BỆNH NHÂN---")
print("Mã bệnh nhân: ", patient_id)
print("Tên: ", patient_name, type(patient_name))
print("Giới tính: ", sex, type(sex))
print("Năm sinh: ", dob, type(dob))
print("Điện thoại: ", telephone, type(telephone))
print("Email: ", email, type(email))
print("Triệu chứng: ",symptom, type(symptom))
print("Chi phí: ", expense, type(expense))
