raw_input = "   nGuyen vaN aN  ;  2004   "
choice = 0
name_part = ""
birth_year = 0
code_id = ""
email = ""

while choice != 4:
    print("===========HỆ THỐNG XỬ LÝ THÀNH VIÊN===========")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa họ tên và tính tuổi")
    print("3. Tạo mã ID và Email")
    print("4. Thoát chương trình")
    print("="*45)
    choice = int(input("Enter your choice: "))
    
    if choice == 1:
        print("1. Hiển thị chuỗi dữ liệu gốc")
        print("Chuỗi dữ liệu gốc:", raw_input)
        
    elif choice == 2:
        print("2. Chuẩn hóa họ tên và tính tuổi")
        
        name_part = raw_input.split(";")[0].strip()
        name_part = name_part.title() 
        print("Họ tên sau khi chuẩn hóa:", name_part)
        
        # Tính tuổi
        birth_year = int(raw_input.split(";")[1].strip())
        current_year = 2026
        age = current_year - birth_year
        print("Tuổi của người đó:", age)
        
    elif choice == 3:
        print("3. Tạo mã ID và Email")
        str_name = raw_input.split(";")[0].strip().lower()  
        str_year = raw_input.split(";")[1].strip()    
        
        words = str_name.split()
        
        ho = words[0]        
        ten_dem = words[1]     
        ten_chinh = words[-1]  
        
        email = ho[0] + ten_dem[0] + ten_chinh + "@company.com"
        code_id = ten_chinh.upper() + str_year[-2:]
        
        print("="*30)
        print(f"{'THỂ THÀNH VIÊN MỚI':^30}")
        print("="*30)
        print("Họ và tên :", str_name.title())
        print("Mã ID     :", code_id)
        print("Email     :", email)
        print("="*30)
        
    elif choice == 4:
        print("Thoát chương trình")
        break
    else:
        print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")