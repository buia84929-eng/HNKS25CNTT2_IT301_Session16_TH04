"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""
import re

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    text = text.strip().upper()

    if not re.fullmatch(r"([1-9]|[1-3][0-9]|40)[A-F]", text):
        raise ValueError(
            "Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F"
        )

    return int(text[:-1]), text[-1]


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    name = name.strip().casefold()

    for i, group in enumerate(GROUPS):
        if name == group.casefold():
            return i

    raise ValueError(
        "Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường"
    )


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    ticket = ticket.strip().upper()

    # Kiểm tra mã vé
    if not re.fullmatch(r"VJ[0-9]{4}", ticket):
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    # Kiểm tra trùng mã vé
    for passenger in passengers:
        if passenger[0] == ticket:
            raise ValueError(f"Hành khách đã check-in: {ticket}")

    # Chuẩn hóa nhóm và ghế
    group = GROUPS[group_rank(group)]
    row, letter = parse_seat(seat)
    seat = f"{row}{letter}"

    # Kiểm tra trùng ghế
    for passenger in passengers:
        if passenger[2] == seat:
            raise ValueError(f"Ghế {seat} đã có người")

    passengers.append([ticket, group, seat])

    return ticket


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    result = passengers.copy()

    # Tạo khóa so sánh theo ba tiêu chí
    def key(passenger):
        row, letter = parse_seat(passenger[2])
        return group_rank(passenger[1]), -row, letter

    # Insertion sort trên bản sao
    for i in range(1, len(result)):
        current = result[i]
        current_key = key(current)
        j = i - 1

        while j >= 0 and key(result[j]) > current_key:
            result[j + 1] = result[j]
            j -= 1

        result[j + 1] = current

    return result


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    n = len(passengers)

    # Kiểm tra số khách cần mời
    try:
        k = int(k_text)
    except (ValueError, TypeError):
        raise ValueError(f"Số khách phải từ 1 đến {n}")

    if k < 1 or k > n:
        raise ValueError(f"Số khách phải từ 1 đến {n}")

    # Lấy k khách đầu theo thứ tự ưu tiên
    selected = boarding_order(passengers)[:k]

    # Xóa khách đã được mời
    for passenger in selected:
        passengers.remove(passenger)

    return [passenger[0] for passenger in selected]