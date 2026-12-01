# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (buyers, min_orders) | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2) |
|---|---|---|---|---|---|
| 1 | ["KH01", "KH02", "KH01", "KH03", "KH01"], 2 | ["KH01"] | ["KH01"] | Đúng | ["KH01"] / ["KH01"] |
| 2 | ["KH01", "KH01"], 2 | ["KH01"] | [] | Sai | ["KH01"] / ["KH01"] |
| 3 | ["KH01", "kh01", "KH01"], 2 | ["KH01"] | [] | Sai | ["KH01"] / ["KH01"] |
| 4 | ["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2 | ["KH01", "KH03"] | [] | Sai | ["KH01", "KH03"] / ["KH01", "KH03"] |
| 5 | ["KH09", "KH02", "KH09", "KH02", "KH09", "KH02"], 2 | ["KH02", "KH09"] | ["KH09", "KH02"] | Sai | ["KH02", "KH09"] / ["KH02", "KH09"] |
| 6 | ["A10", "A2", "A10", "A2", "A10", "A2"], 2 | ["A10", "A2"] (so sánh chuỗi: "A10" < "A2") | ["A10", "A2"] | Trùng hợp đúng thứ tự | ["A10", "A2"] / ["A10", "A2"] |

Bộ dữ liệu lớn 50.000 đơn (kết quả ở mục 3).

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| 1 | Bộ 2 | if buyers.count(b) > min_orders | Dùng > thay vì >= nên khách có đúng min_orders đơn bị bỏ |
| 2 | Bộ 3, bộ 4 | buyers.count(b) trên mã chưa chuẩn hóa | "kh01", "kh03 ", " kh01" không được strip/upper nên tính là khách khác |
| 3 | Bộ 5 | return result (thiếu sort) | Kết quả theo thứ tự đặt đơn chứ không xếp tăng dần theo mã |

### Chạy tay lỗi 1

Dữ liệu ["KH01", "KH01"], min_orders = 2. Kết quả đúng: ["KH01"].

| Vòng lặp | b | buyers.count(b) | 2 điều kiện | Hành động |
|---|---|---|---|---|
| 1 | "KH01" | 2 | 2 > 2 = False | bỏ qua |
| 2 | "KH01" | 2 | 2 > 2 = False | bỏ qua |

Trả về [] sai vì đề yêu cầu từ min_orders đơn trở lên.

### Chạy tay lỗi 2

Dữ liệu ["KH01", "kh01", "KH01"], min_orders = 2. Kết quả đúng: ["KH01"].

| Vòng lặp | b | buyers.count(b) | 2 điều kiện | Hành động |
|---|---|---|---|---|
| 1 | "KH01" | 2 | 2 > 2 = False | bỏ qua |
| 2 | "kh01" | 1 | False | bỏ qua |
| 3 | "KH01" | 2 | False | bỏ qua |

Trả về [] vì "kh01" đếm riêng, "KH01" chỉ có 2 đơn không vượt ngưỡng.

### Chạy tay lỗi 3

Dữ liệu ["KH09", "KH02", "KH09", "KH02", "KH09", "KH02"], min_orders = 2. Kết quả đúng: ["KH02", "KH09"].

| Vòng lặp | b | count | b not in result | Hành động |
|---|---|---|---|---|
| 1 | "KH09" | 3 | True | ["KH09"] |
| 2 | "KH02" | 3 | True | ["KH09", "KH02"] |
| 3-6 | ... | ... | False (đã có) | giữ nguyên |

Trả về ["KH09", "KH02"] vì hàm không sắp xếp, chỉ theo thứ tự xuất hiện.

## 3. Độ phức tạp thật của mã AI

Số lần so sánh của count() với n đơn của n khách khác nhau: count() bị gọi n lần, mỗi lần duyệt trung bình n/2 phần tử, tổng khoảng n²/2 phép so sánh.

Số lần so sánh của `in result`: khi mọi khách đều đủ điều kiện thì result dài tới n nên tổng cũng cỡ n²/2.

Big-O thời gian: O(n²); bộ nhớ phụ: O(k) với k là số khách thân thiết.

Thời gian đo với 50.000 đơn: 42,1 giây (Python 3.14, laptop i5-13420H).

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định (giữ / sửa / loại bỏ) | Lý do |
|---|---|---|
| Vòng lặp `for b in buyers` | Giữ | Duyệt từng đơn là hướng đi đúng, chỉ thiếu chuẩn hóa |
| `buyers.count(b) > min_orders` | Sửa | Giữ cách đếm bằng count() theo đề, sửa thành count trên danh sách đã chuẩn hóa và đổi >= min_orders |
| `b not in result` và `append` | Sửa | Giữ cơ chế chống trùng nhưng áp dụng trên mã đã chuẩn hóa |
| Giá trị trả về `result` | Sửa | Thêm result.sort() trước khi trả về |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | Loại bỏ | Sai cả hai: thời gian O(n²), bộ nhớ phụ O(k); đo thực tế 50.000 đơn mất 42,1 s |

## 5. Giải pháp thứ hai

Ý tưởng: tạo danh sách mã đã chuẩn hóa, sắp xếp nó. Sau khi sắp xếp, các đơn của cùng một khách nằm thành từng cụm liên tiếp. Duyệt một vòng, đếm độ dài cụm; cụm dài từ min_orders trở lên thì lấy mã. Danh sách đã sắp xếp nên kết quả đúng thứ tự tăng dần, không cần kiểm tra trùng.

Mã giả:

1. normalized = [ma.strip().upper() với mỗi ma trong buyers]
2. normalized.sort()
3. current_code = normalized[0], count = 0, result = []
4. Với mỗi code trong normalized: code == current_code thì count += 1; ngược lại nếu count >= min_orders thì thêm current_code vào result, rồi đặt current_code = code và count = 1
5. Sau vòng lặp, kiểm tra nốt cụm cuối cùng rồi trả result

| Tiêu chí | Mã AI đã sửa | Giải pháp thứ hai |
|---|---|---|
| Thời gian (Big-O) | O(n²) | O(n log n + k) |
| Bộ nhớ phụ (Big-O) | O(n) | O(n) |
| Thời gian đo với 50.000 đơn | 42,1 s | 0,008 s |
| Dễ đọc | Dễ, sát mã gốc | Cần hiểu ý tưởng cụm trùng sau sắp xếp |
| Phù hợp với 100 đơn / 50.000 đơn | Tốt / quá chậm | Tốt / tốt |

Giải pháp chọn cho báo cáo quý: loyal_customers_fast, vì 42 giây cho một báo cáo là không chấp nhận được; cả hai hàm đã được kiểm chứng cho cùng kết quả trên 6 bộ dữ liệu ở mục 1 và không sửa list đầu vào.
