"""Nghiệp vụ lộ trình giao hàng trong ngày của một tài xế Ahamove."""

SAMPLE = ["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]


def make_route():
    """Có sẵn. Trả về bản sao lộ trình mẫu."""
    return SAMPLE[:]


def check_name(name):
    """Có sẵn. Tên điểm dừng đã bỏ khoảng trắng hai đầu; rỗng hoặc dài quá 40 ký tự báo ValueError."""
    name = name.strip()
    if not name or len(name) > 40:
        raise ValueError("Tên điểm dừng phải có từ 1 đến 40 ký tự")
    return name


def insert_stop(route, pos, name):
    """Chèn điểm dừng và trả về số điểm dịch."""
    n = len(route)
    if not 1 <= pos <= n + 1:
        raise ValueError(f"Vị trí phải từ 1 đến {n + 1}")
    name = check_name(name)
    index = pos - 1
    route.append(None)
    shifts = 0
    # Dịch từ phải sang trái để không ghi đè dữ liệu chưa đọc.
    for i in range(n, index, -1):
        route[i] = route[i - 1]
        shifts += 1
    route[index] = name
    return shifts


def remove_stop(route, pos):
    """Xóa điểm dừng và trả về tên cùng số điểm dịch."""
    n = len(route)
    if not 1 <= pos <= n:
        raise ValueError(f"Vị trí phải từ 1 đến {n}")
    index = pos - 1
    removed = route[index]
    shifts = 0
    # Dịch từ trái sang phải rồi bỏ ô cuối.
    for i in range(index, n - 1):
        route[i] = route[i + 1]
        shifts += 1
    route.pop()
    return removed, shifts


def reverse_range(route, i, j):
    """Đảo đoạn từ i đến j (gồm hai đầu), trả số lần đổi chỗ."""
    swaps = 0
    while i < j:
        route[i], route[j] = route[j], route[i]
        swaps += 1
        i += 1
        j -= 1
    return swaps


def reverse_route(route):
    """Đảo cả lộ trình tại chỗ."""
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    """Xoay bằng ba lần đảo đoạn, trả tổng số lần đổi chỗ."""
    n = len(route)
    if not 1 <= k <= n:
        raise ValueError(f"Vị trí phải từ 1 đến {n}")
    if k == 1:
        return 0
    index = k - 1
    swaps = reverse_range(route, 0, index - 1)
    swaps += reverse_range(route, index, n - 1)
    swaps += reverse_route(route)
    return swaps
