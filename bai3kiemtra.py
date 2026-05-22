ton_kho = 100

while True:
    try:
        so_luong = int(input("Nhập số lượng muốn xuất: "))

        if so_luong < 0:
            print("Không được nhập số âm, vui lòng nhập lại!")
            continue

        if so_luong > ton_kho:
            print("Kho không đủ hàng, vui lòng nhập lại!")
            continue

        ton_kho -= so_luong
        print("=> Xuất kho thành công!")
        print("Tồn kho còn lại:", ton_kho)
        break

    except ValueError:
        print("Vui lòng nhập số nguyên hợp lệ!")