raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

def normalize_phone(phone):
    phone = phone.replace("-", "").strip()
    if phone.isdigit():
        return "******" + phone[6:]
    else:
        return "Invalid Format"

def parse_data(raw_data):
    employees = []
    records = raw_data.strip().split("|")
    for record in records:
        fields =record.split(";")
        emp_id =fields[0].strip().upper()
        name = fields[1].strip().title()
        phone = normalize_phone(fields[2].strip())
        dept = fields[3].strip().upper()
        employees.append({"ID": emp_id, "Name": name, "Phone": phone, "Dept": dept})
    return employees
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")

    choice = input("Chọn chức năng (1-4): ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    match int(choice):
        case 1:
            print("\nDữ liệu gốc:")
            print(raw_data)

        case 2:
            employees =parse_data(raw_data)
            print("\nBÁO CÁO NHÂN VIÊN")
            print(f"{'ID':<15}{'Họ tên':<20}{'SĐT':<20}{'Phòng ban':<10}")
            for emp in employees:
                print(f"{emp['ID']:<15}{emp['Name']:<20}{emp['Phone']:<20}{emp['Dept']:<10}")

        case 3:
            employees =parse_data(raw_data)
            search_id = input("Nhập mã nhân viên cần tìm: ").strip().upper()
            found = False
            for emp in employees:
                if emp["ID"] == search_id:
                    print("\nThông tin nhân viên:")
                    print("ID:", emp["ID"])
                    print("Họ tên:", emp["Name"])
                    print("SĐT:", emp["Phone"])
                    print("Phòng ban:", emp["Dept"])
                    found = True
                    break
            if not found:
                print("Không tìm thấy nhân viên")

        case 4:
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
