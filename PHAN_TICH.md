# PHÂN TÍCH BÀI TOÁN KHUNG GIỜ CAO ĐIỂM

## 1. Input/Output

| Hàm | Input | Output |
|---|---|---|
| `parse_hour(text)` | Chuỗi thời gian | Trả về giờ từ 0 đến 23, nếu sai thì trả về `None` |
| `count_by_hour(times)` | Danh sách thời gian | List gồm 24 ô đếm và số dòng lỗi |
| `peak_hour_message(times)` | Danh sách thời gian | Thông báo giờ cao điểm, số đơn và số dòng lỗi |

Các trường hợp cần xử lý:

- `" 09:05 "`: Xóa khoảng trắng rồi lấy giờ là 9.
- `"24:10"`, `"07:60"`, `"9:05"`, `"ab:cd"`, `""`: Sai định dạng hoặc thời gian không hợp lệ nên trả về `None` và tăng số dòng lỗi.
- Nếu hai giờ có cùng số đơn nhiều nhất thì lấy giờ nhỏ hơn.
- Khi in kết quả, giờ 0 phải in thành `00`, giờ 8 in thành `08`.
- Nếu danh sách rỗng hoặc tất cả các dòng đều sai thì thông báo chưa có đơn hàng hợp lệ.

## 2. Thiết kế 24 ô đếm

Do một ngày có 24 giờ nên em tạo một list có 24 phần tử với giá trị ban đầu đều bằng 0.

```python
counts = [0] * 24
```

Mỗi index trong list tương ứng với một giờ. Khi lấy được giờ hợp lệ thì tăng giá trị tại index đó lên 1.

Ví dụ:

```python
times = ["20:15", " 09:05 ", "20:47", "13:30",
         "24:10", "21:02", "20:30", "07:60", "9:05"]
```

Sau khi duyệt qua list thì kết quả như sau:

```text
Giờ:  00 01 02 03 04 05 06 07 08 09 10 11
Đếm:   0  0  0  0  0  0  0  0  0  1  0  0

Giờ:  12 13 14 15 16 17 18 19 20 21 22 23
Đếm:   0  1  0  0  0  0  0  0  3  1  0  0
```

Nhìn vào kết quả có thể thấy giờ 20 có nhiều đơn nhất là 3 đơn và có 3 dòng bị lỗi.

Em dùng cách này vì bài toán chỉ cần biết mỗi giờ có bao nhiêu đơn chứ không cần lưu lại từng đơn hàng.

## 3. Các bước kiểm tra parse_hour

- Đầu tiên dùng `strip()` để xóa khoảng trắng ở hai đầu.
- Kiểm tra độ dài chuỗi có bằng 5 không.
- Kiểm tra `text[2]` có phải dấu `:` không.
- Dùng `text[:2]` để lấy giờ và `text[3:]` để lấy phút.
- Dùng `isdecimal()` để kiểm tra giờ và phút có phải chữ số không.
- Chuyển giờ và phút sang kiểu `int`.
- Kiểm tra giờ từ 0 đến 23, phút từ 0 đến 59.
- Nếu đúng hết các điều kiện thì trả về giờ, nếu sai thì trả về `None`.

Lý do kiểm tra độ dài trước là để tránh lỗi khi truy cập `text[2]`. Kiểm tra chữ số trước khi ép kiểu cũng giúp tránh lỗi khi chuỗi chứa chữ cái.

## 4. Mã giả peak_hour_message

```text
Gọi count_by_hour(times) lấy counts và invalid_count

peak_hour = 0
max_count = 0

Duyệt hour từ 0 đến 23:
    Nếu counts[hour] > max_count:
        max_count = counts[hour]
        peak_hour = hour

Nếu max_count == 0:
    Trả về thông báo chưa có đơn hàng hợp lệ
    và số dòng lỗi

Định dạng giờ thành 2 chữ số

Trả về giờ cao điểm, số đơn và số dòng lỗi
```

Em dùng dấu `>` chứ không dùng `>=` vì đề yêu cầu nếu số đơn bằng nhau thì lấy giờ sớm hơn.

Ví dụ giờ 8 và giờ 13 đều có 2 đơn. Khi duyệt đến giờ 8 thì `max_count` bằng 2. Khi đến giờ 13 thì 2 không lớn hơn 2 nên không cập nhật lại. Vì vậy kết quả vẫn là giờ 8.

## 5. Mở rộng tìm giờ vắng nhất

Để tìm giờ vắng nhất thì em dùng lại list `counts` ở trên và tạo thêm hai biến:

```python
quiet_hour = None
min_count = None
```

Duyệt qua 24 ô đếm, nếu ô nào bằng 0 thì bỏ qua. Nếu chưa có `min_count` hoặc số đơn hiện tại nhỏ hơn `min_count` thì cập nhật lại hai biến.

Nếu hai giờ có số đơn bằng nhau thì em chọn giờ sớm hơn. Nếu tất cả các ô đều bằng 0 thì không có giờ vắng nhất hợp lệ.

Cách này không cần duyệt lại list đơn hàng mà chỉ cần duyệt thêm 24 phần tử nên độ phức tạp không thay đổi.

## 6. Độ phức tạp

Gọi n là số dòng dữ liệu đầu vào, giả sử độ dài mỗi dòng được giới hạn.

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `parse_hour` | O(1) | O(1) |
| `count_by_hour` | O(n) | O(1) |
| `peak_hour_message` | O(n) | O(1) |

- `parse_hour`: Chỉ kiểm tra và xử lý một chuỗi có độ dài giới hạn nên là O(1).
- `count_by_hour`: Phải duyệt qua n phần tử trong list nên là O(n).
- `peak_hour_message`: Gọi hàm đếm rồi duyệt thêm 24 ô nên là O(n + 24) = O(n).

Nếu chuỗi đầu vào quá dài và không giới hạn thì thời gian xử lý của `strip()` còn phụ thuộc vào độ dài chuỗi.

### So sánh hai cách làm

| Cách làm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| Lưu tất cả giờ rồi sắp xếp | O(n log n) trong trường hợp xấu nhất | O(n) |
| Dùng 24 ô đếm | O(n) | O(1) |

Theo em, dùng 24 ô đếm sẽ tốt hơn vì không cần lưu thêm tất cả các giờ và cũng không cần sắp xếp.

Ví dụ có 50.000 đơn hàng thì list `counts` vẫn chỉ có 24 phần tử. Dù số lượng đơn hàng tăng lên thì số ô đếm vẫn không đổi nên bộ nhớ phụ là O(1).