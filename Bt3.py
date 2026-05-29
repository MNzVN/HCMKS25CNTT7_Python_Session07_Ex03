raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn: ").strip()
    
    if choice == '1':
        print("\n[Dữ liệu gốc]:")
        print(raw_data)
        
    elif choice == '2':
        print("\n[Báo cáo nhân sự]")
        print(f"{'ID':<10} | {'HỌ VÀ TÊN':<20} | {'SỐ ĐIỆN THOẠI':<15} | {'PHÒNG BAN'}")
        print("-" * 65)
        
        emp_list = raw_data.split("|")
        for emp_raw in emp_list:
            fields = emp_raw.split(";")
            if len(fields) == 4:
                emp_id = fields[0].strip().upper()
                name = fields[1].strip().title()
                dept = fields[3].strip().upper()
                
                phone_raw = fields[2].strip().replace("-", "")
                if phone_raw.isdigit():
                    phone = "******" + phone_raw[6:]
                else:
                    phone = "Invalid Format"
                    
                print(f"{emp_id:<10} | {name:<20} | {phone:<15} | {dept}")
                
    elif choice == '3':
        search_id = input("Nhập mã ID cần tìm: ").strip().upper()
        
        emp_list = raw_data.split("|")
        found = False
        
        for emp_raw in emp_list:
            fields = emp_raw.split(";")
            if len(fields) == 4:
                emp_id = fields[0].strip().upper()
                
                if emp_id == search_id:
                    name = fields[1].strip().title()
                    dept = fields[3].strip().upper()
                    
                    phone_raw = fields[2].strip().replace("-", "")
                    if phone_raw.isdigit():
                        phone = "******" + phone_raw[6:]
                    else:
                        phone = "Invalid Format"
                        
                    print("\n[Thông tin nhân viên]")
                    print(f"ID: {emp_id}")
                    print(f"Họ tên: {name}")
                    print(f"SĐT: {phone}")
                    print(f"Phòng ban: {dept}")
                    found = True
                    break
                    
        if not found:
            print("\nKhông tìm thấy nhân viên")
            
    elif choice == '4':
        print("\nThoát chương trình")
        break
        
    else:
        print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")