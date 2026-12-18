import pytest

from nen_tang.m03_dieu_kien_vong_lap.bai_tap import *  # noqa: F401,F403


# 🟢 Cấp 1
def test_b01_so_lon_hon():
    assert so_lon_hon(3, 5) == 5
    assert so_lon_hon(5, 3) == 5
    assert so_lon_hon(4, 4) == 4


def test_b02_max_ba_so():
    assert max_ba_so(1, 2, 3) == 3
    assert max_ba_so(3, 2, 1) == 3
    assert max_ba_so(2, 3, 1) == 3
    assert max_ba_so(-1, -1, -5) == -1


def test_b03_xep_loai():
    assert xep_loai(9) == "Giỏi"
    assert xep_loai(8) == "Giỏi"
    assert xep_loai(6.5) == "Khá"
    assert xep_loai(5) == "Trung bình"
    assert xep_loai(4.9) == "Yếu"


def test_b04_dau_so():
    assert dau_so(5) == "dương"
    assert dau_so(-0.1) == "âm"
    assert dau_so(0) == "không"


def test_b05_gia_ve():
    assert gia_ve(3) == 0
    assert gia_ve(6) == 50000
    assert gia_ve(17) == 50000
    assert gia_ve(18) == 100000
    assert gia_ve(60) == 30000


def test_b06_chan_le():
    assert chan_le(4) == "chẵn"
    assert chan_le(7) == "lẻ"


def test_b07_loai_tam_giac():
    assert loai_tam_giac(3, 3, 3) == "đều"
    assert loai_tam_giac(3, 3, 5) == "cân"
    assert loai_tam_giac(5, 3, 3) == "cân"
    assert loai_tam_giac(3, 4, 5) == "thường"
    assert loai_tam_giac(1, 2, 3) == "không hợp lệ"
    assert loai_tam_giac(0, 1, 1) == "không hợp lệ"


def test_b08_xu_ly_lenh():
    assert xu_ly_lenh("  SEARCH ") == "Đang tìm kiếm"
    assert xu_ly_lenh("calc") == "Đang tính toán"
    assert xu_ly_lenh("exit") == "Tạm biệt"
    assert xu_ly_lenh("quit") == "Tạm biệt"
    assert xu_ly_lenh("dance") == "Không hiểu lệnh"


# 🟡 Cấp 2
def test_b09_tong_den_n():
    assert tong_den_n(0) == 0
    assert tong_den_n(4) == 10
    assert tong_den_n(100) == 5050


def test_b10_tong_chan_den_n():
    assert tong_chan_den_n(10) == 30
    assert tong_chan_den_n(9) == 20
    assert tong_chan_den_n(1) == 0


def test_b11_giai_thua():
    assert giai_thua(0) == 1
    assert giai_thua(5) == 120


def test_b12_dem_nguoc():
    assert dem_nguoc(3) == [3, 2, 1]
    assert dem_nguoc(0) == []


def test_b13_bang_cuu_chuong():
    b = bang_cuu_chuong(2)
    assert len(b) == 10
    assert b[0] == "2 x 1 = 2"
    assert b[-1] == "2 x 10 = 20"


def test_b14_dem_nguyen_am():
    assert dem_nguyen_am("Hello World") == 3
    assert dem_nguyen_am("AEIOU xyz") == 5


def test_b15_dem_chu_so():
    assert dem_chu_so(0) == 1
    assert dem_chu_so(7) == 1
    assert dem_chu_so(12345) == 5


def test_b16_tong_chu_so():
    assert tong_chu_so(1234) == 10
    assert tong_chu_so(0) == 0


def test_b17_dao_so():
    assert dao_so(1230) == 321
    assert dao_so(5) == 5
    assert dao_so(0) == 0


# 🟠 Cấp 3
def test_b18_tim_max():
    assert tim_max([3, 9, 2]) == 9
    assert tim_max([-5, -2, -9]) == -2


def test_b19_vi_tri_max():
    assert vi_tri_max([3, 9, 2, 9]) == 1
    assert vi_tri_max([7]) == 0


def test_b20_tu_dai_nhat():
    assert tu_dai_nhat("tôi học trí tuệ nhân tạo") == "nhân"
    assert tu_dai_nhat("ab cd") == "ab"


def test_b21_co_so_am():
    assert co_so_am([1, -2, 3]) is True
    assert co_so_am([1, 2]) is False
    assert co_so_am([]) is False


def test_b22_la_so_nguyen_to():
    assert [n for n in range(-1, 12) if la_so_nguyen_to(n)] == [2, 3, 5, 7, 11]
    assert la_so_nguyen_to(97) is True
    assert la_so_nguyen_to(49) is False


def test_b23_cac_so_nguyen_to():
    assert cac_so_nguyen_to(10) == [2, 3, 5, 7]
    assert cac_so_nguyen_to(1) == []


def test_b24_fizzbuzz():
    assert fizzbuzz(5) == ["1", "2", "Fizz", "4", "Buzz"]
    assert fizzbuzz(15)[-1] == "FizzBuzz"


def test_b25_vi_tri_tu():
    assert vi_tri_tu("a b a c", "a") == [0, 2]
    assert vi_tri_tu("tôi học", "x") == []


def test_b26_viet_tat():
    assert viet_tat("nguyễn quang minh") == "NQM"
    assert viet_tat("  trí  tuệ nhân tạo ") == "TTNT"


def test_b27_tam_giac_sao():
    assert tam_giac_sao(3) == "*\n**\n***"
    assert tam_giac_sao(1) == "*"


def test_b28_ucln():
    assert ucln(12, 18) == 6
    assert ucln(17, 5) == 1
    assert ucln(0, 7) == 7


# 🔴 Cấp 4
def test_b29_fibonacci():
    assert fibonacci(0) == []
    assert fibonacci(1) == [0]
    assert fibonacci(7) == [0, 1, 1, 2, 3, 5, 8]


def test_b30_doan_so():
    assert doan_so(7, [5, 9, 7, 3]) == ["nhỏ quá", "lớn quá", "đúng"]
    assert doan_so(1, [2, 3]) == ["lớn quá", "lớn quá"]


def test_b31_gradient_descent_1d():
    assert gradient_descent_1d(0, 0.1, 100) == pytest.approx(3.0, abs=1e-6)
    assert gradient_descent_1d(10, 0.1, 1) == pytest.approx(8.6)
    assert gradient_descent_1d(5, 0.1, 0) == 5


def test_b32_dem_tu_khoa():
    assert dem_tu_khoa("AI là tương lai. Học AI, làm AI!", "ai") == 3
    assert dem_tu_khoa("không có gì", "ai") == 0
