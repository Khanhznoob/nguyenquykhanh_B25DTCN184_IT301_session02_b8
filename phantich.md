# PHÂN TÍCH LỖI

## 1. Công thức tính số trang

Với 7 đơn và 3 đơn mỗi trang:
7 // 3 = 2 nên bị thiếu 1 trang
Công thức đúng: (n_orders + size - 1) // size

Kiểm tra:
- 6 đơn: 2 trang.
- 7 đơn: 3 trang
- 0 đơn: 0 trang

## 2. Lỗi tính vị trí bắt đầu
code cũ tính:
start = 1 * 3 = 3
Trong khi đơn mới nhất nằm ở vị trí 0 của newest_first.
Công thức đúng: start = (page - 1) * size

## 3. Lỗi trang 0
Trang 0 vẫn hiển thị đơn vì code chưa kiểm tra số trang hợp lệ
Cần kiểm tra page < 1 hoặc page > total_pages trước khi lấy đơn

## 4. Lỗi bộ nhớ

orders[::-1] tạo một list mới chứa toàn bộ đơn hàng.

Với 50.000 đơn sẽ tạo thêm 50.000 phần tử.

Bộ nhớ phụ hiện tại: O(n).

## 5. Cách lấy đơn không tạo bản sao
Đơn mới nhất của trang page nằm tại vị trí:
n_orders - 1 - (page - 1) * size

Với trang 2:
- Vị trí bắt đầu: 6 - 3 = 3.
- Lấy lần lượt vị trí 3, 2, 1.
- Kết quả: DH8004, DH8003, DH8002.

Chỉ tạo list chứa các đơn thuộc trang cần lấy.

## 6. Bảng độ phức tạp

| Trường hợp | Thời gian | Bộ nhớ phụ |
|---|---|---|
| Trước khi sửa | O(n + size) | O(n) |
| Sau khi sửa | O(size) | O(size) |
