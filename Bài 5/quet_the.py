
"""Nghiệp vụ nhật ký quẹt thẻ Viettel Tower."""
import timeit

SAMPLE_LOGS = [
    ["VT1024", 470], ["VT2048", 475], ["VT1024", 485], ["VT3001", 490],
    ["VT2048", 520], ["VT1024", 720], ["VT3001", 725], ["VT4096", 810],
]


def make_logs():
    return [log[:] for log in SAMPLE_LOGS]


def make_big_logs(n):
    return [[f"VT{1000 + k % 500}", k * 1440 // n] for k in range(n)]


def to_text(minute):
    return f"{minute // 60:02d}:{minute % 60:02d}"


def parse_time(text):
    text = text.strip()

    if (len(text) != 5 or text[2] != ":"
            or not text[:2].isdigit() or not text[3:].isdigit()):
        raise ValueError(
            "Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59"
        )

    hour = int(text[:2])
    minute = int(text[3:])

    if hour > 23 or minute > 59:
        raise ValueError(
            "Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59"
        )

    return hour * 60 + minute


def latest(logs, k):
    return [log[:] for log in logs[-k:][::-1]]


def add_swipe(logs, card, time_text):
    card = card.strip().upper()

    if (len(card) != 6 or not card.startswith("VT")
            or not card[2:].isdigit()):
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")

    minute = parse_time(time_text)

    if logs and minute < logs[-1][1]:
        raise ValueError(
            f"Giờ quẹt không được sớm hơn lượt trước ({to_text(logs[-1][1])})"
        )

    new_log = [card, minute]
    logs.append(new_log)
    return new_log


def count_card(logs, card):
    card = card.strip().upper()
    count = 0

    for log in logs:
        if log[0].upper() == card:
            count += 1

    return count


def busiest_hour(logs):
    hour_counts = [0] * 24

    for log in logs:
        hour_counts[log[1] // 60] += 1

    if not logs:
        return None, 0

    max_count = max(hour_counts)
    max_hour = hour_counts.index(max_count)

    return max_hour, max_count


def benchmark(sizes, number=10):
    results = []

    for n in sizes:
        logs = make_big_logs(n)

        count_time = timeit.timeit(
            lambda: count_card(logs, "VT1000"),
            number=number
        )

        hour_time = timeit.timeit(
            lambda: busiest_hour(logs),
            number=number
        )

        count_ms = count_time / number * 1000
        hour_ms = hour_time / number * 1000

        results.append((n, count_ms, hour_ms))

    return results
