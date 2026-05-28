for employee_number in range(1, 4):
    working_days = int(input("Nhập số ngày công trong tháng: "))
    # sau khi phát hiện điều kiện đặc biệt
    if working_days == 0:
        #chương trình chỉ print chứ không điều hướng luồng xử lý
        # sau khi block kết thúc, chương trình vẫn chạy tiếp bên dưới
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
        # chuyển ngay sang nhân viên tiếp theo
        continue
    bonus_amount = working_days * 200000
    print("Đã gửi Email: Chúc mừng nhận được", bonus_amount, "VNĐ tiền thưởng!")