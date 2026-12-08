# Phân tích và thiết kế: quầy thuốc Long Châu

## 1. Input / Output

- **Chức năng 1 (Xem quầy thuốc):**
  - Input: Không nhập gì.
  - Output hợp lệ: In từng dòng thuốc `<i>. <mã> | <tên> | <số hộp> hộp` và dòng cuối `Đang lưu <size>/<capacity> ô, đã chép <copies> lần`.
  - Bẫy: Chỉ lấy `size` phần tử đang lưu, bỏ qua các ô trống (`None`) phía sau.

- **Chức năng 2 (Nhập thuốc):**
  - Input: Mã thuốc (`str`), Tên thuốc (`str`), Số hộp (`str`).
  - Output hợp lệ: Nếu mã mới thì in `Đã thêm mới <mã>: còn <n> hộp.`; nếu mã đã có thì cộng dồn và in `Đã cộng thêm <mã>: còn <n> hộp.`.
  - Bẫy:
    - Mã sai dạng: `Lỗi: Mã thuốc phải có dạng LC và 3 chữ số`
    - Số hộp không phải số nguyên dương: `Lỗi: Số hộp phải là số nguyên dương`
    - Tên trống khi thêm mã mới: `Lỗi: Tên thuốc không được để trống`

- **Chức năng 3 (Tra cứu thuốc):**
  - Input: Mã thuốc (`str`).
  - Output hợp lệ: Có thuốc in `Vị trí <i>: <tên>, còn <n> hộp (so sánh <k> mã).`; không có in `Không có thuốc này (so sánh <k> mã).`.
  - Bẫy: Nhập chữ thường hoặc dư khoảng trắng hai đầu vẫn tìm được bình thường, không làm thay đổi quầy.

- **Chức năng 4 (Bán thuốc):**
  - Input: Mã thuốc (`str`), Số hộp (`str`).
  - Output hợp lệ: `Đã bán <mã>: còn <n> hộp.`
  - Bẫy:
    - Mã không có trên quầy: `Lỗi: Không có thuốc <MÃ>`
    - Số hộp sai: `Lỗi: Số hộp phải là số nguyên dương`
    - Bán nhiều hơn số hộp hiện có: `Lỗi: Không đủ hàng: còn <n> hộp`

- **Chức năng 5 & Menu sai:**
  - Input: Lựa chọn (`str`).
  - Chọn `5`: In `Đã đóng quầy. Chúc sức khỏe!` và thoát.
  - Nhập khác `1` đến `5`: In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 2. Luồng chương trình

- Bước 1: Gọi `make_shelf()` để tạo sẵn quầy có 3 thuốc mẫu (`size = 3`, `capacity = 4`, `copies = 0`).
- Bước 2: Chạy vòng lặp hiển thị menu 5 chức năng và đọc lựa chọn của người dùng.
- Bước 3: Kiểm tra lựa chọn:
  - Chọn `1`: Lấy danh sách thuốc qua `items()` và in ra màn hình cùng số ô đang dùng.
  - Chọn `2`: Đọc mã, tên, số hộp và gọi `receive()`. Nếu thêm mới mà mảng đầy (`size == capacity`) thì gấp đôi `capacity`, chép dữ liệu sang mảng mới và cộng vào `copies`. Lỗi thì in thông báo lỗi, giữ nguyên quầy.
  - Chọn `3`: Đọc mã, đặt `checks = 0`, gọi `find()` để tìm từ đầu đến cuối mảng rồi in vị trí và số lần so sánh.
  - Chọn `4`: Đọc mã và số hộp, gọi `sell()` để kiểm tra và trừ số hộp. Nếu lỗi thì in thông báo lỗi, quầy giữ nguyên.
  - Chọn `5`: Chào tạm biệt và kết thúc vòng lặp. Nhập sai thì báo chọn lại.

## 3. Mảng động khi thêm 1 đến 9 thuốc

Bắt đầu từ mảng rỗng (`size = 0`, `capacity = 1`, `copies = 0`):

- Lần 1: `size = 1`, `capacity = 1`, `copies = 0`
- Lần 2: `size = 2`, `capacity = 2`, `copies = 1` (chép 1 phần tử cũ)
- Lần 3: `size = 3`, `capacity = 4`, `copies = 3` (chép thêm 2 phần tử)
- Lần 4: `size = 4`, `capacity = 4`, `copies = 3`
- Lần 5: `size = 5`, `capacity = 8`, `copies = 7` (chép thêm 4 phần tử)
- Lần 6: `size = 6`, `capacity = 8`, `copies = 7`
- Lần 7: `size = 7`, `capacity = 8`, `copies = 7`
- Lần 8: `size = 8`, `capacity = 8`, `copies = 7`
- Lần 9: `size = 9`, `capacity = 16`, `copies = 15` (chép thêm 8 phần tử)

- **Tổng số lần chép khi thêm $n$ thuốc:** Khoảng dưới $2n$ lần (cụ thể với 9 thuốc là $1 + 2 + 4 + 8 = 15$ lần).
- **Vì sao thêm vào cuối vẫn nhanh tính trung bình:** Hầu hết các lần thêm chỉ gán thẳng vào ô trống có sẵn ở cuối mảng (mất 1 bước). Việc tạo mảng mới và chép lại chỉ xảy ra ở các mốc lũy thừa của 2 (1, 2, 4, 8, 16...), nên chia đều chi phí cho toàn bộ quá trình thì trung bình mỗi lần thêm vẫn chỉ mất $O(1)$.

## 4. Tìm theo mã và Big-O

Số lần so sánh của `find` khi quầy có $n$ thuốc:
- Mã ở **đầu**: **1** lần.
- Mã ở **cuối**: **$n$** lần.
- Mã **không có**: **$n$** lần.

Độ phức tạp Big-O của các thao tác:
- `append` (không đổi vùng): $O(1)$ vì chỉ gán trực tiếp phần tử vào vị trí `size` ở cuối mảng.
- `append` (khi đổi vùng): $O(n)$ cho riêng lần đó vì phải tạo mảng mới gấp đôi và chép lại $n$ thuốc cũ (tính trung bình/khấu hao vẫn là $O(1)$).
- `find`: $O(n)$ vì phải duyệt lần lượt từng thuốc từ đầu đến cuối mảng để so sánh mã.
- `items`: $O(n)$ vì phải duyệt qua đúng `size` phần tử đang lưu để tạo list mới trả về.