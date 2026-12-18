from nen_tang.m00_lam_quen.bai_tap import (
    gioi_thieu, hieu, khong_tra_ve, tich_ba_so, tong, xin_chao,
)


def test_b01_xin_chao():
    assert xin_chao("Minh") == "Xin chào, Minh!"


def test_b02_tong():
    assert tong(2, 3) == 5
    assert tong(-1, 1) == 0


def test_b03_hieu():
    assert hieu(5, 3) == 2
    assert hieu(3, 5) == -2


def test_b04_tich_ba_so():
    assert tich_ba_so(2, 3, 4) == 24


def test_b05_gioi_thieu():
    assert gioi_thieu("An", 20) == "Tôi là An, 20 tuổi."


def test_b06_khong_tra_ve(capsys):
    assert khong_tra_ve() is None
    assert capsys.readouterr().out == "hello\n"
