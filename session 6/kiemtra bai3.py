ton_kho = 100

while True:
    so_luong_muon_xuat = int(input("Nhập số lượng muốn xuất: "))

    if so_luong_muon_xuat < 0:
        print("Không được nhập số âm, vui lòng nhập lại!")

    elif so_luong_muon_xuat > ton_kho:
        print("Kho không đủ hàng, vui lòng nhập lại!")
    else:
        ton_kho -= so_luong_muon_xuat
        print("=> Xuất kho thành công!")
        print("Tồn kho còn lại:", ton_kho)

        break