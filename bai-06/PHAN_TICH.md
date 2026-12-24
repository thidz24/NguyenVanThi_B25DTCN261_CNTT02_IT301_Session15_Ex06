# Phân tích lỗi: dải Giá tốt

## 1. Chạy tay k = 3

List ban đầu:

[259, 99, 149, 389, 129, 99, 459, 75, 199]

Selection sort tìm phần tử nhỏ nhất của phần chưa xử lý ở mỗi lượt:

| Lượt | min_index | List sau lượt |
|---:|---:|---|
| 1 | 7, giá 75 | [75, 99, 149, 389, 129, 99, 459, 259, 199] |
| 2 | 1, giá 99 | [75, 99, 149, 389, 129, 99, 459, 259, 199] |
| 3 | 5, giá 99 | [75, 99, 99, 389, 129, 149, 459, 259, 199] |

Ba phần tử đầu sau 3 lượt là [75, 99, 99], đúng là 3 giá thấp nhất theo thứ tự tăng dần. Tuy nhiên, thuật toán hiện tại đổi chỗ trực tiếp trên biến prices nên phần còn lại của list cũng bị xáo trộn. Vì vậy kết quả dải Giá tốt đúng nhưng thứ tự đăng bán của trang shop bị mất.

## 2. Lỗi đổi list gốc

Dòng làm thay đổi list gốc là:

prices[i], prices[min_index] = prices[min_index], prices[i]

Trong Python, prices là đối tượng list được truyền vào hàm; gán đổi phần tử trên đó là gán trực tiếp vào list của bên gọi.

Cách sửa là tạo bản sao trước khi Selection sort:

working_prices = prices[:]

Sau đó chỉ đọc và đổi chỗ trên working_prices. Kết quả trả về được lấy từ bản sao, còn prices ban đầu vẫn giữ nguyên thứ tự đăng bán. Bản sao là cần thiết vì yêu cầu vừa dùng Selection sort tại chỗ trên một list làm việc, vừa không được sửa list gốc.

## 3. Lỗi với k âm

Với k = -2:

- range(-2) tạo ra dãy rỗng nên vòng for chạy 0 lượt.
- prices[:-2] không phải là list rỗng; nó trả về toàn bộ phần tử trừ 2 phần tử cuối.
- Trong đoạn chạy thử, prices đã bị lần gọi k = 3 làm thay đổi trước đó, nên kết quả hiện ra là [75, 99, 99, 389, 129, 149, 459].
- Nếu gọi riêng trên list ban đầu chưa bị sửa, prices[:-2] sẽ là [259, 99, 149, 389, 129, 99, 459].

k = 0 tình cờ cho kết quả đúng vì range(0) cũng chạy 0 lượt và prices[:0] luôn trả về []. Tuy nhiên không nên dựa vào hành vi của lát cắt âm; đặc tả yêu cầu mọi k <= 0 đều phải trả về [] nên cần kiểm tra k trước vòng lặp.

## 4. Lỗi khi k lớn hơn số món

Với list [120, 80, 95, 60] có 4 phần tử và k = 10:

- Các lượt i = 0, 1, 2, 3 đều hợp lệ và list đã được xếp xong sau lượt i = 3.
- Ở lượt thứ 5, i = 4, câu lệnh min_index = 4 vẫn chạy nhưng chỉ số 4 không tồn tại.
- Vòng trong không tìm được phần tử nào vì range(5, 4) rỗng.
- Lỗi xảy ra ở dòng đổi chỗ prices[4], cụ thể là IndexError: list index out of range.

Cách sửa là giới hạn số lượt:

actual_k = min(k, len(working_prices))

Khi k lớn hơn số món, hàm chỉ chạy len(prices) lượt và trả về toàn bộ list đã xếp tăng dần.

## 5. Số phép so sánh của k lượt

Với n phần tử và k > 0, số lượt thực tế là m = min(k, n). Ở lượt i, vòng trong thực hiện n - i - 1 phép so sánh. Tổng số phép so sánh là:

m(n - 1) - m(m - 1)/2

hoặc tương đương:

m(2n - m - 1)/2

Nếu k <= n thì m = k. Nếu k >= n thì m = n và công thức trở thành n(n - 1)/2, đúng bằng Selection sort toàn bộ list.

Với n = 2.000 và k = 5:

- Số phép so sánh của 5 lượt: 5 x 1999 - (5 x 4)/2 = 9.985.
- Xếp toàn bộ list: 2.000 x 1.999 / 2 = 1.999.000 phép so sánh.
- Chạy 5 lượt chỉ dùng khoảng 0,5% số phép so sánh của việc xếp toàn bộ list, tiết kiệm 1.989.015 phép so sánh.

Độ phức tạp của k lượt là O(nk) khi k nhỏ hơn n; xếp toàn bộ list là O(n²).

## 6. Khi nào chạy k lượt?

Nên chạy k lượt Selection sort khi chỉ cần một số nhỏ k giá thấp nhất, chẳng hạn dải Giá tốt chỉ hiển thị 3 đến 6 món trong một shop có hàng nghìn món. Khi đó O(nk) nhỏ hơn đáng kể so với O(n²).

Nếu k gần bằng n, lợi ích giảm dần. Khi k >= n, thuật toán bị giới hạn thành n lượt và tốn đúng số phép so sánh như xếp cả list rồi cắt. Hai cách có cùng số phép so sánh khi k >= n; với k = n thì kết quả là toàn bộ list đã xếp. Trường hợp k <= 0 thì hàm đã sửa trả về ngay, còn xếp cả list rồi cắt vẫn phải xếp nên không tương đương về chi phí.

## 7. Bộ nhớ phụ

Sau khi sửa, working_prices = prices[:] tạo một bản sao có n phần tử nên bộ nhớ phụ là O(n). Phần list trả về có tối đa k phần tử, tức O(k); vì k không vượt quá n sau khi giới hạn nên tổng bộ nhớ vẫn là O(n).

Nếu không muốn chép cả list, có thể không dùng Selection sort trực tiếp trên prices mà quét list và giữ một cấu trúc riêng chỉ chứa k ứng viên tốt nhất, chẳng hạn max-heap kích thước k. Cách này giữ nguyên list gốc và giảm bộ nhớ phụ xuống O(k), nhưng có thể có chi phí thời gian O(n log k), khác với yêu cầu cài đặt Selection sort của bài.

## 8. Bộ dữ liệu thử

| Dữ liệu thử | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| List rỗng: cheapest_k([], 3) | [] | [] |
| Tắt dải: cheapest_k([5, 1, 3], 0) | [] | [] |
| Cấu hình âm: cheapest_k([5, 1, 3], -2) | [] | [] |
| k lớn hơn số món: cheapest_k([120, 80, 95, 60], 10) | [60, 80, 95, 120] | [60, 80, 95, 120] |
| Giá trùng nhau: cheapest_k([4, 2, 2, 3, 2], 3) | [2, 2, 2] | [2, 2, 2] |

Các kết quả sau khi sửa phù hợp với đặc tả: không làm thay đổi list đầu vào, trả rỗng khi k không dương và không truy cập vượt chỉ số khi k lớn hơn số món.

## 9. Kết luận

Hàm cũ có ba lỗi chính: sắp xếp trực tiếp list gốc, không xử lý riêng k âm và chạy quá số phần tử khi k lớn. Bản sửa tạo list làm việc, trả ngay [] với k <= 0 và chỉ chạy min(k, len(prices)) lượt Selection sort. Nhờ đó dải Giá tốt vẫn lấy đúng k giá thấp nhất, còn trang shop giữ nguyên thứ tự đăng bán.

