
from quet_the import (
    make_logs,
    to_text,
    latest,
    add_swipe,
    count_card,
    busiest_hour,
    benchmark
)


def show_menu():
    print("\n===== VIETTEL TOWER - NHẬT KÝ QUẸT THẺ =====")
    print("1. Xem các lượt quẹt gần nhất")
    print("2. Ghi lượt quẹt mới")
    print("3. Tra cứu")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def show_latest(logs):
    try:
        k = int(input("Số lượt cần xem: "))

        if k <= 0:
            raise ValueError

        results = latest(logs, k)

        for index, log in enumerate(results, start=1):
            print(f"{index}. {to_text(log[1])} | {log[0]}")

    except ValueError:
        print("Lỗi: Số lượt phải là số nguyên dương")


def add_new_swipe(logs):
    card = input("Mã thẻ: ")
    time_text = input("Giờ quẹt (HH:MM): ")

    try:
        new_log = add_swipe(logs, card, time_text)

        print(
            f"Đã ghi lượt {new_log[0]} lúc "
            f"{to_text(new_log[1])}. Tổng {len(logs)} lượt."
        )

    except ValueError as error:
        print(f"Lỗi: {error}")


def search_logs(logs):
    print("1. Số lượt của một thẻ  2. Giờ đông nhất")
    choice = input("Chọn tra cứu: ").strip()

    if choice == "1":
        card = input("Mã thẻ: ").strip()
        total = count_card(logs, card)
        print(f"Thẻ {card.upper()} quẹt {total} lượt.")

    elif choice == "2":
        hour, total = busiest_hour(logs)

        if hour is None:
            print("Nhật ký chưa có lượt quẹt.")
        else:
            print(
                f"Giờ đông nhất: {hour:02d}:00-"
                f"{hour:02d}:59 với {total} lượt."
            )

    else:
        print("Lựa chọn không hợp lệ.")


def show_benchmark():
    print("n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)")

    rows = benchmark([20000, 40000, 80000])

    previous_count = None
    previous_hour = None

    for n, count_ms, hour_ms in rows:
        if previous_count is None:
            print(f"{n} | {count_ms:.2f} | {hour_ms:.2f}")
        else:
            count_ratio = count_ms / previous_count
            hour_ratio = hour_ms / previous_hour

            print(
                f"{n} | {count_ms:.2f} (x{count_ratio:.1f}) | "
                f"{hour_ms:.2f} (x{hour_ratio:.1f})"
            )

        previous_count = count_ms
        previous_hour = hour_ms


def main():
    logs = make_logs()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_latest(logs)

        elif choice == "2":
            add_new_swipe(logs)

        elif choice == "3":
            search_logs(logs)

        elif choice == "4":
            show_benchmark()

        elif choice == "5":
            print("Đã lưu nhật ký. Tạm biệt!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
