# Phân tích và thiết kế: kho sách Fahasa

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (Xem kho sách) | Không nhập dữ liệu | In từng đầu sách kèm STT và `Tổng: <a> đầu sách, <b> cuốn, trị giá <c>` | Kho rỗng (`len(books) == 0`): in `Kho sách đang trống.` |
| 2 (Nhập sách) | `mã sách` (`str`); nếu đã có nhập `số lượng` (`str`); nếu mới nhập `tên sách` (`str`), `giá bán` (`str`), `số lượng` (`str`) | Mã đã có: `Mã đã có: <tên> (tồn <n>).` và `Đã cộng thêm sách. Tồn mới: <m>.`; Mã mới: `Đã thêm sách mới <MÃ>. Kho có <n> đầu sách.` | `Lỗi: Mã sách không được để trống`, `Lỗi: Tên sách không được để trống`, `Lỗi: Giá bán phải là số nguyên dương`, `Lỗi: Số lượng phải là số nguyên dương` (kho giữ nguyên) |
| 3 (Bán sách) | `mã sách` (`str`), `số lượng bán` (`str`) | `Đã bán. <tên sách> còn <n> cuốn.` | `Lỗi: Mã sách <MÃ> không có trong kho`, `Lỗi: Số lượng phải là số nguyên dương`, `Lỗi: Không đủ sách: còn <n> cuốn` (tồn giữ nguyên) |
| 4 (Top 3 tồn nhiều nhất) | Không nhập dữ liệu | `Top 3 sách tồn nhiều nhất:` và tối đa 3 dòng có STT (nhiều trước, bằng nhau giữ thứ tự trong kho) | Kho rỗng: `Kho sách đang trống.` |
| Menu (1-5) | `lựa chọn` (`str`) | Chạy chức năng `1`–`4`; chọn `5` in `Đã đóng sổ kho. Hẹn gặp lại!` và thoát | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và hỏi lại |

## 2. Luồng chương trình

1. Khởi tạo kho ban đầu `books = make_books()`.
2. Lặp `while True`:
   - Gọi `show_menu()` và đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
   - `1`: gọi `show_books(books)` (dùng `format_book` và `stock_summary`).
   - `2`: gọi `receive_menu(books)` (gọi `find_book` kiểm tra mã; có thì gọi `add_stock`, chưa có thì gọi `add_book` trong `try ... except ValueError`).
   - `3`: gọi `sell_menu(books)` (gọi `sell_book` trong `try ... except ValueError`).
   - `4`: gọi `top_menu(books)` (gọi `top_stock(books, 3)` và in kết quả).
   - `5`: in `Đã đóng sổ kho. Hẹn gặp lại!` rồi `break`.
   - Khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và lặp lại.

## 3. Top 3 và thứ tự của kho; bộ nhớ phụ

- **Vì sao không được sắp xếp thẳng trên `books`:** Sắp xếp trực tiếp làm thay đổi thứ tự gốc của kho sách (ví dụ `FB001` đang đứng đầu kho bị đẩy ra sau `FB002`, `FB004`), vi phạm yêu cầu giữ nguyên thứ tự nhập kho và làm sai các thao tác/hiển thị sau đó.
- **Bộ nhớ phụ theo `n`:** Thuật toán chỉ tạo một danh sách `top_books` chứa tối đa `k` phần tử (với `k = 3`), nên bộ nhớ phụ là $O(k)$ (tức $O(1)$ theo `n`, không phụ thuộc vào số đầu sách `n` trong kho).

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1. Xem kho sách (`stock_summary` / `show_books`) | $O(n)$ | Duyệt qua toàn bộ `n` đầu sách một lần để cộng số cuốn, tính tổng giá trị và in ra. |
| 2. Nhập sách (`find_book` + `add_stock` / `add_book`) | $O(n)$ | Phải gọi `find_book` duyệt tối đa `n` đầu sách để tìm/kiểm tra trùng mã; cộng tồn hoặc `append` là $O(1)$. |
| 3. Bán sách (`sell_book`) | $O(n)$ | Phải gọi `find_book` duyệt tối đa `n` đầu sách để tìm sách cần bán trước khi trừ tồn ($O(1)$). |
| 4. Top 3 tồn nhiều nhất (`top_stock`) | $O(n)$ (tổng quát $O(n \cdot k)$) | Duyệt qua `n` đầu sách; với mỗi đầu sách chỉ chèn/đổi chỗ trong danh sách tối đa `k = 3` phần tử nên mỗi bước tốn $O(k) = O(1)$. |
