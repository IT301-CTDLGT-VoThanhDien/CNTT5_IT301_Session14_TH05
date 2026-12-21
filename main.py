"""Chương trình menu dòng lệnh kiểm tra tài khoản cảnh báo VietinBank. Chạy: python main.py"""
from danh_sach_den import make_blacklist, build_index, check_transfer, add_to_blacklist, screen_batch, bench

SIZES = (10000, 20000, 40000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETINBANK - CẢNH BÁO TÀI KHOẢN =====")
    print("1. Kiểm tra giao dịch")
    print("2. Thêm tài khoản cảnh báo")
    print("3. Kiểm tra một lô tài khoản")
    print("4. Đo tra cứu list và set")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    index = build_index(make_blacklist())
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                account_text = input("Tài khoản nhận: ")
                amount_text = input("Số tiền: ")
                print(check_transfer(index, account_text, amount_text))
            elif choice == "2":
                account_text = input("Tài khoản cảnh báo: ")
                account = add_to_blacklist(index, account_text)
                print(f"Đã thêm {account}. Danh sách có {len(index)} tài khoản.")
            elif choice == "3":
                batch_text = input("Các tài khoản (cách nhau dấu phẩy): ")
                blocked, total, accounts = screen_batch(index, batch_text)
                print(f"Chặn {blocked}/{total}: {', '.join(accounts)}")
            elif choice == "4":
                print("n | list (ms) | set (ms)")
                for size, list_ms, set_ms in bench(SIZES):
                    print(f"{size} | {list_ms:.2f} | {set_ms:.2f}")
            elif choice == "5":
                print("Đã đóng công cụ kiểm tra. Tạm biệt!")
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except (EOFError, KeyboardInterrupt):
            # Kết thúc nhẹ nhàng khi hết dữ liệu nhập hoặc người dùng nhấn Ctrl+C.
            print("\nĐã đóng công cụ kiểm tra. Tạm biệt!")
            return


if __name__ == "__main__":
    main()
