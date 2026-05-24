quantity_laptop = 0
quantity_phone = 0
quantity_tablet = 0

while True:
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ")

    if choice == "1":
        print(f"Số lượng hiện tại của Laptop: {quantity_laptop} thiết bị ", end="")
        for i in range (1, quantity_laptop + 1):
            print("*", end="")
        print()
        print(f"Số lượng hiện tại của Phone: {quantity_phone} thiết bị ", end="")
        for i in range (1, quantity_phone + 1):
            print("*", end="")
        print()
        print(f"Số lượng hiện tại của Tablet: {quantity_tablet} thiết bị ", end="")
        for i in range (1, quantity_tablet + 1):
            print("*", end="")
        print()
    elif choice == "2":
        while True:
            print("Bạn muốn nhập loại hàng nào?")
            print("1. Laptop")
            print("2. Phone")
            print("3. Tablet")

            choose = input("Nhập lựa chọn của bạn: ")

            if choose == "1":
                quantity = int(input("Nhập số lượng cần thêm: "))

                if(quantity > 0):
                    quantity_laptop += quantity
                    print("Nhập kho thành công!!!")
                    break

                print("Số hàng không hợp lệ! Vui lòng nhập lại...")
            elif choose == "2":
                quantity = int(input("Nhập số lượng cần thêm: "))

                if(quantity > 0):
                    quantity_phone += quantity
                    print("Nhập kho thành công!!!")
                    break

                print("Số hàng không hợp lệ! Vui lòng nhập lại...")
            elif choose == "3":
                quantity = int(input("Nhập số lượng cần thêm: "))

                if(quantity > 0):
                    quantity_tablet += quantity
                    print("Nhập kho thành công!!!")
                    break

                print("Số hàng không hợp lệ! Vui lòng nhập lại...")
            else:
                print("Lựa chọn của bạn không hợp lệ! Vui lòng nhập lại")

    elif choice == "3":
        while True:
            print("Bạn muốn xuất loại hàng nào?")
            print("1. Laptop")
            print("2. Phone")
            print("3. Tablet")

            choose = input("Nhập vào lựa chọn của bạn: ")

            if choose == "1":
                quantity = int(input("Nhập số lượng cần xuất: "))

                if(quantity > 0 and quantity <= quantity_laptop):
                    quantity_laptop -= quantity
                    print("Xuất kho thành công!!!")
                    break
                elif quantity > quantity_laptop:
                    print("Lỗi!!! Số hàng xuất lớn hơn số hàng hiện có")
                else:    
                    print("Số hàng không hợp lệ! Vui lòng nhập lại...")
            elif choose == "2":
                quantity = int(input("Nhập số lượng cần xuất: "))

                if(quantity > 0 and quantity <= quantity_phone):
                    quantity_phone -= quantity
                    print("Xuất kho thành công!!!")
                    break
                elif quantity > quantity_phone:
                    print("Lỗi!!! Số hàng xuất lớn hơn số hàng hiện có")
                else:    
                    print("Số hàng không hợp lệ! Vui lòng nhập lại...")
            elif choose == "3":
                quantity = int(input("Nhập số lượng cần xuất: "))

                if(quantity > 0 and quantity <= quantity_tablet):
                    quantity_tablet -= quantity
                    print("Xuất kho thành công!!!")
                    break
                elif quantity > quantity_tablet:
                    print("Lỗi!!! Số hàng xuất lớn hơn số hàng hiện có")
                else:    
                    print("Số hàng không hợp lệ! Vui lòng nhập lại...")
            else:
                print("Lựa chọn không hợp lệ! Vui lòng nhập lại")
    elif choice == "4":
        if quantity_laptop < 10:
            print(f"[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {quantity_laptop} sản phẩm)")

        if quantity_phone < 10:
            print(f"[CẢNH BÁO] Mặt hàng Phone sắp hết (Chỉ còn {quantity_phone} sản phẩm)")

        if quantity_tablet < 10:
            print(f"[CẢNH BÁO] Mặt hàng Tablet sắp hết (Chỉ còn {quantity_tablet} sản phẩm)")
    elif choice == "5":
        print("Chương trình kết thúc!!!")
        break
    else:
        print("Lựa chọn không hợp lệ! Vui lòng nhập lại.")