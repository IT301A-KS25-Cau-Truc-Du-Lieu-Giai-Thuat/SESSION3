
import timeit


def make_vouchers():
    """Tạo lô voucher mẫu gồm 7 voucher."""
    return [
        ["LZ8K2Q1A", 50],
        ["LZ3M9P0B", 20],
        ["LZ8K2Q1A", 50],
        ["LZ3M9P0B", 20],
        ["LZ4A5B6C", 100],
        ["LZ7D8E9F", 10],
        ["LZ8K2Q1A", 50]
    ]


def make_big_vouchers(n):
    """Tạo dữ liệu lớn để kiểm tra hiệu năng."""
    vouchers = []
    duplicate_count = min(2000, n // 2)

    for i in range(duplicate_count):
        code = f"LZ{i:06d}"
        vouchers.append([code, 10])
        vouchers.append([code, 10])

    for i in range(duplicate_count, duplicate_count + n - duplicate_count * 2):
        code = f"LZ{i:06d}"
        vouchers.append([code, 10])

    return vouchers


def total_value(vouchers):
    """Tính tổng giá trị voucher."""
    total = 0

    for voucher in vouchers:
        total += voucher[1]

    return total


def issue(vouchers, code, value):
    """Phát voucher mới, cho phép mã trùng."""
    code = code.strip().upper()

    if len(code) != 8 or not code.startswith("LZ") or not code.isalnum() or not code.isascii():
        raise ValueError("Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ")

    try:
        value = int(value)
    except (ValueError, TypeError):
        raise ValueError("Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)")

    if value not in [10, 20, 50, 100]:
        raise ValueError("Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)")

    new_voucher = [code, value]
    vouchers.append(new_voucher)

    return new_voucher


def find_duplicates_v1(vouchers):
    """Giải pháp 1: Đếm bằng hai vòng lặp."""
    result = []

    for i in range(len(vouchers)):
        code = vouchers[i][0]

        is_found = False
        for j in range(i):
            if vouchers[j][0] == code:
                is_found = True
                break

        if is_found:
            continue

        count = 0
        for j in range(len(vouchers)):
            if vouchers[j][0] == code:
                count += 1

        if count > 1:
            result.append((code, count))

    result.sort()
    return result


def find_duplicates_v2(vouchers):
    """Giải pháp 2: Sắp xếp bản sao rồi đếm các mã liền kề."""
    sorted_vouchers = sorted(vouchers, key=lambda voucher: voucher[0])
    result = []

    i = 0
    while i < len(sorted_vouchers):
        code = sorted_vouchers[i][0]
        count = 1
        j = i + 1

        while j < len(sorted_vouchers) and sorted_vouchers[j][0] == code:
            count += 1
            j += 1

        if count > 1:
            result.append((code, count))

        i = j

    return result


def benchmark(sizes):
    """Đo thời gian chạy hai giải pháp, đơn vị mili giây."""
    rows = []

    for n in sizes:
        vouchers = make_big_vouchers(n)

        time_v1 = timeit.timeit(
            lambda: find_duplicates_v1(vouchers),
            number=1
        ) * 1000

        time_v2 = timeit.timeit(
            lambda: find_duplicates_v2(vouchers),
            number=1
        ) * 1000

        rows.append((n, time_v1, time_v2))

    return rows
