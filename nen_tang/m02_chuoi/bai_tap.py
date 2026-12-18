"""Module 02 - Chuỗi. Đọc README.md trước.

Chấm: python -m pytest nen_tang/m02_chuoi -v       (1 bài: -k b07)
Quy định: KHÔNG dùng vòng lặp for/while trong module này.
"""

# =====================================================================
# 🟢 CẤP 1 — INDEXING & SLICING
# =====================================================================


def ky_tu_dau(s):
    """Bài 1. ky_tu_dau("python") -> "p" """
    # TODO
    raise NotImplementedError


def ky_tu_cuoi(s):
    """Bài 2. ky_tu_cuoi("python") -> "n"   (dùng chỉ số âm)"""
    # TODO
    raise NotImplementedError


def ba_ky_tu_dau(s):
    """Bài 3. ba_ky_tu_dau("python") -> "pyt"; chuỗi ngắn hơn 3 thì trả nguyên chuỗi."""
    # TODO
    raise NotImplementedError


def ba_ky_tu_cuoi(s):
    """Bài 4. ba_ky_tu_cuoi("python") -> "hon" """
    # TODO
    raise NotImplementedError


def bo_dau_cuoi(s):
    """Bài 5. Bỏ ký tự đầu và cuối.  bo_dau_cuoi("[abc]") -> "abc" """
    # TODO
    raise NotImplementedError


def ky_tu_vi_tri_chan(s):
    """Bài 6. Lấy các ký tự ở vị trí 0, 2, 4...  ky_tu_vi_tri_chan("python") -> "pto" """
    # TODO
    raise NotImplementedError


def dao_nguoc(s):
    """Bài 7. dao_nguoc("abc") -> "cba" """
    # TODO
    raise NotImplementedError


def duong_ke(ky_tu, n):
    """Bài 8. Lặp ký tự n lần.  duong_ke("=", 5) -> "=====" """
    # TODO
    raise NotImplementedError


# =====================================================================
# 🟡 CẤP 2 — METHOD
# =====================================================================


def chuan_hoa(s):
    """Bài 9. Bỏ khoảng trắng 2 đầu + chữ thường.  "  Xin CHÀO  " -> "xin chào" """
    # TODO
    raise NotImplementedError


def viet_hoa_chu_dau(s):
    """Bài 10. "hà nội" -> "Hà Nội" """
    # TODO
    raise NotImplementedError


def dem_ky_tu(s, c):
    """Bài 11. Đếm số lần c xuất hiện, KHÔNG phân biệt hoa thường.
    dem_ky_tu("Banana", "a") -> 3, dem_ky_tu("Banana", "B") -> 1
    """
    # TODO
    raise NotImplementedError


def thay_the(s, cu, moi):
    """Bài 12. Thay mọi `cu` bằng `moi`.  thay_the("a-b-c", "-", " ") -> "a b c" """
    # TODO
    raise NotImplementedError


def tach_csv(s):
    """Bài 13. Tách theo dấu phẩy.  tach_csv("a,b,c") -> ["a", "b", "c"]"""
    # TODO
    raise NotImplementedError


def ghep(words, sep):
    """Bài 14. ghep(["a", "b"], " | ") -> "a | b" """
    # TODO
    raise NotImplementedError


def dem_tu(s):
    """Bài 15. Số từ (nhiều khoảng trắng, tab, xuống dòng vẫn đúng).  "a  b\\nc" -> 3"""
    # TODO
    raise NotImplementedError


def la_file_anh(ten_file):
    """Bài 16. True nếu tên file kết thúc bằng .jpg, .jpeg hoặc .png (không phân biệt hoa thường).
    Gợi ý: endswith nhận tuple.  la_file_anh("Cat.JPG") -> True
    """
    # TODO
    raise NotImplementedError


def vi_tri_dau_va_cuoi(s, sub):
    """Bài 17. Trả tuple (vị trí xuất hiện đầu, vị trí xuất hiện cuối); không có -> (-1, -1).
    vi_tri_dau_va_cuoi("abcabc", "b") -> (1, 4)
    """
    # TODO
    raise NotImplementedError


def tieu_de_khung(s, rong):
    """Bài 18. Căn giữa s trong độ rộng `rong`, đệm bằng "=".
    tieu_de_khung(" AI ", 10) -> "=== AI ===" """
    # TODO
    raise NotImplementedError


def ma_don_hang(n):
    """Bài 19. Số -> mã 6 chữ số có tiền tố "DH".  ma_don_hang(42) -> "DH000042" """
    # TODO
    raise NotImplementedError


# =====================================================================
# 🟠 CẤP 3 — KẾT HỢP
# =====================================================================


def ten_file_va_duoi(path):
    """Bài 20. Tách tên và đuôi theo dấu chấm CUỐI CÙNG.
    ten_file_va_duoi("report.final.pdf") -> ("report.final", "pdf")
    """
    # TODO
    raise NotImplementedError


def ten_mien_email(email):
    """Bài 21. Tên miền (chữ thường) của email.  "Minh@Gmail.com" -> "gmail.com" """
    # TODO
    raise NotImplementedError


def che_so_the(so):
    """Bài 22. Chỉ hiện 4 số cuối, còn lại thay bằng "*".
    che_so_the("1234567890123456") -> "************3456"
    """
    # TODO
    raise NotImplementedError


def che_email(email):
    """Bài 23. Giữ ký tự đầu của username, phần còn lại của username thay bằng 3 dấu "*".
    che_email("minh@gmail.com") -> "m***@gmail.com"
    """
    # TODO
    raise NotImplementedError


def la_palindrome_don_gian(s):
    """Bài 24. True nếu s (bỏ qua hoa thường) đọc xuôi = ngược.  "Level" -> True"""
    # TODO
    raise NotImplementedError


def dinh_dang_tien(x):
    """Bài 25. dinh_dang_tien(1234567) -> "1,234,567 đ"   (làm tròn, không số lẻ)"""
    # TODO
    raise NotImplementedError


def dich_ky_tu(c, k):
    """Bài 26. Dịch ký tự c đi k vị trí trong bảng mã (Caesar đơn giản, dùng ord/chr).
    dich_ky_tu("a", 2) -> "c", dich_ky_tu("C", -2) -> "A"
    """
    # TODO
    raise NotImplementedError


# =====================================================================
# 🔴 CẤP 4 — ỨNG DỤNG AI/NLP/AGENT
# =====================================================================


def tao_prompt(vai_tro, ngu_canh, cau_hoi):
    """Bài 27. Tạo prompt RAG đúng định dạng sau (3 dòng, cách nhau bởi \\n):
    Bạn là {vai_tro}.
    Ngữ cảnh: {ngu_canh}
    Câu hỏi: {cau_hoi}
    """
    # TODO
    raise NotImplementedError


def cat_ngan(s, n):
    """Bài 28. Nếu len(s) <= n: trả nguyên s. Ngược lại cắt sao cho TỔNG độ dài = n,
    kết thúc bằng "...".  cat_ngan("Xin chào thế giới", 10) -> "Xin chà..."
    Gợi ý: biểu thức điều kiện `A if dieu_kien else B`.
    """
    # TODO
    raise NotImplementedError


def parse_lenh_agent(dong):
    """Bài 29. LLM trả về "tên_tool: tham số". Tách thành tuple (tool chữ thường, tham số).
    Bỏ khoảng trắng thừa. Không có dấu ":" -> (toàn bộ chuỗi chữ thường đã strip, "").
    parse_lenh_agent("Search:  thời tiết Hà Nội ") -> ("search", "thời tiết Hà Nội")
    Gợi ý: partition.
    """
    # TODO
    raise NotImplementedError


def lam_sach_truy_van(q):
    """Bài 30. Chuẩn hoá truy vấn tìm kiếm: chữ thường, bỏ dấu "?" và "!" ,
    gộp mọi khoảng trắng thừa thành 1 dấu cách, bỏ khoảng trắng 2 đầu.
    lam_sach_truy_van("  Thủ đô   Việt Nam là gì?? ") -> "thủ đô việt nam là gì"
    Gợi ý: replace + split + join.
    """
    # TODO
    raise NotImplementedError
