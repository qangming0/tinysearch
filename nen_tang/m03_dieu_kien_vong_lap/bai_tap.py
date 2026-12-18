"""Module 03 - Điều kiện & vòng lặp. Đọc README.md trước (đặc biệt phần "Các mẫu vòng lặp").

Chấm: python -m pytest nen_tang/m03_dieu_kien_vong_lap -v      (1 bài: -k b09)
Quy định: KHÔNG dùng sum(), max(), min(), sorted(), list comprehension (trừ khi đề cho phép).
Mục đích là để bạn tự viết vòng lặp.
"""

# =====================================================================
# 🟢 CẤP 1 — ĐIỀU KIỆN
# =====================================================================


def so_lon_hon(a, b):
    """Bài 1. Trả số lớn hơn (bằng nhau trả a). Dùng if/else."""
    # TODO
    raise NotImplementedError


def max_ba_so(a, b, c):
    """Bài 2. Số lớn nhất trong 3 số, KHÔNG dùng max()."""
    # TODO
    raise NotImplementedError


def xep_loai(diem):
    """Bài 3. >= 8: "Giỏi"; >= 6.5: "Khá"; >= 5: "Trung bình"; còn lại "Yếu"."""
    # TODO
    raise NotImplementedError


def dau_so(x):
    """Bài 4. "dương", "âm" hoặc "không"."""
    # TODO
    raise NotImplementedError


def gia_ve(tuoi):
    """Bài 5. Dưới 6 tuổi: 0; 6-17: 50000; từ 60 trở lên: 30000; còn lại: 100000."""
    # TODO
    raise NotImplementedError


def chan_le(n):
    """Bài 6. "chẵn" / "lẻ" — viết ĐÚNG 1 dòng return dùng ternary."""
    # TODO
    raise NotImplementedError


def loai_tam_giac(a, b, c):
    """Bài 7. Trả "không hợp lệ" nếu không tạo thành tam giác (tổng 2 cạnh bất kỳ phải > cạnh còn lại,
    và mọi cạnh > 0); ngược lại "đều", "cân" hoặc "thường".
    """
    # TODO
    raise NotImplementedError


def xu_ly_lenh(lenh):
    """Bài 8. Dùng match-case (lenh đã được chuẩn hoá chữ thường trước khi match):
    "search" -> "Đang tìm kiếm"; "calc" -> "Đang tính toán";
    "quit" hoặc "exit" -> "Tạm biệt"; khác -> "Không hiểu lệnh".
    xu_ly_lenh("  SEARCH ") -> "Đang tìm kiếm"
    """
    # TODO
    raise NotImplementedError


# =====================================================================
# 🟡 CẤP 2 — FOR / RANGE / WHILE  (cùng mẫu, khác chi tiết)
# =====================================================================


def tong_den_n(n):
    """Bài 9. 1 + 2 + ... + n.  [Mẫu tích luỹ]"""
    # TODO
    raise NotImplementedError


def tong_chan_den_n(n):
    """Bài 10. Tổng các số chẵn từ 2 đến n. Dùng range có bước nhảy."""
    # TODO
    raise NotImplementedError


def giai_thua(n):
    """Bài 11. n! (0! = 1)."""
    # TODO
    raise NotImplementedError


def dem_nguoc(n):
    """Bài 12. List [n, n-1, ..., 1] dùng range bước âm.  dem_nguoc(3) -> [3, 2, 1]"""
    # TODO
    raise NotImplementedError


def bang_cuu_chuong(n):
    """Bài 13. List 10 chuỗi "n x i = kết quả" với i từ 1 đến 10.
    bang_cuu_chuong(2)[0] -> "2 x 1 = 2"
    """
    # TODO
    raise NotImplementedError


def dem_nguyen_am(s):
    """Bài 14. Đếm a, e, i, o, u (không phân biệt hoa thường).  [Mẫu đếm]"""
    # TODO
    raise NotImplementedError


def dem_chu_so(n):
    """Bài 15. Số chữ số của n >= 0 bằng while (không dùng str). dem_chu_so(0) -> 1"""
    # TODO
    raise NotImplementedError


def tong_chu_so(n):
    """Bài 16. Tổng chữ số của n >= 0 bằng while.  tong_chu_so(1234) -> 10"""
    # TODO
    raise NotImplementedError


def dao_so(n):
    """Bài 17. Đảo ngược số n >= 0 bằng while (không dùng str).  dao_so(1230) -> 321"""
    # TODO
    raise NotImplementedError


# =====================================================================
# 🟠 CẤP 3 — KẾT HỢP CÁC MẪU
# =====================================================================


def tim_max(nums):
    """Bài 18. Số lớn nhất trong list (không rỗng), không dùng max().  [Mẫu kỷ lục]"""
    # TODO
    raise NotImplementedError


def vi_tri_max(nums):
    """Bài 19. Vị trí của số lớn nhất (nếu trùng, lấy vị trí đầu tiên)."""
    # TODO
    raise NotImplementedError


def tu_dai_nhat(cau):
    """Bài 20. Từ dài nhất trong câu (bằng nhau lấy từ xuất hiện trước).
    tu_dai_nhat("tôi học trí tuệ nhân tạo") -> "nhân"
    """
    # TODO
    raise NotImplementedError


def co_so_am(nums):
    """Bài 21. True nếu có ít nhất 1 số âm — dừng ngay khi thấy.  [Mẫu cờ hiệu]"""
    # TODO
    raise NotImplementedError


def la_so_nguyen_to(n):
    """Bài 22. Số nguyên tố? (n < 2 -> False). Chỉ thử ước đến căn bậc 2 của n."""
    # TODO
    raise NotImplementedError


def cac_so_nguyen_to(n):
    """Bài 23. List các số nguyên tố <= n. Dùng lại bài 22.  cac_so_nguyen_to(10) -> [2, 3, 5, 7]"""
    # TODO
    raise NotImplementedError


def fizzbuzz(n):
    """Bài 24. List chuỗi cho 1..n: chia hết 15 -> "FizzBuzz", 3 -> "Fizz", 5 -> "Buzz", còn lại số."""
    # TODO
    raise NotImplementedError


def vi_tri_tu(cau, tu):
    """Bài 25. Các vị trí (từ 0) của `tu` trong danh sách từ của câu. Dùng enumerate.
    vi_tri_tu("a b a c", "a") -> [0, 2]
    """
    # TODO
    raise NotImplementedError


def viet_tat(ho_ten):
    """Bài 26. Chữ cái đầu mỗi từ, viết hoa.  viet_tat("nguyễn quang minh") -> "NQM" """
    # TODO
    raise NotImplementedError


def tam_giac_sao(n):
    """Bài 27. Chuỗi n dòng, dòng i có i dấu "*", nối bằng "\\n" (không có \\n ở cuối).
    tam_giac_sao(3) -> "*\\n**\\n***"
    Làm 2 cách: (a) vòng lặp lồng nhau, (b) dùng "*" * i. Nộp cách (a).
    """
    # TODO
    raise NotImplementedError


def ucln(a, b):
    """Bài 28. Ước chung lớn nhất bằng thuật toán Euclid (while b != 0: a, b = b, a % b)."""
    # TODO
    raise NotImplementedError


# =====================================================================
# 🔴 CẤP 4 — ỨNG DỤNG
# =====================================================================


def fibonacci(n):
    """Bài 29. List n số Fibonacci đầu tiên: 0, 1, 1, 2, 3, 5...  fibonacci(0) -> []"""
    # TODO
    raise NotImplementedError


def doan_so(bi_mat, cac_lan_doan):
    """Bài 30. Mô phỏng trò đoán số. Với mỗi lần đoán, thêm vào kết quả:
    "lớn quá" / "nhỏ quá" / "đúng". Gặp "đúng" thì DỪNG (bỏ qua các lần đoán sau).
    doan_so(7, [5, 9, 7, 3]) -> ["nhỏ quá", "lớn quá", "đúng"]
    """
    # TODO
    raise NotImplementedError


def gradient_descent_1d(x0, lr, so_buoc):
    """Bài 31. Tìm cực tiểu của f(x) = (x - 3)^2 bằng gradient descent.
    Đạo hàm f'(x) = 2 * (x - 3). Mỗi bước: x = x - lr * f'(x). Trả về x sau so_buoc bước.
    gradient_descent_1d(0, 0.1, 100) -> xấp xỉ 3.0
    Sau khi qua test, thử lr = 1.1 và lr = 0.001 rồi in kết quả — chuyện gì xảy ra?
    """
    # TODO
    raise NotImplementedError


def dem_tu_khoa(van_ban, tu_khoa):
    """Bài 32. Đếm số lần tu_khoa xuất hiện như một TỪ trong văn bản (không phân biệt hoa thường,
    bỏ dấu . , ! ? dính vào từ).
    dem_tu_khoa("AI là tương lai. Học AI, làm AI!", "ai") -> 3
    (Chú ý: "lai" chứa "ai" nhưng không được tính.)
    """
    # TODO
    raise NotImplementedError
