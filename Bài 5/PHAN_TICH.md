
# BÀI 5: HỆ THỐNG NHẬT KÝ QUẸT THẺ VIETTEL TOWER

## 1. Phân tích Input / Output

### Chức năng 1: Xem các lượt quẹt gần nhất

Input:
- Số nguyên dương k.

Output:
- Danh sách k lượt quẹt gần nhất.
- Các lượt được hiển thị theo thứ tự mới nhất trước.
- Nếu k lớn hơn số lượt hiện có, hiển thị toàn bộ nhật ký.

Trường hợp lỗi:
- k không phải số nguyên dương: thông báo lỗi.

### Chức năng 2: Ghi lượt quẹt mới

Input:
- Mã thẻ nhân viên.
- Giờ quẹt theo định dạng HH:MM.

Output:
- Thông tin lượt quẹt mới.
- Tổng số lượt trong nhật ký.

Trường hợp lỗi:
- Mã thẻ không đúng định dạng VT và 4 chữ số.
- Giờ quẹt không đúng định dạng.
- Giờ mới sớm hơn giờ của lượt cuối.

### Chức năng 3: Tra cứu

Input:
- Mã thẻ cần tra cứu hoặc lựa chọn tìm giờ đông nhất.

Output:
- Số lượt quẹt của mã thẻ.
- Giờ có nhiều lượt quẹt nhất.

Trường hợp đặc biệt:
- Không phân biệt chữ hoa và chữ thường.
- Nếu nhiều giờ có cùng số lượt, chọn giờ sớm hơn.
- Nhật ký rỗng trả về (None, 0).

### Chức năng 4: Đo hiệu năng

Input:
- Các kích thước nhật ký 20.000, 40.000 và 80.000.

Output:
- Thời gian trung bình của thao tác đếm thẻ.
- Thời gian trung bình của thao tác tìm giờ đông nhất.
- Tỉ lệ thời gian giữa hai kích thước liên tiếp.

### Chức năng 5: Thoát

Output:
- Đã lưu nhật ký. Tạm biệt!

## 2. Luồng chương trình

1. Khởi tạo nhật ký bằng make_logs().
2. Hiển thị menu chính.
3. Nhận lựa chọn từ người dùng.
4. Kiểm tra lựa chọn.
5. Gọi chức năng tương ứng.
6. Nếu dữ liệu sai, hiển thị thông báo lỗi.
7. Quay lại menu chính.
8. Nếu chọn 5, kết thúc chương trình.

## 3. Phân tích độ phức tạp

Gọi n là số lượt quẹt và k là số lượt cần xem.

| Thao tác | Độ phức tạp thời gian | Bộ nhớ phụ |
|---|---|---|
| Xem k lượt gần nhất | O(k) | O(k) |
| Ghi lượt mới | O(1) trung bình | O(1) |
| Đếm lượt theo thẻ | O(n) | O(1) |
| Tìm giờ đông nhất | O(n) | O(1) |

Giải thích:

- Xem k lượt: Chỉ lấy k phần tử cuối và đảo ngược danh sách.
- Ghi lượt: Thêm phần tử vào cuối danh sách bằng append().
- Đếm lượt: Duyệt toàn bộ nhật ký để tìm mã thẻ.
- Giờ đông nhất: Duyệt nhật ký và sử dụng mảng 24 bộ đếm.

## 4. Đo hiệu năng

Phiên bản Python: Điền kết quả lệnh python --version.

### Bảng kết quả thực nghiệm

| n | Đếm lượt một thẻ (ms) | Giờ đông nhất (ms) |
|---|---:|---:|
| 20.000 | Điền kết quả | Điền kết quả |
| 40.000 | Điền kết quả | Điền kết quả |
| 80.000 | Điền kết quả | Điền kết quả |

### Nhận xét

Hai thao tác tra cứu đều có độ phức tạp thời gian O(n).

Khi số lượng nhật ký tăng gấp đôi, thời gian thực hiện dự kiến tăng khoảng hai lần.

Tuy nhiên, kết quả thực tế có thể khác do cấu hình máy tính, CPU, hệ điều hành và các chương trình đang chạy.

Không nên kết luận độ phức tạp chỉ dựa trên một lần đo. Cần thực hiện nhiều lần và so sánh kết quả để giảm ảnh hưởng của sai số.

# BÀI 5: HỆ THỐNG NHẬT KÝ QUẸT THẺ VIETTEL TOWER

## 1. Phân tích Input / Output

### Chức năng 1: Xem các lượt quẹt gần nhất

Input:
- Số nguyên dương k.

Output:
- Danh sách k lượt quẹt gần nhất.
- Các lượt được hiển thị theo thứ tự mới nhất trước.
- Nếu k lớn hơn số lượt hiện có, hiển thị toàn bộ nhật ký.

Trường hợp lỗi:
- k không phải số nguyên dương: thông báo lỗi.

### Chức năng 2: Ghi lượt quẹt mới

Input:
- Mã thẻ nhân viên.
- Giờ quẹt theo định dạng HH:MM.

Output:
- Thông tin lượt quẹt mới.
- Tổng số lượt trong nhật ký.

Trường hợp lỗi:
- Mã thẻ không đúng định dạng VT và 4 chữ số.
- Giờ quẹt không đúng định dạng.
- Giờ mới sớm hơn giờ của lượt cuối.

### Chức năng 3: Tra cứu

Input:
- Mã thẻ cần tra cứu hoặc lựa chọn tìm giờ đông nhất.

Output:
- Số lượt quẹt của mã thẻ.
- Giờ có nhiều lượt quẹt nhất.

Trường hợp đặc biệt:
- Không phân biệt chữ hoa và chữ thường.
- Nếu nhiều giờ có cùng số lượt, chọn giờ sớm hơn.
- Nhật ký rỗng trả về (None, 0).

### Chức năng 4: Đo hiệu năng

Input:
- Các kích thước nhật ký 20.000, 40.000 và 80.000.

Output:
- Thời gian trung bình của thao tác đếm thẻ.
- Thời gian trung bình của thao tác tìm giờ đông nhất.
- Tỉ lệ thời gian giữa hai kích thước liên tiếp.

### Chức năng 5: Thoát

Output:
- Đã lưu nhật ký. Tạm biệt!

## 2. Luồng chương trình

1. Khởi tạo nhật ký bằng make_logs().
2. Hiển thị menu chính.
3. Nhận lựa chọn từ người dùng.
4. Kiểm tra lựa chọn.
5. Gọi chức năng tương ứng.
6. Nếu dữ liệu sai, hiển thị thông báo lỗi.
7. Quay lại menu chính.
8. Nếu chọn 5, kết thúc chương trình.

## 3. Phân tích độ phức tạp

Gọi n là số lượt quẹt và k là số lượt cần xem.

| Thao tác | Độ phức tạp thời gian | Bộ nhớ phụ |
|---|---|---|
| Xem k lượt gần nhất | O(k) | O(k) |
| Ghi lượt mới | O(1) trung bình | O(1) |
| Đếm lượt theo thẻ | O(n) | O(1) |
| Tìm giờ đông nhất | O(n) | O(1) |

Giải thích:

- Xem k lượt: Chỉ lấy k phần tử cuối và đảo ngược danh sách.
- Ghi lượt: Thêm phần tử vào cuối danh sách bằng append().
- Đếm lượt: Duyệt toàn bộ nhật ký để tìm mã thẻ.
- Giờ đông nhất: Duyệt nhật ký và sử dụng mảng 24 bộ đếm.

## 4. Đo hiệu năng

Phiên bản Python: Điền kết quả lệnh python --version.

### Bảng kết quả thực nghiệm

| n | Đếm lượt một thẻ (ms) | Giờ đông nhất (ms) |
|---|---:|---:|
| 20.000 | Điền kết quả | Điền kết quả |
| 40.000 | Điền kết quả | Điền kết quả |
| 80.000 | Điền kết quả | Điền kết quả |

### Nhận xét

Hai thao tác tra cứu đều có độ phức tạp thời gian O(n).

Khi số lượng nhật ký tăng gấp đôi, thời gian thực hiện dự kiến tăng khoảng hai lần.

Tuy nhiên, kết quả thực tế có thể khác do cấu hình máy tính, CPU, hệ điều hành và các chương trình đang chạy.

Không nên kết luận độ phức tạp chỉ dựa trên một lần đo. Cần thực hiện nhiều lần và so sánh kết quả để giảm ảnh hưởng của sai số.
