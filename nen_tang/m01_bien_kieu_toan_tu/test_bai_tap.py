import math

import pytest

from nen_tang.m01_bien_kieu_toan_tu.bai_tap import *  # noqa: F401,F403

approx = pytest.approx


# 🟢 Cấp 1
def test_b01_chu_vi_hcn():
    assert chu_vi_hcn(3, 4) == 14
    assert chu_vi_hcn(0, 5) == 10


def test_b02_dien_tich_tron():
    assert dien_tich_tron(1) == approx(math.pi)
    assert dien_tich_tron(2) == approx(4 * math.pi)


def test_b03_chia_nguyen_va_du():
    assert chia_nguyen_va_du(17, 5) == (3, 2)
    assert chia_nguyen_va_du(10, 2) == (5, 0)


def test_b04_la_so_chan():
    assert la_so_chan(4) is True
    assert la_so_chan(7) is False
    assert la_so_chan(0) is True
    assert la_so_chan(-2) is True


def test_b05_doi_c_sang_f():
    assert doi_c_sang_f(100) == approx(212)
    assert doi_c_sang_f(0) == approx(32)
    assert doi_c_sang_f(-40) == approx(-40)


def test_b06_lam_tron():
    assert lam_tron(3.14159, 2) == 3.14
    assert lam_tron(2.71828, 0) == 3


# 🟡 Cấp 2
def test_b07_tong_chuoi_so():
    assert tong_chuoi_so("12", "30") == 42
    assert tong_chuoi_so("-5", "5") == 0


def test_b08_chu_so_hang_don_vi():
    assert chu_so_hang_don_vi(1234) == 4
    assert chu_so_hang_don_vi(-57) == 7
    assert chu_so_hang_don_vi(0) == 0


def test_b09_chu_so_hang_chuc():
    assert chu_so_hang_chuc(1234) == 3
    assert chu_so_hang_chuc(7) == 0
    assert chu_so_hang_chuc(90) == 9


def test_b10_tong_chu_so_3():
    assert tong_chu_so_3(472) == 13
    assert tong_chu_so_3(100) == 1
    assert tong_chu_so_3(999) == 27


def test_b11_doi_giay():
    assert doi_giay(3725) == (1, 2, 5)
    assert doi_giay(59) == (0, 0, 59)
    assert doi_giay(86399) == (23, 59, 59)


def test_b12_dinh_dang_thoi_gian():
    assert dinh_dang_thoi_gian(3725) == "01:02:05"
    assert dinh_dang_thoi_gian(0) == "00:00:00"


def test_b13_la_nam_nhuan():
    assert la_nam_nhuan(2024) is True
    assert la_nam_nhuan(1900) is False
    assert la_nam_nhuan(2000) is True
    assert la_nam_nhuan(2023) is False


def test_b14_ten_kieu():
    assert ten_kieu(3) == "int"
    assert ten_kieu(3.0) == "float"
    assert ten_kieu("3") == "str"
    assert ten_kieu(True) == "bool"
    assert ten_kieu(None) == "NoneType"


# 🟠 Cấp 3
def test_b15_khoang_cach():
    assert khoang_cach(0, 0, 3, 4) == approx(5.0)
    assert khoang_cach(1, 1, 1, 1) == approx(0.0)
    assert khoang_cach(-1, -1, 2, 3) == approx(5.0)


def test_b16_bmi():
    assert bmi(68, 175) == 22.2
    assert bmi(50, 160) == 19.5


def test_b17_lai_kep():
    assert lai_kep(1000, 0.06, 2) == 1123.6
    assert lai_kep(1000, 0.1, 0) == 1000


def test_b18_sang_nhi_phan():
    assert sang_nhi_phan(10) == "1010"
    assert sang_nhi_phan(0) == "0"
    assert sang_nhi_phan(255) == "11111111"


def test_b19_tu_nhi_phan():
    assert tu_nhi_phan("1010") == 10
    assert tu_nhi_phan("11111111") == 255


def test_b20_lam_tron_len():
    assert lam_tron_len(10, 3) == 4
    assert lam_tron_len(9, 3) == 3
    assert lam_tron_len(1, 32) == 1


# 🔴 Cấp 4
def test_b21_sigmoid():
    assert sigmoid(0) == approx(0.5)
    assert sigmoid(2) == approx(0.8807970779778823)
    assert sigmoid(-2) == approx(1 - sigmoid(2))


def test_b22_relu():
    assert relu(3) == 3
    assert relu(-3) == 0
    assert relu(0) == 0


def test_b23_leaky_relu():
    assert leaky_relu(3) == 3
    assert leaky_relu(-100) == approx(-1.0)
    assert leaky_relu(-10, alpha=0.1) == approx(-1.0)


def test_b24_mse_2_diem():
    assert mse_2_diem(3, 2, 5, 5) == approx(0.5)
    assert mse_2_diem(1, 1, 2, 2) == approx(0.0)


def test_b25_chuan_hoa_min_max():
    assert chuan_hoa_min_max(5, 0, 10) == approx(0.5)
    assert chuan_hoa_min_max(0, 0, 10) == approx(0.0)
    assert chuan_hoa_min_max(7, 7, 7) == 0.0


def test_b26_gan_bang():
    assert gan_bang(0.1 + 0.2, 0.3) is True
    assert gan_bang(1.0, 1.1) is False
    assert gan_bang(1.0, 1.05, tol=0.1) is True
