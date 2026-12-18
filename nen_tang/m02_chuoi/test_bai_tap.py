from nen_tang.m02_chuoi.bai_tap import *  # noqa: F401,F403


# 🟢 Cấp 1
def test_b01_ky_tu_dau():
    assert ky_tu_dau("python") == "p"
    assert ky_tu_dau("Việt") == "V"


def test_b02_ky_tu_cuoi():
    assert ky_tu_cuoi("python") == "n"


def test_b03_ba_ky_tu_dau():
    assert ba_ky_tu_dau("python") == "pyt"
    assert ba_ky_tu_dau("ab") == "ab"


def test_b04_ba_ky_tu_cuoi():
    assert ba_ky_tu_cuoi("python") == "hon"


def test_b05_bo_dau_cuoi():
    assert bo_dau_cuoi("[abc]") == "abc"
    assert bo_dau_cuoi("ab") == ""


def test_b06_ky_tu_vi_tri_chan():
    assert ky_tu_vi_tri_chan("python") == "pto"
    assert ky_tu_vi_tri_chan("a") == "a"


def test_b07_dao_nguoc():
    assert dao_nguoc("abc") == "cba"
    assert dao_nguoc("") == ""


def test_b08_duong_ke():
    assert duong_ke("=", 5) == "====="
    assert duong_ke("-", 0) == ""


# 🟡 Cấp 2
def test_b09_chuan_hoa():
    assert chuan_hoa("  Xin CHÀO  ") == "xin chào"


def test_b10_viet_hoa_chu_dau():
    assert viet_hoa_chu_dau("hà nội") == "Hà Nội"
    assert viet_hoa_chu_dau("thành phố hồ chí minh") == "Thành Phố Hồ Chí Minh"


def test_b11_dem_ky_tu():
    assert dem_ky_tu("Banana", "a") == 3
    assert dem_ky_tu("Banana", "B") == 1
    assert dem_ky_tu("Banana", "x") == 0


def test_b12_thay_the():
    assert thay_the("a-b-c", "-", " ") == "a b c"


def test_b13_tach_csv():
    assert tach_csv("a,b,c") == ["a", "b", "c"]
    assert tach_csv("a,,b") == ["a", "", "b"]


def test_b14_ghep():
    assert ghep(["a", "b"], " | ") == "a | b"
    assert ghep([], ",") == ""


def test_b15_dem_tu():
    assert dem_tu("a  b\nc") == 3
    assert dem_tu("   ") == 0


def test_b16_la_file_anh():
    assert la_file_anh("Cat.JPG") is True
    assert la_file_anh("a.jpeg") is True
    assert la_file_anh("b.png") is True
    assert la_file_anh("c.pdf") is False


def test_b17_vi_tri_dau_va_cuoi():
    assert vi_tri_dau_va_cuoi("abcabc", "b") == (1, 4)
    assert vi_tri_dau_va_cuoi("abc", "z") == (-1, -1)


def test_b18_tieu_de_khung():
    assert tieu_de_khung(" AI ", 10) == "=== AI ==="


def test_b19_ma_don_hang():
    assert ma_don_hang(42) == "DH000042"
    assert ma_don_hang(123456) == "DH123456"


# 🟠 Cấp 3
def test_b20_ten_file_va_duoi():
    assert ten_file_va_duoi("report.final.pdf") == ("report.final", "pdf")
    assert ten_file_va_duoi("a.txt") == ("a", "txt")


def test_b21_ten_mien_email():
    assert ten_mien_email("Minh@Gmail.com") == "gmail.com"


def test_b22_che_so_the():
    assert che_so_the("1234567890123456") == "************3456"
    assert che_so_the("1234") == "1234"


def test_b23_che_email():
    assert che_email("minh@gmail.com") == "m***@gmail.com"
    assert che_email("an@hcmus.edu.vn") == "a***@hcmus.edu.vn"


def test_b24_la_palindrome_don_gian():
    assert la_palindrome_don_gian("Level") is True
    assert la_palindrome_don_gian("python") is False


def test_b25_dinh_dang_tien():
    assert dinh_dang_tien(1234567) == "1,234,567 đ"
    assert dinh_dang_tien(999) == "999 đ"
    assert dinh_dang_tien(1500.6) == "1,501 đ"


def test_b26_dich_ky_tu():
    assert dich_ky_tu("a", 2) == "c"
    assert dich_ky_tu("C", -2) == "A"


# 🔴 Cấp 4
def test_b27_tao_prompt():
    p = tao_prompt("trợ lý AI", "Hà Nội là thủ đô.", "Thủ đô VN là gì?")
    assert p == "Bạn là trợ lý AI.\nNgữ cảnh: Hà Nội là thủ đô.\nCâu hỏi: Thủ đô VN là gì?"


def test_b28_cat_ngan():
    assert cat_ngan("Xin chào thế giới", 10) == "Xin chà..."
    assert len(cat_ngan("Xin chào thế giới", 10)) == 10
    assert cat_ngan("ngắn", 10) == "ngắn"


def test_b29_parse_lenh_agent():
    assert parse_lenh_agent("Search:  thời tiết Hà Nội ") == ("search", "thời tiết Hà Nội")
    assert parse_lenh_agent("calc: 2+3:4") == ("calc", "2+3:4")
    assert parse_lenh_agent("  FINISH ") == ("finish", "")


def test_b30_lam_sach_truy_van():
    assert lam_sach_truy_van("  Thủ đô   Việt Nam là gì?? ") == "thủ đô việt nam là gì"
    assert lam_sach_truy_van("Python!") == "python"
