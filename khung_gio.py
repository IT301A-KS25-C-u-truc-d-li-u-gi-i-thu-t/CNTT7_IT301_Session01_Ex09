def parse_hour(text):
    text = text.strip()

    if len(text) != 5:
        return None

    if text[2] != ":":
        return None

    if not text[:2].isdecimal():
        return None

    if not text[3:].isdecimal():
        return None

    hour = int(text[:2])
    minute = int(text[3:])

    if hour > 23 or minute > 59:
        return None

    return hour


def count_by_hour(times):
    counts = [0] * 24
    invalid_count = 0

    for text in times:
        hour = parse_hour(text)

        if hour is None:
            invalid_count += 1
        else:
            counts[hour] += 1

    return counts, invalid_count


def peak_hour_message(times):
    counts, invalid_count = count_by_hour(times)

    peak_hour = 0

    for i in range(24):
        if counts[i] > counts[peak_hour]:
            peak_hour = i

    max_count = counts[peak_hour]

    if max_count == 0:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid_count} dòng lỗi."

    return f"Giờ cao điểm: {peak_hour:02d}:00 - {peak_hour:02d}:59 ({max_count} đơn). Bỏ qua {invalid_count} dòng lỗi."


# Chạy thử chương trình
times = ["20:15", " 09:05 ", "20:47", "13:30",
        "24:10", "21:02", "20:30", "07:60", "9:05"]

print('parse_hour(" 09:05 "):', parse_hour(" 09:05 "),
    '| parse_hour("24:10"):', parse_hour("24:10"))

counts, invalid_count = count_by_hour(times)

print("Số đơn lúc 20 giờ:", counts[20],
    "| số dòng lỗi:", invalid_count)

print(peak_hour_message(times))

print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))

print(peak_hour_message(["00:10", "00:30"]))

print(peak_hour_message(["24:10", "07:60"]))

print(peak_hour_message([]))