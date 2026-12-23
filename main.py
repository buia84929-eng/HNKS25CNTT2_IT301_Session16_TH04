"""Chương trình menu dòng lệnh thứ tự lên máy bay Vietjet Air. Chạy: python main.py"""
from len_may_bay import make_passengers, check_in, boarding_order, board


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETJET AIR - THỨ TỰ LÊN MÁY BAY =====")
    print("1. Xem thứ tự lên máy bay")
    print("2. Check-in hành khách")
    print("3. Mời khách lên máy bay")
    print("4. Thoát")


def main():
    """Vòng lặp menu; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    passengers = make_passengers()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        try:
            if choice == "1":
                # Xem thứ tự lên máy bay
                result = boarding_order(passengers)

                if not result:
                    print("Không còn khách chờ")
                else:
                    for i, passenger in enumerate(result, 1):
                        ticket, group, seat = passenger
                        print(f"{i}. {ticket} | {group} | ghế {seat}")

            elif choice == "2":
                # Check-in hành khách
                ticket = input("Mã vé: ")
                group = input("Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): ")
                seat = input("Ghế: ")

                ticket = check_in(passengers, ticket, group, seat)
                print(f"Đã check-in {ticket}")

            elif choice == "3":
                # Mời khách lên máy bay
                k_text = input("Số khách muốn mời: ")
                tickets = board(passengers, k_text)

                print("Mời lên máy bay: " + ", ".join(tickets))

            elif choice == "4":
                # Thoát chương trình
                print(f"Còn {len(passengers)} khách chờ. Tạm biệt!")
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()