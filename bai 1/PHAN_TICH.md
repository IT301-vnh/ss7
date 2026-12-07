# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output

Mỗi đơn có cấu trúc `[mã đơn, trạng thái, số tiền]`, trong đó mã là chuỗi dạng PC và 4 chữ số ASCII, trạng thái là `MOI` hoặc `HUY`, số tiền là số nguyên dương (đồng). Danh sách ban đầu được tạo bằng `make_orders()` và có 9 đơn. Các hàm nghiệp vụ nhận dữ liệu qua tham số, trả kết quả hoặc ném `ValueError`; chỉ `main.py` thực hiện nhập/xuất.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách | Lựa chọn `1` (str), danh sách đơn hiện tại | `<i>. <mã> \| <trạng thái> \| <tiền>`; `Tổng: <n> đơn` | Rỗng: `Chưa có đơn nào.`; một đơn: in đúng một dòng đơn và tổng 1 |
| 2. Nhận đơn | Mã đơn (str), số tiền (str) | `Đã nhận đơn <MÃ>.`; thêm `[MÃ, MOI, số tiền]` vào cuối | `Lỗi: Mã đơn phải có dạng PC và 4 chữ số`; `Lỗi: Số tiền phải là số nguyên dương` |
| 3. Hủy đơn | Mã đơn (str) | `Đã hủy <k> đơn.`; đổi tất cả đơn MOI cùng mã thành HUY | `Lỗi: Không có đơn <MÃ> đang chờ` nếu không tìm thấy đơn MOI, kể cả khi danh sách rỗng hoặc tất cả đơn cùng mã đã hủy |
| 4.1. Bỏ đơn hủy | Lựa chọn phụ `1` (str), danh sách hiện tại | `Đã bỏ <k> đơn hủy. Còn <n> đơn.` | Rỗng: k = n = 0; giữ nguyên thứ tự các đơn MOI; 200.000 đơn được xử lý tuyến tính |
| 4.2. Gộp đơn trùng | Lựa chọn phụ `2` (str), danh sách hiện tại | `Đã gộp <k> đơn trùng. Còn <n> đơn.` | A, B, A: không gộp; rỗng hoặc một đơn: k = 0; chỉ giữ đơn đầu mỗi nhóm cùng mã liền nhau |
| 4.3. Đảo thứ tự | Lựa chọn phụ `3` (str), danh sách hiện tại | `Đã đảo thứ tự danh sách.` | Rỗng hoặc một đơn: giữ nguyên; không phát sinh lỗi |
| 5. Thoát | Lựa chọn `5` (str) | `Đã chốt danh sách đơn. Tạm biệt!` | Kết thúc vòng lặp |
| Menu không hợp lệ | Chuỗi ngoài các lựa chọn cho phép | Không thay đổi dữ liệu | Menu chính: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`; menu phụ: `Lựa chọn không hợp lệ.` |

### Hợp đồng các hàm nghiệp vụ

| Hàm | Kết quả trả về | Độ phức tạp thời gian |
|---|---|---|
| `add_order(orders, code, amount_text)` | Đơn vừa thêm; ValueError nếu dữ liệu sai | O(1) trung bình theo số đơn (append amortized); kiểm tra chuỗi theo độ dài đầu vào |
| `cancel_order(orders, code)` | Số đơn chuyển sang HUY; ValueError nếu bằng 0 | O(n) |
| `compact(orders)` | `(số đơn MOI, số lần gán vào các ô list)`; không đổi độ dài | O(n) |
| `drop_cancelled(orders)` | Số đơn đã bỏ | O(n) |
| `merge_duplicates(orders)` | Số đơn trùng đã bỏ | O(n) |
| `reverse_in_place(orders)` | None; thay đổi list tại chỗ | O(n) |

Mã đơn được bỏ khoảng trắng hai đầu và chuyển thành chữ hoa. Cho phép nhận nhiều đơn cùng mã vì đề mô phỏng việc gửi trùng. Gộp dựa trên mã, không dựa trên trạng thái hoặc số tiền, giữ nguyên toàn bộ thông tin đơn đầu nhóm. Các thao tác độc lập theo thứ tự nhân viên chọn.

## 2. Luồng chương trình

```text
Bắt đầu
  orders = make_orders()
  Lặp:
    In menu chính
    Đọc lựa chọn
    Nếu 1: in danh sách và tổng số đơn
    Nếu 2: đọc cả mã và số tiền; kiểm tra, thêm vào cuối
    Nếu 3: đọc mã; hủy tất cả đơn MOI cùng mã
    Nếu 4:
      In menu phụ, đọc lựa chọn
      1: compact rồi xóa đuôi
      2: dồn đại diện mỗi nhóm trùng rồi xóa đuôi
      3: hoán đổi hai đầu vào giữa
      Khác: in thông báo menu phụ không hợp lệ
    Nếu 5: in lời chào và thoát vòng lặp
    Khác: in thông báo menu chính không hợp lệ
    Nếu ValueError: in "Lỗi: " + nội dung lỗi, quay lại menu
Kết thúc
```

### Thuật toán compact (hai chỉ số)

```text
write = 0; assigns = 0
Với read từ 0 đến n - 1:
    Nếu orders[read] là MOI:
        Nếu read khác write:
            Hoán đổi orders[write] và orders[read]
            assigns += 2
        write += 1
Trả về (write, assigns)
```

Bất biến: trước mỗi lần đọc, đoạn `[0, write)` gồm đúng các đơn MOI đã gặp theo thứ tự gốc; đoạn `[write, read)` chỉ gồm đơn HUY. Nếu đơn đang đọc là MOI và read khác write, ô write chứa một đơn HUY, nên hoán đổi không làm mất đơn nào. Mỗi lần hoán đổi ghi vào hai ô list, tính là hai lần gán. Không tính các phép gán biến chỉ số hoặc biến đếm. Khi read = write không cần tự gán.

### Các thuật toán còn lại

- Bỏ đơn hủy: lưu độ dài ban đầu, gọi compact, xóa đoạn đuôi `del orders[kept:]` một lần, trả về số phần tử đã xóa.
- Gộp đơn trùng: duyệt read từ trái qua phải; write chỉ vị trí ghi đại diện tiếp theo. Nếu write = 0 hoặc mã đang đọc khác mã ở write - 1 thì giữ đơn, ghi khi cần và tăng write. Xóa đuôi một lần. Nhờ chỉ so với đại diện cuối cùng, A, B, A vẫn là ba nhóm khác nhau.
- Đảo thứ tự: left = 0, right = n - 1. Khi left < right, hoán đổi hai ô rồi tăng left, giảm right. Không tạo danh sách đảo mới. Rỗng hoặc một đơn không vào vòng lặp.

## 3. Chạy tay compact

Dùng dữ liệu gốc của `SAMPLE`. Viết tắt `1` = PC1001, `2` = PC1002, ..., `6` = PC1006. Hai đơn hủy là 2 và 4; các đơn khác là MOI. Các bản trùng mã được giữ theo thứ tự xuất hiện. Chỉ số bắt đầu từ 0.

Ban đầu: `[1, 2, 3, 3, 4, 5, 5, 5, 6]`, write = 0, assigns = 0.

| Chỉ số đọc | Chỉ số ghi trước → sau | Trạng thái đọc | Danh sách mã sau bước | Số lần gán bước này | Tổng số lần gán |
|---:|---|---|---|---:|---:|
| 0 | 0 → 1 | MOI | `[1, 2, 3, 3, 4, 5, 5, 5, 6]` | 0 | 0 |
| 1 | 1 → 1 | HUY | `[1, 2, 3, 3, 4, 5, 5, 5, 6]` | 0 | 0 |
| 2 | 1 → 2 | MOI | `[1, 3, 2, 3, 4, 5, 5, 5, 6]` | 2 | 2 |
| 3 | 2 → 3 | MOI | `[1, 3, 3, 2, 4, 5, 5, 5, 6]` | 2 | 4 |
| 4 | 3 → 3 | HUY | `[1, 3, 3, 2, 4, 5, 5, 5, 6]` | 0 | 4 |
| 5 | 3 → 4 | MOI | `[1, 3, 3, 5, 4, 2, 5, 5, 6]` | 2 | 6 |
| 6 | 4 → 5 | MOI | `[1, 3, 3, 5, 5, 2, 4, 5, 6]` | 2 | 8 |
| 7 | 5 → 6 | MOI | `[1, 3, 3, 5, 5, 5, 4, 2, 6]` | 2 | 10 |
| 8 | 6 → 7 | MOI | `[1, 3, 3, 5, 5, 5, 6, 2, 4]` | 2 | 12 |

Kết quả `compact(orders)` trả `(7, 12)`. List vẫn có 9 đơn, 7 đơn MOI nằm đầu theo thứ tự cũ, 2 đơn HUY nằm cuối. Sau `del orders[7:]`, danh sách còn `[1, 3, 3, 5, 5, 5, 6]` và số đơn bị bỏ là 2.

## 4. remove trong vòng lặp và dồn tại chỗ

Gọi n là số đơn ban đầu, h là số đơn hủy.

| Cách | Số phần tử bị dịch | Big-O thời gian (xấu nhất) |
|---|---|---|
| remove trong vòng lặp | Mỗi lần xóa ở vị trí i có thể dịch toàn bộ các phần tử phía sau. Nếu xóa h đơn đầu: `(n-1) + (n-2) + ... + (n-h)` lần dịch | O(nh), có thể là O(n²) |
| Dồn tại chỗ | Không dịch cả đoạn sau mỗi lần gặp HUY; mỗi đơn MOI cần chuyển vị trí nhiều nhất một lần, mỗi lần hoán đổi ghi hai ô. Xóa đuôi một lần, không phải dịch các đơn còn lại | O(n) |

`remove` còn phải tìm vị trí của phần tử. Nếu vừa duyệt trực tiếp list vừa xóa, các chỉ số thay đổi và có thể bỏ sót đơn hủy liền nhau. Kể cả khi khắc phục việc bỏ sót, chi phí dịch phần tử vẫn lớn.

Với 9 đơn mẫu, xóa PC1002 ở chỉ số 1 phải dịch 7 ô; xóa PC1004 tiếp theo phải dịch 4 ô, tổng 11 lần dịch (chưa kể tìm kiếm). Compact thực hiện 12 lần gán do giữ lại cả đơn hủy ở cuối, nhưng chi phí luôn tuyến tính; số liệu nhỏ không nhất thiết ít phép ghi hơn remove.

Với 200.000 đơn, nếu MOI và HUY xen kẽ bắt đầu bằng MOI, xóa 100.000 đơn HUY lần lượt phải dịch 199.998 + 199.996 + ... + 0 = 9.999.900.000 ô. Compact chỉ cần 200.000 lượt đọc, 99.999 hoán đổi (199.998 lần gán), rồi xóa phần đuôi một lần.

`del orders[k:]` không tạo một list kết quả mới, giữ nguyên đối tượng list. Vì phần bị xóa nằm cuối nên không phải dịch phần tử còn giữ; việc giải phóng các tham chiếu ở đuôi có thể tốn O(n-k), vẫn chỉ là O(n) cộng với lượt dồn. Các vòng lặp thuật toán dùng O(1) biến phụ. Lưu ý triển khai CPython có thể sử dụng bộ đệm tham chiếu tạm khi xóa một lát cắt lớn; không nên diễn giải O(1) bộ nhớ phụ của thuật toán là cam kết tuyệt đối về bộ nhớ nội bộ của Python.

## 5. Kiểm thử

Chạy `python kiem_tra.py` trong thư mục bài. Kết quả thực tế: 7/7 mục đạt, gồm cả dữ liệu lớn trong giới hạn 2 giây và kiểm tra CLI. Đo riêng một lần bỏ 100.000 đơn HUY trong danh sách 200.000 đơn xen kẽ trên môi trường kiểm thử: khoảng 0,026 giây (không tính tạo dữ liệu; thời gian phụ thuộc máy).

Bộ kiểm tra gốc được giữ nguyên, không chỉnh sửa. Thông báo nhận đơn thành công được chọn là `Đã nhận đơn <MÃ>.` vì bộ khung và các dòng kiểm tra không quy định câu này.
