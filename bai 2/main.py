"""Chương trình menu dòng lệnh lộ trình tài xế Ahamove. Chạy: python main.py"""
from lo_trinh import make_route, insert_stop, remove_stop, reverse_route, rotate_route


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
    print("1. Xem lộ trình")
    print("2. Chèn điểm dừng")
    print("3. Xóa điểm dừng")
    print("4. Sắp lại lộ trình")
    print("5. Thoát")


def read_pos(prompt):
    """Đọc và kiểm tra số nguyên."""
    try:
        return int(input(prompt))
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên") from None


def main():
    """Vòng lặp menu, xử lý dữ liệu sai mà không dừng chương trình."""
    route = make_route()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                if not route:
                    print("Lộ trình rỗng.")
                else:
                    print(" -> ".join(f"{i}. {name}" for i, name in enumerate(route, 1)))
            elif choice == "2":
                pos = read_pos("Vị trí chèn: ")
                name = input("Tên điểm dừng: ")
                shifts = insert_stop(route, pos, name)
                print(f"Đã chèn vào vị trí {pos} (dịch {shifts} điểm).")
            elif choice == "3":
                pos = read_pos("Vị trí xóa: ")
                name, shifts = remove_stop(route, pos)
                print(f"Đã xóa {name} (dịch {shifts} điểm).")
            elif choice == "4":
                print("1. Đảo ngược  2. Bắt đầu từ điểm thứ k")
                action = input("Chọn thao tác: ").strip()
                if action == "1":
                    swaps = reverse_route(route)
                    print(f"Đã đảo ngược ({swaps} lần đổi chỗ).")
                elif action == "2":
                    k = read_pos("Bắt đầu từ điểm thứ: ")
                    swaps = rotate_route(route, k)
                    print(f"Đã xoay ({swaps} lần đổi chỗ).")
                else:
                    print("Lựa chọn không hợp lệ.")
            elif choice == "5":
                print("Chúc tài xế giao hàng thuận lợi!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            break


if __name__ == "__main__":
    main()
