"""Ước lượng thời gian chạy báo cáo đêm của Shopee từ độ phức tạp."""

SUPPORTED = ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n^2)"]


def normalize(complexity):
    """Trả về độ phức tạp ở dạng chuẩn trong SUPPORTED, hoặc None nếu không hỗ trợ (xem đề, mục 2.1)."""
    if not isinstance(complexity, str):
        return None
    cleaned = "".join(complexity.split()).lower().replace("²", "^2")
    if cleaned.startswith("o"):
        cleaned = "O" + cleaned[1:]
    mapping = {item.replace(" ", ""): item for item in SUPPORTED}
    return mapping.get(cleaned)


def halvings(n):
    """Có sẵn: trả về số lần chia đôi n (lấy phần nguyên) cho đến khi còn 1, như bài đọc Lesson 02."""
    count = 0
    while n > 1:                  # mỗi lượt n giảm một nửa: O(log n) lượt
        n = n // 2
        count += 1
    return count


def estimate_steps(complexity, n):
    """Trả về số bước ước lượng (ít nhất 1), hoặc None nếu độ phức tạp không hỗ trợ hoặc n không dương (xem đề, mục 2.2)."""
    standard = normalize(complexity)
    if standard is None or n <= 0:
        return None

    if standard == "O(1)":
        steps = 1                 # O(1): gán hằng số
    elif standard == "O(log n)":
        steps = halvings(n)       # O(log n): gọi halvings(n) chạy vòng lặp chia đôi
    elif standard == "O(n)":
        steps = n                 # O(1): chỉ lấy giá trị n
    elif standard == "O(n log n)":
        steps = n * halvings(n)   # O(log n): halvings(n) kết hợp nhân số nguyên O(1)
    else:                         # O(n^2)
        steps = n * n             # O(1): phép nhân số nguyên, không lặp n lần

    return max(1, steps)


def growth_ratio(complexity, n1, n2):
    """Trả về số lần tăng số bước khi n tăng từ n1 lên n2, làm tròn 1 chữ số thập phân, hoặc None (xem đề, mục 2.3)."""
    steps1 = estimate_steps(complexity, n1)
    steps2 = estimate_steps(complexity, n2)
    if steps1 is None or steps2 is None:
        return None
    return round(steps2 / steps1, 1)


def fits_window(complexity, n, steps_per_second, seconds):
    """Trả về thông báo báo cáo có chạy kịp trong khung giờ không (xem đề, mục 2.4)."""
    if normalize(complexity) is None:
        return f"Không hỗ trợ độ phức tạp {complexity.strip()}."
    if n <= 0:
        return "Số lượng dữ liệu phải lớn hơn 0."

    needed = estimate_steps(complexity, n)
    allowed = steps_per_second * seconds
    if needed <= allowed:
        return f"Kịp: cần khoảng {needed} bước, khung giờ cho phép {allowed} bước."
    return f"Không kịp: cần khoảng {needed} bước, vượt {needed - allowed} bước."


if __name__ == "__main__":
    for c in SUPPORTED:
        print(f"{c:10s} n = 1.000.000:", estimate_steps(c, 1000000))
    print("Tăng khi n từ 1.000 lên 10.000, O(n^2):", growth_ratio("O(n^2)", 1000, 10000))
    print("Tăng khi n từ 1.000 lên 10.000, O(log n):", growth_ratio("o(log N)", 1000, 10000))
    print("O(n log n) với n = 1:", estimate_steps("O(n log n)", 1))
    print(fits_window("O(n log n)", 2000000, 10000000, 7200))
    print(fits_window("O(n²)", 2000000, 10000000, 7200))
    print(fits_window("O(2^n)", 50, 10000000, 7200))
    print(fits_window("O(n)", 0, 10000000, 7200))
