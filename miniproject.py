# Câu 1:
price = float(input("Nhập giá sản phẩm: "))
quantity = int(input("Nhập số lượng mua: "))
total_spend = price * quantity

if total_spend >= 1000000:
    total_monney = total_spend * 0.9
else:
    total_monney = total_spend

print(f"Số tiền cuối cùng khách phải thanh toán là: {total_monney}")


# Câu 2:
count = 0

while count < 3:
    input_password = input("Nhập mật khẩu: ")
    if input_password == "123456":
        print("Đăng nhập thành công!")
        break
    else: 
        count += 1
        print("Mật khẩu sai, vui lòng nhập lại!")

        if count == 3:
            print("Tại khoản đã bị khóa!")


# Câu 3:
total_product = 0
container_number = 0

while True:
    input_product = int(input("Nhập số lượng sản phẩm: "))
    if input_product == 0:
        print(f"Tổng số thùng hàng hợp lệ đã đếm: {container_number}")
        print(f"Tổng số sản phẩm hợp lệ đã đếm: {total_product}")
        break
    elif input_product < 0:
        print("Số lượng không hợp lệ, bỏ qua thùng này!")
    else:
        total_product += input_product
        container_number += 1
        print("Thêm số lượng thùng hàng và sản phẩm thành công")