# Chương trình trò chơi: Đoán số may mắn

MA_SO_BI_AN = 79
SO_LUOT_TOI_DA = 5
so_luot_da_choi = 0

print("--- CHÀO MỪNG BẠN ĐẾN VỚI TRÒ CHƠI ĐOÁN SỐ MAY MẮN ---")

while so_luot_da_choi < SO_LUOT_TOI_DA:
    du_doan = int(input(f"Lần đoán {so_luot_da_choi + 1}: Hãy nhập con số dự đoán của bạn: "))
    so_luot_da_choi += 1
    
    if du_doan == MA_SO_BI_AN:
        print("Chúc mừng! Bạn đã đoán chính xác mã số và nhận được phần quà đặc biệt!")
        break # Dừng trò chơi ngay khi đoán đúng
    elif du_doan < MA_SO_BI_AN:
        print("Số bạn vừa nhập NHỎ HƠN mã số may mắn.")
    else:
        print("Số bạn vừa nhập LỚN HƠN mã số may mắn.")
        
    # Thông báo lượt còn lại
    if so_luot_da_choi < SO_LUOT_TOI_DA:
        print(f"Bạn còn {SO_LUOT_TOI_DA - so_luot_da_choi} lượt nữa.")

# Kết thúc trò chơi
if so_luot_da_choi == SO_LUOT_TOI_DA and du_doan != MA_SO_BI_AN:
    print("Rất tiếc, bạn đã hết lượt đoán. Chúc bạn may mắn lần sau!")