
from voucher import (
    make_vouchers,
    issue,
    total_value,
    find_duplicates_v1,
    find_duplicates_v2,
    benchmark
)


def show_menu():
    print("\n========== QUẢN LÝ VOUCHER ==========")
    print("1. Xem lô voucher")
    print("2. Phát voucher")
    print("3. Kiểm tra mã trùng")
    print("4. Benchmark hai giải pháp")
    print("5. Thoát")


def show_vouchers(vouchers):
    if len(vouchers) == 0:
        print("Lô voucher đang trống")
        return

    for i in range(len(vouchers)):
        print(f"{i + 1}. {vouchers[i][0]} | {vouchers[i][1]}k")

    print(f"Tổng: {len(vouchers)} voucher, giá trị {total_value(vouchers)}k")


def show_latest(vouchers):
    try:
        k = int(input("Nhập số voucher cần xem: "))

        if k <= 0:
            raise ValueError

    except ValueError:
        print("Lỗi: Số voucher phải là số nguyên dương")
        return

    if len(vouchers) == 0:
        print("Lô voucher đang trống")
        return

    start = max(0, len(vouchers) - k)

    for i in range(len(vouchers) - 1, start - 1, -1):
        print(f"{vouchers[i][0]} | {vouchers[i][1]}k")


def show_duplicates(vouchers):
    print("\n1. Giải pháp 1")
    print("2. Giải pháp 2")

    choice = input("Chọn giải pháp: ")

    if choice == "1":
        duplicates = find_duplicates_v1(vouchers)
    elif choice == "2":
        duplicates = find_duplicates_v2(vouchers)
    else:
        print("Lựa chọn không hợp lệ.")
        return

    if len(duplicates) == 0:
        print("Không có mã trùng.")
        return

    output = []
    for code, count in duplicates:
        output.append(f"{code} ({count} lần)")

    print("Mã trùng: " + ", ".join(output))


def add_voucher(vouchers):
    code = input("Nhập mã voucher: ")
    value = input("Nhập giá trị voucher: ")

    try:
        new_voucher = issue(vouchers, code, value)
        print(
            f"Đã phát {new_voucher[0]} trị giá "
            f"{new_voucher[1]}k. Lô có {len(vouchers)} voucher."
        )
    except ValueError as error:
        print("Lỗi: " + str(error))


def run_benchmark():
    rows = benchmark((1000, 2000, 4000))

    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")

    for n, time_v1, time_v2 in rows:
        print(f"{n} | {time_v1:.2f} | {time_v2:.2f}")


def main():
    vouchers = make_vouchers()

    while True:
        show_menu()
        choice = input("Nhập lựa chọn: ")

        if choice == "1":
            print("\n1. Xem toàn bộ lô voucher")
            print("2. Xem k voucher mới nhất")

            sub_choice = input("Lựa chọn: ")

            if sub_choice == "1":
                show_vouchers(vouchers)
            elif sub_choice == "2":
                show_latest(vouchers)
            else:
                print("Lựa chọn không hợp lệ.")

        elif choice == "2":
            add_voucher(vouchers)

        elif choice == "3":
            show_duplicates(vouchers)

        elif choice == "4":
            run_benchmark()

        elif choice == "5":
            print("Đã khóa lô voucher. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
