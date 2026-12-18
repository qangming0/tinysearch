# Module 00 — Làm quen môi trường

**Mục tiêu:** biết các cách chạy Python, đọc báo lỗi, và quy trình làm bài hằng ngày.
**Thời gian:** 30–45 phút.

## 1. Terminal tối thiểu
| Lệnh | Ý nghĩa |
|---|---|
| `pwd` | đang ở thư mục nào |
| `ls` / `ls -la` | liệt kê file (kể cả file ẩn) |
| `cd ten_thu_muc` / `cd ..` / `cd ~` | vào thư mục / lên 1 cấp / về home |
| `mkdir ten` | tạo thư mục |
| `clear` | xoá màn hình |
| `↑` `↓` | gọi lại lệnh cũ |
| `Tab` | tự hoàn thành tên file |
| `Ctrl+C` | dừng chương trình đang chạy |
| `conda activate tinysearch` | bật môi trường (đầu dòng hiện `(tinysearch)`) |

## 2. Bốn cách chạy Python
**a) REPL** — gõ `python`, thử từng dòng:
```python
>>> 2 + 3
>>> ten = "Minh"
>>> f"Xin chào, {ten}!"
>>> type(ten), type(3), type(3.5), type(True), type(None)
>>> help(str.upper)        # q để thoát
>>> dir(str)               # liệt kê mọi method của str
>>> exit()
```
👉 **Không chắc một dòng làm gì → thử trong REPL trước.** Đây là thói quen quan trọng nhất.

**b) Chạy file:** `python nen_tang/m00_lam_quen/bai_tap.py`

**c) Chạy test:**
```bash
python -m pytest nen_tang/m00_lam_quen -v           # cả module
python -m pytest nen_tang/m00_lam_quen -k tong -v   # chỉ test có chữ "tong"
python -m pytest nen_tang/m00_lam_quen -x           # dừng ở lỗi đầu tiên
```

**d) Debugger trong VS Code** — click trái số dòng để đặt chấm đỏ (breakpoint), nhấn F5 →
chương trình dừng ở đó, bạn xem được giá trị từng biến. Học kỹ ở Module 09.

## 3. Hàm, return, print, test
```python
def tong(a, b):      # def: định nghĩa hàm; a, b: tham số
    return a + b     # return: trả kết quả ra ngoài
```
- `print` chỉ **hiện** lên màn hình. `return` mới **trả giá trị**. Test chỉ nhìn `return`.
- Hàm không có `return` → trả về `None`.
- Test = hàm có `assert`: `assert tong(2, 3) == 5`. Đúng → im lặng, sai → báo lỗi.

## 4. Đọc báo lỗi pytest
```
>       assert xin_chao("Minh") == "Xin chào, Minh!"
E       AssertionError: assert 'Xin chao, Minh!' == 'Xin chào, Minh!'
E         - Xin chào, Minh!      <- mong đợi
E         + Xin chao, Minh!      <- bạn trả về
```
Đọc từ **dưới lên**: dòng `E` cho biết khác nhau ở đâu.

Các lỗi hay gặp:
| Lỗi | Nghĩa |
|---|---|
| `NotImplementedError` | chưa viết code (còn `raise NotImplementedError`) |
| `NameError` | dùng biến/hàm chưa định nghĩa hoặc gõ sai tên |
| `TypeError` | sai kiểu, vd `"1" + 1` |
| `IndentationError` | thụt lề sai |
| `SyntaxError` | sai cú pháp (thiếu `:`, thiếu ngoặc) |
| `assert None == ...` | quên `return` |

## 5. Bài tập — `bai_tap.py` (6 bài)
Làm xong chạy `python -m pytest nen_tang/m00_lam_quen -v`. **Bắt buộc:** ở mỗi bài, cố ý làm sai
một lần, đọc báo lỗi, rồi sửa đúng.

## 6. Git mỗi buổi
```bash
git status
git add .
git commit -m "M00: làm quen"
git push
```

## Câu hỏi tự kiểm tra
1. `def f(): print(5)` — `x = f()` thì `x` bằng gì?
2. Khối `if __name__ == "__main__":` dùng để làm gì?
3. Sự khác nhau giữa `pytest -k` và `pytest -x`?
