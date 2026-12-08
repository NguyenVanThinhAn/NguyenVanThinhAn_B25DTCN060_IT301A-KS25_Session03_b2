"""Nghiệp vụ kho sách của nhà sách Fahasa chi nhánh Nguyễn Huệ.

Mỗi đầu sách là một list: [mã sách, tên sách, số cuốn tồn, giá bán (đồng)].
"""

SAMPLE_BOOKS = [
    ["FB001", "Đắc Nhân Tâm", 12, 86000],
    ["FB002", "Nhà Giả Kim", 25, 79000],
    ["FB003", "Tuổi Trẻ Đáng Giá Bao Nhiêu", 8, 90000],
    ["FB004", "Cây Cam Ngọt Của Tôi", 25, 108000],
    ["FB005", "Mắt Biếc", 4, 110000],
]


def make_books():
    """Có sẵn. Trả về bản sao kho sách mẫu."""
    return [book[:] for book in SAMPLE_BOOKS]


def money(amount):
    """Có sẵn. 1250000 -> "1.250.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def format_book(book):
    """Có sẵn. "FB001 | Đắc Nhân Tâm | tồn 12 | 86.000đ"."""
    return f"{book[0]} | {book[1]} | tồn {book[2]} | {money(book[3])}"


def parse_positive(text, message):
    """Có sẵn. Đổi chuỗi thành số nguyên dương; sai (rỗng, chữ, số thực, 0, âm) báo ValueError(message)."""
    text = text.strip()
    if not text.isdigit() or int(text) == 0:
        raise ValueError(message)
    return int(text)


def stock_summary(books):
    """Trả về bộ (số đầu sách, tổng số cuốn tồn, tổng giá trị tồn = tổng số cuốn × giá của từng đầu sách)."""
    total_titles = len(books)
    total_qty = 0
    total_value = 0

    for i in range(len(books)):
        total_qty += books[i][2]
        total_value += books[i][2] * books[i][3]

    return total_titles, total_qty, total_value


def find_book(books, code):
    """Đầu sách có mã code (không phân biệt hoa thường, bỏ khoảng trắng hai đầu) hoặc None."""
    idx = None
    target_code = code.strip().upper()

    for i in range(len(books)):
        if books[i][0].upper() == target_code:
            idx = i
            break

    if idx == None:
        return None
    return books[idx]


def add_stock(book, qty_text):
    """Cộng thêm số cuốn vào đầu sách đã có, trả về số tồn mới.
    Số lượng sai báo ValueError("Số lượng phải là số nguyên dương")."""
    qty = parse_positive(qty_text, "Số lượng phải là số nguyên dương")
    book[2] += qty
    return book[2]


def add_book(books, code, title, price_text, qty_text):
    """Thêm đầu sách mới vào cuối kho, trả về đầu sách mới. Lỗi (kho giữ nguyên):
    "Mã sách không được để trống", "Mã sách <MÃ> đã có trong kho", "Tên sách không được để trống",
    "Giá bán phải là số nguyên dương", "Số lượng phải là số nguyên dương"."""
    clean_code = code.strip().upper()
    if not clean_code:
        raise ValueError("Mã sách không được để trống")

    existing_book = find_book(books, clean_code)
    if existing_book:
        raise ValueError(f"Mã sách {clean_code} đã có trong kho")

    clean_title = title.strip()
    if not clean_title:
        raise ValueError("Tên sách không được để trống")

    price = parse_positive(price_text, "Giá bán phải là số nguyên dương")
    qty = parse_positive(qty_text, "Số lượng phải là số nguyên dương")

    new_book = [clean_code, clean_title, qty, price]
    books.append(new_book)
    return new_book


def sell_book(books, code, qty_text):
    """Bán qty cuốn, trả về đầu sách sau khi bán. Lỗi (kho giữ nguyên): "Mã sách <MÃ> không có trong kho",
    "Số lượng phải là số nguyên dương", "Không đủ sách: còn <n> cuốn"."""
    clean_code = code.strip().upper()
    book = find_book(books, clean_code)
    if not book:
        raise ValueError(f"Mã sách {clean_code} không có trong kho")

    qty = parse_positive(qty_text, "Số lượng phải là số nguyên dương")
    if qty > book[2]:
        raise ValueError(f"Không đủ sách: còn {book[2]} cuốn")

    book[2] -= qty
    return book


def top_stock(books, k):
    """List k đầu sách tồn nhiều nhất, nhiều trước; bằng nhau thì giữ thứ tự trong kho; không làm đổi thứ tự của books."""
    if k <= 0 or len(books) == 0:
        return []

    top_books = []
    for i in range(len(books)):
        current_book = books[i]
        if len(top_books) < k:
            top_books.append(current_book)
            j = len(top_books) - 1
            while j > 0 and top_books[j][2] > top_books[j - 1][2]:
                temp = top_books[j]
                top_books[j] = top_books[j - 1]
                top_books[j - 1] = temp
                j -= 1
        elif current_book[2] > top_books[k - 1][2]:
            top_books[k - 1] = current_book
            j = k - 1
            while j > 0 and top_books[j][2] > top_books[j - 1][2]:
                temp = top_books[j]
                top_books[j] = top_books[j - 1]
                top_books[j - 1] = temp
                j -= 1

    return top_books
