# Phân tích lỗi: Báo cáo doanh thu theo khoảng ngày (iVIVU)

## 1. Mảng cộng dồn của 10 ngày mẫu và phân tích "ngày 3 đến 5"
- Dữ liệu mẫu (`revenue`): `[42, 38, 51, 60, 75, 80, 47, 39, 55, 63]`
- Mảng cộng dồn (`prefix`): `[0, 42, 80, 131, 191, 266, 346, 393, 432, 487, 550]`
- Với **"ngày 3 đến 5"**, mã hiện tại gọi `period_total(prefix, 3, 5)` và thực hiện phép trừ:
  `prefix[5] - prefix[3] = 266 - 131 = 135`.
- Phép trừ này thực chất chỉ cộng `revenue[3:5]` = `[revenue[3], revenue[4]]` = **ngày 4 và ngày 5** (`60 + 75 = 135`), bị thiếu doanh thu của ngày 3 (`51`).

## 2. Quy đổi sang đoạn `revenue[lo:hi]` và công thức tổng quát
- Do ngày trên lịch đếm từ 1 và `revenue[k]` là doanh thu của ngày `k + 1`, nên ngày `d` nằm ở chỉ số `d - 1`.
- **"Ngày 3 đến hết ngày 5"** tương ứng với các chỉ số `2, 3, 4`, tức đoạn `revenue[2:5]` (`lo = 2`, `hi = 5`).
- Công thức tổng quát theo `first_day` và `last_day`:
  - `lo = first_day - 1`
  - `hi = last_day`
  - Đoạn cần tính: `revenue[first_day - 1 : last_day]`
  - Công thức mảng cộng dồn: `prefix[last_day] - prefix[first_day - 1]`

## 3. Vì sao mọi khoảng một ngày ra 0?
- Với khoảng một ngày (`first_day == last_day == d`), mã cũ tính `prefix[d] - prefix[d] = 0` do hai chỉ số trùng nhau.
- Sau khi sửa, `period_total(prefix, 1, 1)` sẽ trừ hai phần tử:
  `prefix[1] - prefix[0] = 42 - 0 = 42`.

## 4. Vì sao công thức đúng không bao giờ truy cập ngoài mảng?
- Mảng `prefix` có độ dài `n + 1`, nên các chỉ số hợp lệ nằm trong đoạn `[0, n]`.
- Khi `1 <= first_day <= last_day <= n`:
  - `0 <= first_day - 1 <= n - 1` (nằm trong `[0, n]`).
  - `1 <= last_day <= n` (nằm trong `[0, n]`).
- Do đó không bao giờ xảy ra lỗi `IndexError` (truy cập ngoài mảng).
- Khi `first_day = 1`, phần tử được dùng để trừ là `prefix[0]` (giá trị bằng `0`).

## 5. Nguyên nhân chạy chậm và số lượng phép cộng
- Dòng gây chậm là dòng `prefix = build_prefix(revenue)` **nằm bên trong vòng lặp `for first_day, last_day in queries:`** của hàm `answer_all`. Điều này khiến mảng cộng dồn bị dựng lại từ đầu cho mỗi câu hỏi.
- Với `n = 20.000` ngày và `q = 20.000` câu hỏi:
  - **Trước khi sửa**: `20.000 * 20.000 = 400.000.000` (400 triệu) phép cộng.
  - **Sau khi sửa** (đưa `build_prefix(revenue)` ra ngoài vòng lặp): chỉ còn `20.000` phép cộng (dựng 1 lần).

## 6. Nhận xét khi doanh thu của một ngày bị sửa sau khi đã dựng `prefix`
- Mảng `prefix` là ảnh chụp tĩnh tại thời điểm gọi `build_prefix(revenue)`. Nếu doanh thu của ngày `d` bị thay đổi trong `revenue` sau đó, các phần tử `prefix[k]` với `k >= d` sẽ **không tự cập nhật** (bị cũ/stale).
- Kết quả các câu hỏi chứa ngày `d` sẽ trả về **giá trị sai** (dựa trên dữ liệu cũ) nếu không dựng lại `prefix` hoặc dùng cấu trúc dữ liệu hỗ trợ cập nhật (như Fenwick Tree / Segment Tree).

## 7. Độ phức tạp thời gian của `answer_all`
- **Trước khi sửa**: $O(q \cdot n)$ (do mỗi câu hỏi trong $q$ câu hỏi đều tốn $O(n)$ để dựng lại mảng `prefix`).
- **Sau khi sửa**: $O(n + q)$ (dựng `prefix` một lần tốn $O(n)$, trả lời $q$ câu hỏi mỗi câu $O(1)$ tốn $O(q)$).

## 8. Năm bộ dữ liệu thử (Test Cases)
Dùng mảng mẫu `revenue = [42, 38, 51, 60, 75, 80, 47, 39, 55, 63]`:

| STT | Trường hợp thử | Query | Kết quả mong đợi (cộng tay) | Kết quả chạy thật |
|---|---|---|---|---|
| 1 | Một ngày đầu | `(1, 1)` | `Ngày 1 đến 1: 42 triệu đồng` | `Ngày 1 đến 1: 42 triệu đồng` |
| 2 | Một ngày cuối | `(10, 10)` | `Ngày 10 đến 10: 63 triệu đồng` | `Ngày 10 đến 10: 63 triệu đồng` |
| 3 | Cả kỳ | `(1, 10)` | `Ngày 1 đến 10: 550 triệu đồng` | `Ngày 1 đến 10: 550 triệu đồng` |
| 4 | Hai ngày liền nhau | `(3, 4)` | `Ngày 3 đến 4: 111 triệu đồng` (51 + 60) | `Ngày 3 đến 4: 111 triệu đồng` |
| 5 | Danh sách câu hỏi rỗng | `[]` | `[]` | `[]` |
