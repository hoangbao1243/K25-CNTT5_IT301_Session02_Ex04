# Phân tích và thiết kế: ước lượng thời gian chạy báo cáo đêm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `normalize(complexity)` | `complexity`: `str` | `str` thuộc `SUPPORTED` | Bẫy 1: chuẩn hóa về dạng đúng trong `SUPPORTED`<br>Bẫy 2 (không hỗ trợ) hoặc không phải chuỗi: `None` |
| `estimate_steps(complexity, n)` | `complexity`: `str`, `n`: `int` | `int` (số bước ước lượng, >= 1) | Bẫy 1: vẫn tính bình thường<br>Bẫy 2 (không hỗ trợ): `None`<br>Bẫy 3 (`n == 1`): trả về `1`<br>Bẫy 4 (`n <= 0`): `None`<br>Bẫy 5 (`n` lớn): trả về số nguyên lớn chính xác |
| `growth_ratio(complexity, n1, n2)` | `complexity`: `str`, `n1`, `n2`: `int` | `float` (làm tròn 1 chữ số thập phân) | Bẫy 2 hoặc Bẫy 4 ở `n1` hay `n2`: `None` |
| `fits_window(complexity, n, steps_per_second, seconds)` | `complexity`: `str`, `n`, `steps_per_second`, `seconds`: `int` | `str` thông báo `"Kịp: ..."` hoặc `"Không kịp: ..."` | Bẫy 2: `"Không hỗ trợ độ phức tạp <chuỗi đã strip>."`<br>Bẫy 4: `"Số lượng dữ liệu phải lớn hơn 0."`<br>Bẫy 1, 3, 5: trả về thông báo kịp / không kịp bình thường |

## 2. Các bước chuẩn hóa

Thứ tự thực hiện trong `normalize(complexity)`:
1. Xóa toàn bộ khoảng trắng trong chuỗi.
2. Chuyển chữ thường, đổi chữ `o` ở đầu thành `O` và thay `²` thành `^2`.
3. Tra bảng ánh xạ từ dạng rút gọn sang 5 chuỗi chuẩn trong `SUPPORTED` (không khớp thì trả về `None`).

| Cách viết | Sau bước 1 | Sau bước 2 | Kết quả (bước 3) |
|---|---|---|---|
| `" o(log N) "` | `"o(logN)"` | `"O(logn)"` | `"O(log n)"` |
| `"O( n log n )"` | `"O(nlogn)"` | `"O(nlogn)"` | `"O(n log n)"` |
| `"O(n²)"` | `"O(n²)"` | `"O(n^2)"` | `"O(n^2)"` |

## 3. Mã giả của `estimate_steps`; vì sao dùng `halvings`

```text
hàm estimate_steps(complexity, n):
    chuan = normalize(complexity)
    nếu chuan là None hoặc n <= 0:
        trả về None

    nếu chuan == "O(1)": buoc = 1
    ngược lại nếu chuan == "O(log n)": buoc = halvings(n)
    ngược lại nếu chuan == "O(n)": buoc = n
    ngược lại nếu chuan == "O(n log n)": buoc = n * halvings(n)
    ngược lại: buoc = n * n

    trả về max(1, buoc)
```

Dùng lại `halvings` vì hàm đã có sẵn, giữ đúng quy ước đếm số lần chia đôi nguyên của Lesson 02 và cho kết quả `int` chính xác, tránh sai số số thực của `math.log`.

## 4. `growth_ratio` của `O(n)` và `O(log n)`

- Với `O(n)`: số bước ước lượng đúng bằng `n` (do `n >= 1`), nên tỉ lệ luôn là `n2 / n1`.
- Với `O(log n)`: số bước tăng theo số lần chia đôi. Khi `n` tăng nhiều lần (ví dụ 1.000 lên 10.000, gấp 10 lần), số lần chia đôi chỉ tăng thêm vài bước (từ 9 lên 13), nên thương số `13 / 9 = 1.4` rất gần `1`.

## 5. Độ phức tạp

| Hàm | Thời gian | Lý do |
|---|---|---|
| `halvings` | `O(log n)` | Mỗi vòng lặp chia đôi `n` (`n // 2`) cho đến khi `n <= 1`. |
| `estimate_steps` | `O(log n)` | Trường hợp `O(log n)` và `O(n log n)` gọi `halvings(n)`; các lớp khác chỉ tính trực tiếp trong `O(1)`. |

Khi ước lượng `O(n^2)` với `n = 2.000.000`, công cụ vẫn chạy tức thì vì chỉ thực hiện đúng một phép nhân `n * n` (`O(1)`), không chạy vòng lặp lồng nhau `n × n` lần.
