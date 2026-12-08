"""Chương trình menu dòng lệnh quầy thuốc Long Châu. Chạy: python main.py"""
from quay_thuoc import make_shelf, receive, sell


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== NHÀ THUỐC LONG CHÂU - QUẦY THUỐC =====")
    print("1. Xem quầy thuốc")
    print("2. Nhập thuốc")
    print("3. Tra cứu thuốc")
    print("4. Bán thuốc")
    print("5. Thoát")


def show_shelf(shelf):
    """Chức năng 1: mỗi thuốc một dòng "<i>. <mã> | <tên> | <số hộp> hộp", rồi "Đang lưu <size>/<capacity> ô, đã chép <copies> lần"."""
    drug_list = shelf.items()
    index = 0
    while index < len(drug_list):
        drug = drug_list[index]
        print(f"{index + 1}. {drug[0]} | {drug[1]} | {drug[2]} hộp")
        index += 1
    print(f"Đang lưu {shelf.size()}/{shelf.capacity()} ô, đã chép {shelf.copies} lần")


def handle_receive(shelf):
    """Thực hiện chức năng 2: nhập thuốc mới hoặc cộng dồn số hộp thuốc đã có."""
    code = input("Mã thuốc: ")
    name = input("Tên thuốc: ")
    qty_text = input("Số hộp: ")
    status, drug = receive(shelf, code, name, qty_text)
    if status == "thêm":
        print(f"Đã thêm mới {drug[0]}: còn {drug[2]} hộp.")
    else:
        print(f"Đã cộng thêm {drug[0]}: còn {drug[2]} hộp.")


def handle_lookup(shelf):
    """Thực hiện chức năng 3: tra cứu thuốc theo mã và in số lần so sánh."""
    code = input("Mã thuốc: ")
    shelf.checks = 0
    found_index = shelf.find(code)
    checks_count = shelf.checks
    if found_index is not None:
        drug = shelf.get(found_index)
        print(f"Vị trí {found_index + 1}: {drug[1]}, còn {drug[2]} hộp (so sánh {checks_count} mã).")
    else:
        print(f"Không có thuốc này (so sánh {checks_count} mã).")


def handle_sell(shelf):
    """Thực hiện chức năng 4: bán thuốc và cập nhật số hộp còn lại."""
    code = input("Mã thuốc: ")
    qty_text = input("Số hộp: ")
    drug = sell(shelf, code, qty_text)
    print(f"Đã bán {drug[0]}: còn {drug[2]} hộp.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    shelf = make_shelf()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            show_shelf(shelf)
        elif choice == "2":
            try:
                handle_receive(shelf)
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            handle_lookup(shelf)
        elif choice == "4":
            try:
                handle_sell(shelf)
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            print("Đã đóng quầy. Chúc sức khỏe!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()