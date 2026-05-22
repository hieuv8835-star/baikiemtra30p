so_luong = int(input("Nhập số lượng tồn kho của mặt hàng: "))

if so_luong >= 50:
    print("Tình trạng: Hàng đầy kho")
elif 10 <= so_luong < 50:
    print("Tình trạng: Mức an toàn")
else:
    print("Tình trạng: Sắp hết hàng, cần báo cáo nhập thêm")


