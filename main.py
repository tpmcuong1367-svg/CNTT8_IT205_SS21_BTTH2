from pos_logic import DRINK_MENU, add_to_order, calculate_total
import logging

def main():
    current_order = []
    
    while True:
        print("\n========== HIGHLANDS MINI POS ==========")
        print("1. Xem thực đơn")
        print("2. Thêm món vào giỏ")
        print("3. Xem giỏ hàng & Tính tổng tiền")
        print("4. Thanh toán & Xóa giỏ hàng")
        print("5. Thoát ca làm việc")
        choice = input("Chọn chức năng (1-5): ")

        if choice == "1":
            print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")
            for code, info in DRINK_MENU.items():
                print(f"[{code}] - {info['name']} - {info['price']:,} VNĐ")

        elif choice == "2":
            print("\n--- THÊM MÓN VÀO GIỎ ---")
            code = input("Nhập mã đồ uống: ")
            qty = input("Nhập số lượng: ")
            try:
                add_to_order(code, qty, current_order)
                print(f"Đã thêm vào giỏ hàng.")
            except Exception as e:
                print(e)

        elif choice == "3":
            if not current_order:
                print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
            else:
                print("\n--- GIỎ HÀNG HIỆN TẠI ---")
                print("Mã SP | Tên đồ uống | Đơn giá | Số lượng | Thành tiền")
                for item in current_order:
                    print(f"{item['code']} | {item['name']} | {item['price']:,} | {item['quantity']} | {item['price'] * item['quantity']:,} VNĐ")
                print(f"Tổng tiền cần thanh toán: {calculate_total(current_order):,} VNĐ")

        elif choice == "4":
            if not current_order:
                print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
            else:
                total = calculate_total(current_order)
                confirm = input(f"Xác nhận thanh toán {total:,} VNĐ? (y/n): ")
                if confirm.lower() == 'y':
                    print("Thanh toán thành công.")
                    logging.info("Checkout successful")
                    current_order.clear()
                else:
                    print("Đã hủy thao tác thanh toán.")

        elif choice == "5":
            logging.info("Cashier logged out. System shutdown.")
            print("Đã thoát ca làm việc. Hẹn gặp lại!")
            break
main()