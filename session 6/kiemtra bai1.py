quantity = int(input(" Nhập số lượng tồn kho: "))

if quantity >= 50 :
    print("Hàng đầy kho ")
elif quantity >= 10 and quantity <50:
    print("Mức an toàn") 
else:
    print("Sắp hết hàng, cần báo cáo nhập thêm")


