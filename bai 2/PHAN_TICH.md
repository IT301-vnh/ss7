# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

Lộ trình là list chuỗi tên điểm dừng, thứ tự list chính là thứ tự đi. Vị trí nhập từ 1, chỉ số Python từ 0. Các hàm nghiệp vụ sửa chính list, trả kết quả hoặc phát sinh ValueError; main.py chịu trách nhiệm nhập, in và bắt lỗi.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem | Không | `1. Kho Quận 1 -> 2. Chợ Bến Thành -> ...` | `Lộ trình rỗng.` nếu không có điểm |
| 2. Chèn | pos (int), name (str) | `Đã chèn vào vị trí <i> (dịch <k> điểm).` | `Lỗi: Vị trí phải từ 1 đến <n+1>`; `Lỗi: Vị trí phải là số nguyên`; `Lỗi: Tên điểm dừng phải có từ 1 đến 40 ký tự` |
| 3. Xóa | pos (int) | `Đã xóa <tên> (dịch <k> điểm).` | `Lỗi: Vị trí phải từ 1 đến <n>` (n=0 nếu rỗng); `Lỗi: Vị trí phải là số nguyên` |
| 4.1 Đảo | Không | `Đã đảo ngược (<s> lần đổi chỗ).` | List rỗng hoặc một phần tử: 0 lần đổi chỗ |
| 4.2 Xoay | k (int) | `Đã xoay (<s> lần đổi chỗ).` | `Lỗi: Vị trí phải từ 1 đến <n>`; `Lỗi: Vị trí phải là số nguyên` |
| 4. Menu phụ | Lựa chọn (str) | Thực hiện đảo hoặc xoay | `Lựa chọn không hợp lệ.` |
| 5. Thoát | Không | `Chúc tài xế giao hàng thuận lợi!` | Không |
| Menu chính sai | Lựa chọn (str) | Không | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Bẫy dữ liệu:

- Chèn ở đầu dịch n điểm, cuối dịch 0; xóa đầu dịch n-1, cuối dịch 0. Chèn vào list rỗng chỉ hợp lệ ở vị trí 1.
- Chèn phải dịch từ cuối về đầu; xóa phải dịch từ đầu đoạn cần dịch về cuối để tránh ghi đè phần tử chưa đọc.
- Xoay k=1 giữ nguyên (0 lần đổi chỗ do tối ưu); k=n đưa điểm cuối lên đầu, giữ thứ tự các điểm còn lại. List rỗng không có vị trí xoay hợp lệ.
- Với 200.000 điểm, k=100001, xoay 200.000 lần đổi chỗ, điểm đầu mới là điểm cũ ở chỉ số 100000, điểm cuối mới ở chỉ số 99999; thuật toán O(n).
- Kiểm tra vị trí và tên trước khi thay đổi list. Dữ liệu sai được bắt và menu tiếp tục.

## 2. Luồng chương trình

```text
route = make_route()
Lặp:
    In menu, đọc lựa chọn
    Thử:
        1: In lộ trình theo thứ tự
        2: Đọc vị trí, đọc tên, gọi insert_stop, in số điểm dịch
        3: Đọc vị trí, gọi remove_stop, in tên và số điểm dịch
        4: In menu phụ, đọc lựa chọn
            1: reverse_route, in số lần đổi chỗ
            2: Đọc k, rotate_route, in số lần đổi chỗ
            Khác: báo lựa chọn không hợp lệ
        5: In lời chào và kết thúc
        Khác: báo lựa chọn menu chính không hợp lệ
    Nếu ValueError: in Lỗi: <thông báo> rồi quay lại menu
    Nếu hết dữ liệu nhập (EOF): kết thúc
```

Hàm insert_stop: kiểm tra pos và tên, append một ô cuối, duyệt i từ n giảm tới pos, gán route[i] = route[i-1], tăng số điểm dịch, gán tên mới ở pos-1.

Hàm remove_stop: kiểm tra pos, lưu tên cần xóa, duyệt i từ pos-1 tới n-2, gán route[i] = route[i+1], tăng số điểm dịch, pop() ô cuối, trả tên và số điểm dịch.

Hàm reverse_range: trong khi i < j, đổi hai phần tử, tăng bộ đếm, i tăng 1 và j giảm 1. reverse_route gọi reverse_range trên toàn list.

## 3. Số điểm phải dịch

Với n điểm ban đầu và vị trí p (đánh số từ 1); ở giữa chọn p gần n/2, hợp lệ cho từng thao tác.

| Thao tác | Vị trí 1 | Giữa | Cuối | Big-O |
|---|---:|---:|---:|---|
| Chèn | n | n-p+1 | 0 (p=n+1) | O(n) xấu nhất; O(1) khấu hao ở cuối |
| Xóa | n-1 | n-p | 0 (p=n) | O(n) xấu nhất; O(1) khấu hao ở cuối |

Ví dụ n=5, p=3: chèn dịch 3 điểm, xóa dịch 2 điểm. Chèn p=2 dịch 4 điểm đúng màn hình mẫu. Không tính gán tên mới, append hay pop là một lần dịch. Các thuật toán dùng số biến phụ cố định, O(1) không gian phụ ở cấp thuật toán; list có thể tự cấp phát lại bộ nhớ khi tăng/giảm kích thước.

## 4. Xoay bằng ba lần đảo

Ký hiệu A=Kho Quận 1, B=Chợ Bến Thành, C=Nhà thờ Đức Bà, D=Landmark 81, E=Thảo Điền. Với k=3, chỉ số bắt đầu là 2.

| Bước | Đoạn đảo (index gồm hai đầu) | Lộ trình sau bước | Số lần đổi chỗ |
|---|---|---|---:|
| Ban đầu | - | A B C D E | 0 |
| Đảo đoạn đầu | 0..1 | B A C D E | 1 |
| Đảo đoạn sau | 2..4 | B A E D C | 1 |
| Đảo cả list | 0..4 | C D E A B | 2 |
| Tổng | | | 4 |

Gọi X là đoạn k-1 điểm đầu, Y là đoạn n-k+1 điểm còn lại. Ban đầu XY, đảo hai đoạn cho X^R Y^R, đảo toàn bộ cho YX. Vì đảo hai lần từng đoạn phục hồi thứ tự trong đoạn, kết quả đúng là chuyển đoạn đầu xuống cuối, không đảo thứ tự nội bộ.

Số lần đổi chỗ (k>1): floor((k-1)/2) + floor((n-k+1)/2) + floor(n/2). Nếu n lẻ thì bằng n-1; nếu n chẵn, bằng n khi cả hai đoạn chẵn, và n-1 khi cả hai đoạn lẻ. Với k=1, trả 0 ngay vì không cần thay đổi. Đảo toàn list riêng lẻ dùng floor(n/2) lần đổi chỗ.

Xoay dùng thời gian O(n), bộ nhớ phụ O(1) do chỉ dùng chỉ số và bộ đếm, không tạo list mới. Cách cắt lát ghép hai đoạn cũng O(n) thời gian nhưng O(n) bộ nhớ phụ để chứa phần tử trong list mới. Xem lộ trình dùng O(n) lượt duyệt và bộ nhớ cho chuỗi hiển thị.

## 5. Kiểm tra

Chạy `python kiem_tra.py`. Bản triển khai đạt 6/6 mục với bộ kiểm tra gốc (SHA blob 0b8e0843fa4f8cc15a873da93c94e18a5411eb89). Phép đo riêng xoay 200.000 điểm trên môi trường kiểm tra mất khoảng 0,020 giây (không tính tạo dữ liệu); thời gian có thể thay đổi tùy máy.

Quyết định triển khai: dùng `Lộ trình rỗng.` cho màn hình xem khi list rỗng vì đề không quy định chính xác câu này; tối ưu k=1 trả 0; giữ nguyên hàm check_name và make_route có sẵn, không dùng cắt lát trong các hàm thao tác.
