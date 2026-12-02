# Phân tích và thiết kế: kiểm tra voucher Lazada

## 1. Input / Output

| Chức năng          | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| -------------------- | ----------------------- | ---------------------------- | --------------------------- |
| Xem lô              | int                     | list[k]                      | str                         |
| Phát Voucher        | str, int                | str                          | str                         |
| Kiểm tra mã trùng | int                     | str                          | str                         |
| Đo hiệu năng      | int                     | list[str]                    | str                         |
| Thoát               |                         | str                          |                             |

## 2. Luồng chương trình

Tạo lô mẫu -> Hiện menu cho người dùng chọn, nhập lựa chọn, gọi chức năng tương ứng, gọi hàm để thực hiện chức năng tương ứng, nếu có lỗi thì sẽ báo lỗi khi dữ liệu sai -> Thoát khỏi chương trình khi người dùng chọn 5

## 3. Hai giải pháp tìm mã trùng

### Giải pháp 1:

+ Với mỗi mã ta sẽ đi đếm các mã đã lặp lại trong cả vòng lặp, giữ mã có số lần lặp 2 lần đổ lên và sắp xếp lại

### Giải pháp 2: Duyệt lô một lần đếm bằng dictionary, lọc mã trùng rồi sắp xếp lại mã

## 4. So sánh

| Tiêu chí                 | Giải pháp 1               | Giải pháp 2                                       |
| -------------------------- | --------------------------- | --------------------------------------------------- |
| Tốc độ (Big-O, số đo) | O(n^2)                      | O(n)                                                |
| Bộ nhớ phụ              | O(n)                        | O(nlogn)                                            |
| Độ dễ đọc             | Dễ đọc                   | Khó đọc hơn                                     |
| Dễ bảo trì              | Khó để bảo trì được | Bảo trì tốt hơn                                 |
| Phù hợp lô 200.000 mã  | Không phù hợp được    | Phù hợp với tất cả các dạng40.98819987848401 |

Phiên bản Python, máy đo:

| n     | Giải pháp 1 (ms)  | Giải pháp 2 (ms)   |
| ----- | ------------------- | -------------------- |
| 1.000 | 40.98819987848401   | 0.16110017895698547  |
| 2.000 | 159.44190020672977  | 0.31160004436969757  |
| 4.000 | 942.1377999242395   | 5.2939001470804214   |

Lựa chọn và lý do:

+ Ta nên lựa chọn giải pháp 2 vì nếu sau này với dữ liệu của mã voucher càng nhiều thì phải cần tối ưu được mặt thời gian để xem mã giảm giá đang bị trùng
