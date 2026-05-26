order_list = ["GE001", "GE002", "GE003"]
choice = "0"
while True:
    choice = input('''===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Thêm đơn hàng mới
3. Xóa đơn hàng theo mã
4. Thoát chương trình
================================================
Nhập lựa chọn của bạn (1-4): ''')
    if choice == '1':
        print("Danh sách đơn hàng hiện tại:")
        for i in range(len(order_list)):
            print(f"{i+1}. {order_list[i]}")
    elif choice == '2':
        new_order_list = input("Nhập mã đơn hàng mới: ")
        new_order_list.strip().upper()

        order_list.append(new_order_list)
        print("Thêm đơn hàng Thành công!!!")
    elif choice == '3':
        delete_order = input("Nhập mã đơn hàng mới: ")
        delete_order = delete_order.strip().upper()
        if delete_order in order_list:
            order_list.remove(delete_order)
            print("Xóa đơn hàng thành công")
        else:
            print("Không tìm thấy mã đơn hàng cần xóa")
    elif choice == "4":
        print("Hệ thống ghi nhận du lieu hoàn tất. Tạm biệt!")
        break
    else:
        print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 4!")