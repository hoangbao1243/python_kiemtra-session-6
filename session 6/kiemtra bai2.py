tong_so_hang_loi = 0

while True:
    so_loi = int(input("Nhập số lượng hàng lỗi (-1 nếu muốn kết thúc): "))

    if so_loi == -1:
        break

    tong_so_hang_loi += so_loi

print("Tổng số hàng lỗi thu hồi trong ngày là:", tong_so_hang_loi)