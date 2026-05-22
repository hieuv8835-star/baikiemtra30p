tong_hang_loi = 0

while True:
    so_luong = int(input("Nhập số lượng hàng lỗi của quầy (nhập -1 để kết thúc): "))

    if so_luong == -1:
        break
    tong_hang_loi += so_luong
print("Tổng số hàng lỗi thu hồi trong ngày là:", tong_hang_loi)