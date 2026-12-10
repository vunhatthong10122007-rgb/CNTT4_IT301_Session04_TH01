"""Chương trình menu dòng lệnh thẻ thành viên Highlands Coffee. Chạy: python main.py"""
from tich_diem import make_bills, money, total_points, count_big, largest, add_bill, tier


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def print_bills(bills, i=1): 
    """In từng hóa đơn có số thứ tự bằng đệ quy."""
    match bills:
        case [first, *rest]:
            print(f"{i}. {money(first)}")
            print_bills(rest, i + 1)


def show_history(bills):
    """Chức năng 1: mỗi hóa đơn một dòng có số thứ tự, rồi "Điểm: <p> - Hạng: <hạng>"; rỗng in "Chưa có hóa đơn nào."."""
    match bills:
        case []:
            print("Chưa có hóa đơn nào.")
        case _:
            print_bills(bills)
            p = total_points(bills)
            print(f"Điểm: {p} - Hạng: {tier(p)}")


def count_menu(bills):
    """Chức năng 3: hỏi ngưỡng (số nguyên dương), in "Có <k> hóa đơn từ <ngưỡng> trở lên."."""
    try:
        threshold = int(input("Nhập ngưỡng: "))
    except ValueError:
        print("Lỗi: Ngưỡng phải là số nguyên dương")
        return
    match threshold > 0:
        case True:
            k = count_big(bills, threshold)
            print(f"Có {k} hóa đơn từ {money(threshold)} trở lên.")
        case False:
            print("Lỗi: Ngưỡng phải là số nguyên dương")


def menu_loop(bills):
    """Đệ quy lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và gọi lại."""
    show_menu()
    choice = input("Chọn chức năng (1-5): ").strip()
    match choice:
        case "1":
            show_history(bills)
        case "2":
            try:
                amount = add_bill(bills, input("Nhập số tiền: "))
                print(f"Đã thêm hóa đơn {money(amount)}. Điểm mới: {total_points(bills)}.")
            except ValueError as e:
                print(f"Lỗi: {e}")
        case "3":
            count_menu(bills)
        case "4":
            top = largest(bills)
            match top:
                case None:
                    print("Chưa có hóa đơn nào.")
                case _:
                    print(f"Hóa đơn lớn nhất: {money(top)}")
        case "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            return
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
    menu_loop(bills)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    menu_loop(make_bills())


if __name__ == "__main__":
    main()
