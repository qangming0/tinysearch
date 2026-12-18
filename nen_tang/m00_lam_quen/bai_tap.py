"""Module 00 - Làm quen. Đọc README.md cùng thư mục trước.

Chấm: python -m pytest nen_tang/m00_lam_quen -v
Chạy file: python nen_tang/m00_lam_quen/bai_tap.py
"""


# Bài 1
def xin_chao(ten):
    """xin_chao("Minh") -> "Xin chào, Minh!"   (dùng f-string)"""
    # TODO
    raise NotImplementedError


# Bài 2
def tong(a, b):
    """tong(2, 3) -> 5"""
    # TODO
    raise NotImplementedError


# Bài 3
def hieu(a, b):
    """hieu(5, 3) -> 2"""
    # TODO
    raise NotImplementedError


# Bài 4
def tich_ba_so(a, b, c):
    """tich_ba_so(2, 3, 4) -> 24"""
    # TODO
    raise NotImplementedError


# Bài 5
def gioi_thieu(ten, tuoi):
    """gioi_thieu("An", 20) -> "Tôi là An, 20 tuổi." """
    # TODO
    raise NotImplementedError


# Bài 6
def khong_tra_ve():
    """Hàm này cố ý KHÔNG có return, chỉ print("hello").
    Test sẽ kiểm tra nó trả về None. Hãy viết đúng như mô tả.
    """
    # TODO
    raise NotImplementedError


if __name__ == "__main__":
    print(xin_chao("TinySearch"))
    print("2 + 3 =", tong(2, 3))
    print("Giá trị trả về của khong_tra_ve():", khong_tra_ve())
