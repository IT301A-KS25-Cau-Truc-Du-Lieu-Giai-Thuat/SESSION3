
# PHÂN TÍCH BÀI 8 – LAZADA VOUCHER CHECK

## 1. Bài toán

Quản lý danh sách voucher của Lazada. Mỗi voucher gồm:
- Mã voucher: 8 ký tự, bắt đầu bằng LZ.
- Giá trị: 10, 20, 50 hoặc 100 nghìn đồng.

Chương trình có chức năng xem danh sách, phát voucher, kiểm tra mã trùng và đo hiệu năng thuật toán.

## 2. Input và Output

### Input
- Danh sách voucher.
- Mã voucher cần phát.
- Giá trị voucher.
- Lựa chọn chức năng trên menu.
- Số lượng voucher cần xem.

### Output
- Danh sách voucher.
- Tổng số voucher và tổng giá trị.
- Danh sách mã voucher bị trùng và số lần xuất hiện.
- Thời gian chạy của hai giải pháp.

## 3. Các trường hợp kiểm thử

| Trường hợp | Kết quả mong đợi |
|---|---|
| Lô có voucher | Hiển thị danh sách |
| Lô rỗng | Thông báo lô đang trống |
| Mã voucher hợp lệ | Phát voucher thành công |
| Mã voucher sai | Báo lỗi mã |
| Giá trị không hợp lệ | Báo lỗi giá trị |
| Có mã trùng | Hiển thị mã và số lần |
| Không có mã trùng | Thông báo không có mã trùng |
| Một mã xuất hiện nhiều lần | Chỉ hiển thị một dòng |
| Số lượng cần xem không hợp lệ | Báo lỗi |
| Hai giải pháp | Phải cho kết quả giống nhau |

## 4. Giải pháp 1: Hai vòng lặp

### Ý tưởng
Duyệt từng voucher. Với mỗi mã, kiểm tra xem mã đã xuất hiện trước đó chưa. Nếu chưa, duyệt toàn bộ danh sách để đếm số lần xuất hiện.

### Giả mã

```text
result = danh sách rỗng

FOR từng voucher:
    Lấy mã voucher

    Kiểm tra mã đã xuất hiện trước đó chưa

    IF chưa xuất hiện:
        Đếm số lần mã xuất hiện trong danh sách

        IF số lần > 1:
            Thêm mã và số lần vào result

Sắp xếp result
Trả về result
```

### Độ phức tạp
- Thời gian: O(n²).
- Bộ nhớ phụ: O(n) trong trường hợp có nhiều mã trùng.

## 5. Giải pháp 2: Sắp xếp và đếm

### Ý tưởng
Tạo một bản sao đã sắp xếp theo mã voucher. Những mã giống nhau sẽ nằm cạnh nhau. Duyệt danh sách và đếm các mã liên tiếp giống nhau.

### Giả mã

```text
Sắp xếp bản sao danh sách theo mã voucher
result = danh sách rỗng
i = 0

WHILE i < độ dài danh sách:
    Lấy mã tại vị trí i
    count = 1
    j = i + 1

    WHILE j < độ dài danh sách và mã tại j giống mã hiện tại:
        count tăng 1
        j tăng 1

    IF count > 1:
        Thêm mã và count vào result

    i = j

Trả về result
```

### Độ phức tạp
- Thời gian: O(n log n) do bước sắp xếp.
- Bộ nhớ phụ: O(n) do tạo bản sao danh sách.

## 6. So sánh hai giải pháp

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ | Chậm khi dữ liệu lớn | Nhanh hơn |
| Bộ nhớ phụ | O(n) | O(n) |
| Dễ đọc | Dễ hiểu | Cần hiểu sắp xếp |
| Bảo trì | Đơn giản | Đơn giản |
| Phù hợp dữ liệu lớn | Không phù hợp | Phù hợp hơn |

## 7. Benchmark

Chương trình đo thời gian chạy hai giải pháp với các kích thước:
- 1.000 voucher.
- 2.000 voucher.
- 4.000 voucher.

Đơn vị thời gian: mili giây (ms).

Kết quả thực tế được hiển thị khi chạy chức năng Benchmark trong chương trình. Thời gian có thể thay đổi tùy máy tính.

## 8. Kết luận

Chọn giải pháp 2 để xử lý lô 200.000 voucher.

Lý do:
- Có độ phức tạp O(n log n).
- Nhanh hơn giải pháp 1 khi số lượng voucher lớn.
- Không thay đổi danh sách dữ liệu ban đầu.
- Hai giải pháp trả về cùng kết quả.
