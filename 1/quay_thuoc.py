"""Nghiệp vụ quầy thuốc Long Châu: danh sách thuốc trên quầy lưu bằng mảng động tự cài.

Mỗi phần tử là một list [mã thuốc, tên thuốc, số hộp]. Lớp DrugArray dùng _data = [None] * capacity như vùng lưu trữ
có số ô cố định: chỉ đọc, gán theo chỉ số; đầy thì tạo vùng gấp đôi và chép sang (đếm vào copies).
"""


class DrugArray:
    """Mảng động chứa thuốc trên quầy: capacity ban đầu 1, gấp đôi khi đầy, không thu gọn."""

    def __init__(self):
        self._capacity = 1
        self._size = 0
        self._data = [None] * self._capacity
        self.copies = 0                          # số phần tử đã chép khi đổi vùng lưu trữ
        self.checks = 0                          # số lần so sánh mã khi tìm

    def size(self):
        """Có sẵn. Số thuốc đang lưu."""
        return self._size

    def capacity(self):
        """Có sẵn. Số ô của vùng lưu trữ hiện tại."""
        return self._capacity

    def get(self, i):
        """Có sẵn. Phần tử tại chỉ số i (0 đến size() - 1); sai báo IndexError("Chỉ số ngoài phạm vi phần tử")."""
        if type(i) is not int or not 0 <= i < self._size:
            raise IndexError("Chỉ số ngoài phạm vi phần tử")
        return self._data[i]

    def _resize(self, new_capacity):
        """Tạo vùng lưu trữ mới có kích thước new_capacity và chép từng phần tử hiện có sang."""
        new_data = [None] * new_capacity
        index = 0
        # Chỉ chép đúng _size phần tử hợp lệ theo chỉ số, bỏ qua các ô trống
        while index < self._size:
            new_data[index] = self._data[index]
            self.copies += 1
            index += 1
        self._data = new_data
        self._capacity = new_capacity

    def append(self, item):
        """Thêm item vào cuối; đầy thì gấp đôi số ô (dùng hàm phụ đổi vùng lưu trữ, đếm copies). Không dùng list.append trên _data."""
        if self._size == self._capacity:
            self._resize(self._capacity * 2)
        self._data[self._size] = item
        self._size += 1

    def find(self, code):
        """Chỉ số đầu tiên của thuốc có mã code (không phân biệt hoa thường) hoặc None; mỗi lần so sánh mã tăng checks 1."""
        if code is None:
            target = ""
        else:
            target = str(code).strip().upper()

        index = 0
        while index < self._size:
            self.checks += 1
            current_code = str(self._data[index][0]).strip().upper()
            if current_code == target:
                return index
            index += 1
        return None

    def items(self):
        """List các thuốc theo thứ tự (chỉ lấy size phần tử đầu, không lấy ô trống)."""
        result = []
        index = 0
        while index < self._size:
            result.append(self._data[index])
            index += 1
        return result


SAMPLE = [["LC101", "Panadol Extra", 24], ["LC102", "Berberin", 15], ["LC103", "Vitamin C 500mg", 40]]


def make_shelf():
    """Có sẵn. DrugArray chứa 3 thuốc mẫu (đã đặt lại copies, checks về 0)."""
    shelf = DrugArray()
    for row in SAMPLE:
        shelf.append(row[:])
    shelf.copies = shelf.checks = 0
    return shelf


def _normalize_code(code):
    """Chuẩn hóa mã thuốc và kiểm tra định dạng LC + 3 chữ số."""
    if code is None:
        normalized = ""
    else:
        normalized = str(code).strip().upper()

    if len(normalized) != 5 or normalized[:2] != "LC" or not normalized[2:].isdigit():
        raise ValueError("Mã thuốc phải có dạng LC và 3 chữ số")
    return normalized


def _parse_positive_int(qty_text):
    """Chuyển chuỗi số hộp sang số nguyên dương; sai thì báo ValueError."""
    if qty_text is None:
        raise ValueError("Số hộp phải là số nguyên dương")
    text = str(qty_text).strip()
    if not text.isdigit():
        raise ValueError("Số hộp phải là số nguyên dương")
    quantity = int(text)
    if quantity <= 0:
        raise ValueError("Số hộp phải là số nguyên dương")
    return quantity


def receive(shelf, code, name, qty_text):
    """Nhập thuốc: mã đã có thì cộng số hộp (bỏ qua tên), mã mới thì thêm vào cuối. Trả về ("cộng", thuốc) hoặc ("thêm", thuốc).
    Lỗi (quầy giữ nguyên): "Mã thuốc phải có dạng LC và 3 chữ số", "Số hộp phải là số nguyên dương", "Tên thuốc không được để trống"."""
    normalized_code = _normalize_code(code)
    quantity = _parse_positive_int(qty_text)

    found_index = shelf.find(normalized_code)
    if found_index is not None:
        existing_drug = shelf.get(found_index)
        existing_drug[2] += quantity
        return ("cộng", existing_drug)

    if name is None:
        cleaned_name = ""
    else:
        cleaned_name = str(name).strip()

    if cleaned_name == "":
        raise ValueError("Tên thuốc không được để trống")

    new_drug = [normalized_code, cleaned_name, quantity]
    shelf.append(new_drug)
    return ("thêm", shelf.get(shelf.size() - 1))


def sell(shelf, code, qty_text):
    """Bán thuốc, trả về thuốc sau khi bán. Lỗi (quầy giữ nguyên): "Không có thuốc <MÃ>",
    "Số hộp phải là số nguyên dương", "Không đủ hàng: còn <n> hộp"."""
    if code is None:
        normalized_code = ""
    else:
        normalized_code = str(code).strip().upper()

    found_index = shelf.find(normalized_code)
    if found_index is None:
        raise ValueError(f"Không có thuốc {normalized_code}")

    quantity = _parse_positive_int(qty_text)
    drug = shelf.get(found_index)
    current_qty = drug[2]
    if quantity > current_qty:
        raise ValueError(f"Không đủ hàng: còn {current_qty} hộp")

    drug[2] = current_qty - quantity
    return drug