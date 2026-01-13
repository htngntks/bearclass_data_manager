import os

FILENAME = 'DiemSinhVien.txt'

# --- HÀM HỖ TRỢ: IN BẢNG DỮ LIỆU (Dùng chung cho cả Hiển thị và Tìm kiếm) ---
def in_bang_ket_qua(danh_sach_lines):
    # Nếu danh sách rỗng (không tìm thấy hoặc file trống)
    if not danh_sach_lines:
        print("\n(Không có dữ liệu hiển thị)")
        return

    # 1. Cấu hình độ rộng cột
    w_ma = 12       
    w_ten = 25      
    w_ngay = 12     
    w_d = 8         

    # 2. Định nghĩa khung kẻ bảng (Nét liền)
    top_line    = f"┌{'─'*w_ma}┬{'─'*w_ten}┬{'─'*w_ngay}┬{'─'*w_d}┬{'─'*w_d}┬{'─'*w_d}┬{'─'*w_d}┐"
    mid_line    = f"├{'─'*w_ma}┼{'─'*w_ten}┼{'─'*w_ngay}┼{'─'*w_d}┼{'─'*w_d}┼{'─'*w_d}┼{'─'*w_d}┤"
    bottom_line = f"└{'─'*w_ma}┴{'─'*w_ten}┴{'─'*w_ngay}┴{'─'*w_d}┴{'─'*w_d}┴{'─'*w_d}┴{'─'*w_d}┘"

    # 3. In tiêu đề bảng
    print(top_line)
    print(f"│{'Mã SV':^{w_ma}}│{'Họ và tên':^{w_ten}}│{'Ngày sinh':^{w_ngay}}│{'Đ.TP':^{w_d}}│{'Đ.GK':^{w_d}}│{'Đ.CK':^{w_d}}│{'Đ.TK':^{w_d}}│")
    print(mid_line)

    # 4. In nội dung
    count = 0
    for line in danh_sach_lines:
        data = line.strip().split('\t')
        if len(data) == 7:
            ma, ten, ngay, tp, gk, ck, tk = data
            
            # Cắt tên nếu quá dài
            if len(ten) > w_ten - 2:
                ten = ten[:w_ten-5] + "..."
            
            # In dòng dữ liệu
            print(f"│ {ma:<{w_ma-2}} │ {ten:<{w_ten-2}} │ {ngay:^{w_ngay-2}} │ {tp:>{w_d-2}} │ {gk:>{w_d-2}} │ {ck:>{w_d-2}} │ {tk:>{w_d-2}} │")
            count += 1
            
    # 5. Đóng bảng
    print(bottom_line)
    print(f"(Tổng số: {count} kết quả)")

# --- HÀM 1: HIỂN THỊ DANH SÁCH ---
def hien_thi_danh_sach():
    if not os.path.exists(FILENAME):
        print("\n(Chưa có file dữ liệu)")
        return

    f = open(FILENAME, 'r', encoding='utf-8')
    lines = f.readlines()
    f.close()

    if not lines:
        print("\n(Danh sách trống)")
        return

    print("\n" + "DANH SÁCH SINH VIÊN".center(96))
    # Gọi hàm hỗ trợ in bảng ở trên
    in_bang_ket_qua(lines)

# --- HÀM 2: THÊM SINH VIÊN ---
def them_sinh_vien():
    f = open(FILENAME, 'a', encoding='utf-8')
    print("\n>>> CHỨC NĂNG THÊM SINH VIÊN")
    print("(Nhập Mã SV trống và nhấn Enter để quay về Menu chính)")
    
    while True:
        maSV = input("\nMã sinh viên: ")
        if maSV == "":
            break
        
        hoTen = input("Họ và tên: ")
        ngaySinh = input("Ngày sinh: ")
        
        try:
            diemTP = float(input("Điểm thành phần (HS 1): "))
            diemGK = float(input("Điểm giữa kì   (HS 3): "))
            diemCK = float(input("Điểm cuối kì   (HS 6): "))
            
            tongKet = (diemTP * 1 + diemGK * 3 + diemCK * 6) / 10
            tongKet = round(tongKet, 2)
            
            thongTinSV = [maSV, hoTen, ngaySinh, str(diemTP), str(diemGK), str(diemCK), str(tongKet)]
            line = '\t'.join(thongTinSV) + '\n'
            f.write(line)
            print("-> Đã thêm thành công!")
        except ValueError:
            print("LỖI: Điểm phải là số! Mời nhập lại sinh viên này.")
            
    f.close()

# --- HÀM 3: XÓA SINH VIÊN ---
def xoa_sinh_vien():
    print("\n>>> CHỨC NĂNG XÓA SINH VIÊN")
    ma_can_xoa = input("Nhập Mã SV muốn xóa: ")
    
    if not os.path.exists(FILENAME):
        print("Chưa có dữ liệu để xóa.")
        return

    f = open(FILENAME, 'r', encoding='utf-8')
    lines = f.readlines()
    f.close()
    
    new_lines = []
    da_xoa = False
    
    for line in lines:
        data = line.strip().split('\t')
        if len(data) > 0 and data[0] == ma_can_xoa:
            da_xoa = True
        else:
            new_lines.append(line)
            
    if da_xoa:
        f = open(FILENAME, 'w', encoding='utf-8')
        for line in new_lines:
            f.write(line)
        f.close()
        print(f"-> Đã xóa thành công sinh viên mã: {ma_can_xoa}")
    else:
        print(f"-> Không tìm thấy mã sinh viên: {ma_can_xoa}")

# --- HÀM 4: TÌM KIẾM SINH VIÊN ---
def tim_kiem_sinh_vien(loai_tim_kiem):
    # loai_tim_kiem: 'ten' hoặc 'ma'
    if not os.path.exists(FILENAME):
        print("\n(Chưa có file dữ liệu để tìm)")
        return

    keyword = input("Nhập từ khóa cần tìm: ").strip().lower()
    
    f = open(FILENAME, 'r', encoding='utf-8')
    lines = f.readlines()
    f.close()

    ket_qua = []
    
    for line in lines:
        data = line.strip().split('\t')
        if len(data) == 7:
            ma_sv = data[0].lower()
            ten_sv = data[1].lower()
            
            # Logic tìm kiếm
            if loai_tim_kiem == 'ten':
                # Tìm theo tên (chứa từ khóa)
                if keyword in ten_sv:
                    ket_qua.append(line)
            elif loai_tim_kiem == 'ma':
                # Tìm theo mã (chứa từ khóa)
                if keyword in ma_sv:
                    ket_qua.append(line)
    
    print("\n" + f"KẾT QUẢ TÌM KIẾM ({'THEO TÊN' if loai_tim_kiem == 'ten' else 'THEO MÃ'})".center(96))
    # Gọi hàm vẽ bảng để hiển thị kết quả tìm được
    in_bang_ket_qua(ket_qua)

# --- CHƯƠNG TRÌNH CHÍNH (MENU) ---
while True:
    print("\n" + "*"*40)
    print("      QUẢN LÝ ĐIỂM SINH VIÊN")
    print("*"*40)
    print("1. Thêm sinh viên")
    print("2. Xoá sinh viên")
    print("3. Hiển thị danh sách")
    print("4. Tìm kiếm sinh viên")
    print("   4.1. Tìm theo tên")
    print("   4.2. Tìm theo mã sinh viên")
    print("5. Thoát chương trình")
    print("*"*40)
    
    choice = input("Mời bạn chọn chức năng: ")
    
    if choice == '1':
        them_sinh_vien()
    elif choice == '2':
        xoa_sinh_vien()
    elif choice == '3':
        hien_thi_danh_sach()
    elif choice == '4.1':
        tim_kiem_sinh_vien('ten')
    elif choice == '4.2':
        tim_kiem_sinh_vien('ma')
    elif choice == '4':
        sub_choice = input("   > Chọn (1)Theo tên hay (2)Theo mã sinh viên? ")
        if sub_choice == '1':
            tim_kiem_sinh_vien('ten')
        elif sub_choice == '2':
            tim_kiem_sinh_vien('ma')
    elif choice == '5':
        print("Đã thoát chương trình. Hẹn gặp lại!")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập chính xác (vd: 4.1)")