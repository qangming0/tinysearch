"""Buổi 1 - Chỉ mục ngược (inverted index).

Điền vào các chỗ ghi TODO. KHÔNG xin AI viết lời giải - tự gõ!
Chạy kiểm tra:  python -m pytest tests/test_index.py -v
"""


def tokenize(text):
    """Chuyển chữ thường, bỏ dấu câu, tách theo khoảng trắng.

    Ví dụ: tokenize("Hà Nội, thủ đô!") -> ["hà", "nội", "thủ", "đô"]
    Trả về: list các từ (str).
    """
    # TODO
    raise NotImplementedError


def build_index(docs):
    """Xây chỉ mục ngược.

    docs: dict {doc_id (int): text (str)}
    Trả về: dict {từ (str): set các doc_id chứa từ đó}
    """
    # TODO
    raise NotImplementedError


def search(query, index):
    """Tìm các văn bản chứa TẤT CẢ các từ trong query (phép AND).

    Trả về: set các doc_id. Không tìm thấy -> set() rỗng.
    """
    # TODO
    raise NotImplementedError
