"""Module 01 - Biến, kiểu dữ liệu, toán tử. Đọc README.md trước.

Chấm cả module:   python -m pytest nen_tang/m01_bien_kieu_toan_tu -v
Chấm 1 bài:       python -m pytest nen_tang/m01_bien_kieu_toan_tu -k b07 -v
Quy định: chỉ dùng kiến thức trong README (chưa dùng vòng lặp, chưa dùng str() để tách chữ số
trừ khi đề cho phép).
"""
import math

# =====================================================================
# 🟢 CẤP 1 — LÀM QUEN LỆNH
# =====================================================================


def chu_vi_hcn(a, b):
    """Bài 1. Chu vi hình chữ nhật cạnh a, b.  chu_vi_hcn(3, 4) -> 14"""
    # TODO
    raise NotImplementedError


def dien_tich_tron(r):
    """Bài 2. Diện tích hình tròn bán kính r (dùng math.pi).  dien_tich_tron(1) -> 3.14159..."""
    # TODO
    raise NotImplementedError


def chia_nguyen_va_du(a, b):
    """Bài 3. Trả về tuple (thương nguyên, số dư) bằng // và %.  chia_nguyen_va_du(17, 5) -> (3, 2)"""
    # TODO
    raise NotImplementedError


def la_so_chan(n):
    """Bài 4. True nếu n chẵn.  la_so_chan(4) -> True"""
    # TODO
    raise NotImplementedError


def doi_c_sang_f(c):
    """Bài 5. Đổi độ C sang độ F: F = C * 9/5 + 32.  doi_c_sang_f(100) -> 212.0"""
    # TODO
    raise NotImplementedError


def lam_tron(x, n):
    """Bài 6. Làm tròn x đến n chữ số thập phân.  lam_tron(3.14159, 2) -> 3.14"""
    # TODO
    raise NotImplementedError


# =====================================================================
# 🟡 CẤP 2 — BIẾN THỂ & ÉP KIỂU
# =====================================================================


def tong_chuoi_so(a, b):
    """Bài 7. a, b là CHUỖI chứa số nguyên. Trả về tổng dạng int.
    tong_chuoi_so("12", "30") -> 42   (không phải "1230"!)
    """
    # TODO
    raise NotImplementedError


def chu_so_hang_don_vi(n):
    """Bài 8. Chữ số hàng đơn vị, đúng cả với số âm.
    chu_so_hang_don_vi(1234) -> 4, chu_so_hang_don_vi(-57) -> 7
    """
    # TODO
    raise NotImplementedError


def chu_so_hang_chuc(n):
    """Bài 9. Chữ số hàng chục (n >= 0).  chu_so_hang_chuc(1234) -> 3, chu_so_hang_chuc(7) -> 0"""
    # TODO
    raise NotImplementedError


def tong_chu_so_3(n):
    """Bài 10. Tổng các chữ số của số có ĐÚNG 3 chữ số, chỉ dùng // và %.
    tong_chu_so_3(472) -> 13
    """
    # TODO
    raise NotImplementedError


def doi_giay(s):
    """Bài 11. Đổi s giây thành tuple (giờ, phút, giây) bằng divmod.
    doi_giay(3725) -> (1, 2, 5)
    """
    # TODO
    raise NotImplementedError


def dinh_dang_thoi_gian(s):
    """Bài 12. Như bài 11 nhưng trả chuỗi "HH:MM:SS" (luôn 2 chữ số, dùng :02d).
    dinh_dang_thoi_gian(3725) -> "01:02:05"
    Gợi ý: gọi lại doi_giay().
    """
    # TODO
    raise NotImplementedError


def la_nam_nhuan(y):
    """Bài 13. Năm nhuận: chia hết cho 4 VÀ không chia hết cho 100, HOẶC chia hết cho 400.
    Viết trong 1 biểu thức với and/or.  2024 -> True, 1900 -> False, 2000 -> True
    """
    # TODO
    raise NotImplementedError


def ten_kieu(x):
    """Bài 14. Trả về tên kiểu dữ liệu của x dạng chuỗi.
    ten_kieu(3) -> "int", ten_kieu(None) -> "NoneType"
    """
    # TODO
    raise NotImplementedError


# =====================================================================
# 🟠 CẤP 3 — KẾT HỢP
# =====================================================================


def khoang_cach(x1, y1, x2, y2):
    """Bài 15. Khoảng cách Euclid giữa 2 điểm.  khoang_cach(0, 0, 3, 4) -> 5.0"""
    # TODO
    raise NotImplementedError


def bmi(can_nang, chieu_cao_cm):
    """Bài 16. BMI = cân nặng (kg) / (chiều cao (m))^2, làm tròn 1 chữ số.
    Chú ý chiều cao đầu vào tính bằng CM.  bmi(68, 175) -> 22.2
    """
    # TODO
    raise NotImplementedError


def lai_kep(goc, lai_suat, so_nam):
    """Bài 17. Tiền sau so_nam năm với lãi kép: goc * (1 + lai_suat)^so_nam, làm tròn 2 chữ số.
    lai_suat dạng thập phân (0.06 = 6%).  lai_kep(1000, 0.06, 2) -> 1123.6
    """
    # TODO
    raise NotImplementedError


def sang_nhi_phan(n):
    """Bài 18. Số nguyên n >= 0 -> chuỗi nhị phân KHÔNG có tiền tố '0b'.
    sang_nhi_phan(10) -> "1010".  Gợi ý: bin() rồi cắt chuỗi [2:]
    """
    # TODO
    raise NotImplementedError


def tu_nhi_phan(s):
    """Bài 19. Chuỗi nhị phân -> int.  tu_nhi_phan("1010") -> 10"""
    # TODO
    raise NotImplementedError


def lam_tron_len(a, b):
    """Bài 20. a / b làm tròn LÊN (a, b nguyên dương), KHÔNG dùng math.ceil.
    Ứng dụng: 10 mẫu, batch 3 -> cần 4 batch.  lam_tron_len(10, 3) -> 4, lam_tron_len(9, 3) -> 3
    Gợi ý: -(-a // b)  hoặc  (a + b - 1) // b. Giải thích được vì sao đúng!
    """
    # TODO
    raise NotImplementedError


# =====================================================================
# 🔴 CẤP 4 — ỨNG DỤNG AI/ML
# =====================================================================


def sigmoid(x):
    """Bài 21. Hàm sigmoid: 1 / (1 + e^(-x)). Dùng trong phân loại nhị phân.
    sigmoid(0) -> 0.5
    """
    # TODO
    raise NotImplementedError


def relu(x):
    """Bài 22. ReLU(x) = max(0, x). Hàm kích hoạt phổ biến nhất trong deep learning."""
    # TODO
    raise NotImplementedError


def leaky_relu(x, alpha=0.01):
    """Bài 23. Biến thể của ReLU: x nếu x > 0, ngược lại alpha * x.
    Viết bằng 1 dòng: max(...) hoặc biểu thức điều kiện (x if ... else ...).
    """
    # TODO
    raise NotImplementedError


def mse_2_diem(y1, p1, y2, p2):
    """Bài 24. Mean Squared Error cho 2 mẫu: ((y1-p1)^2 + (y2-p2)^2) / 2.
    y là nhãn thật, p là dự đoán.  mse_2_diem(3, 2, 5, 5) -> 0.5
    """
    # TODO
    raise NotImplementedError


def chuan_hoa_min_max(x, lo, hi):
    """Bài 25. Đưa x về khoảng [0, 1]: (x - lo) / (hi - lo).
    Nếu hi == lo thì trả 0.0 (tránh chia cho 0).
    chuan_hoa_min_max(5, 0, 10) -> 0.5
    """
    # TODO
    raise NotImplementedError


def gan_bang(a, b, tol=1e-9):
    """Bài 26 (thưởng). True nếu |a - b| <= tol. gan_bang(0.1 + 0.2, 0.3) -> True"""
    # TODO
    raise NotImplementedError
