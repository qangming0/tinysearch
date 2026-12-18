# Module 03 — Điều kiện & vòng lặp

**Mục tiêu:** điều khiển luồng chương trình và thuộc lòng các **mẫu vòng lặp** — nền của mọi
thuật toán, vòng huấn luyện mô hình và vòng lặp của agent.
**Thời gian:** 2–3 tiếng (có thể chia 2 buổi) · **Bài tập:** 32 bài
Được dùng: str và mọi thứ ở M01–M02, `list` ở mức cơ bản (`[]`, `.append()`, `len`, `lst[i]`).

## 1. if / elif / else
```python
if diem >= 8:
    loai = "Giỏi"
elif diem >= 6.5:        # chỉ kiểm tra khi nhánh trên SAI
    loai = "Khá"
else:
    loai = "Trung bình"
```
- Thụt lề 4 dấu cách. Dấu `:` cuối dòng điều kiện.
- Kiểm tra **từ trên xuống**, dừng ở nhánh đúng đầu tiên → sắp thứ tự từ **hẹp đến rộng**.
- Điều kiện kép: `if 0 <= x < 10`, `if x > 0 and x % 2 == 0`, `if not ds`, `if c in "aeiou"`.

**Biểu thức điều kiện (ternary) — 1 dòng:**
```python
nhan = "chẵn" if n % 2 == 0 else "lẻ"
gia = 0 if tuoi < 6 else 50000
```

**Return sớm (guard clause)** — giúp code phẳng, dễ đọc:
```python
def chia(a, b):
    if b == 0:
        return None        # xử lý trường hợp đặc biệt trước
    return a / b
```

**match-case** (Python 3.10+) — so khớp nhiều giá trị:
```python
match lenh:
    case "search":
        ...
    case "quit" | "exit":   # nhiều giá trị
        ...
    case _:                 # mặc định
        ...
```

## 2. Vòng lặp for
```python
for ch in "abc": ...                 # duyệt chuỗi
for x in [3, 1, 2]: ...              # duyệt list
for i in range(5): ...               # 0..4
for i in range(2, 6): ...            # 2..5
for i in range(0, 10, 2): ...        # 0, 2, 4, 6, 8
for i in range(5, 0, -1): ...        # 5, 4, 3, 2, 1
for i, x in enumerate(ds): ...       # chỉ số + phần tử
for i, x in enumerate(ds, start=1): ...   # đánh số từ 1
for i in range(len(ds)): ...         # duyệt theo chỉ số (khi cần ds[i+1], ds[i-1]...)
```

## 3. while — khi chưa biết trước số vòng
```python
while n > 0:
    chu_so = n % 10
    n //= 10                # QUAN TRỌNG: phải thay đổi điều kiện, không thì lặp vô hạn
```
`Ctrl+C` để dừng nếu lỡ lặp vô hạn.

## 4. break, continue, else
```python
for x in ds:
    if x < 0:
        continue           # bỏ qua x này, sang x tiếp theo
    if x > 100:
        break              # thoát hẳn vòng lặp
for x in ds:
    if x == muc_tieu:
        break
else:                      # chạy khi vòng lặp KHÔNG bị break
    print("không tìm thấy")
```

## 5. ⭐ Các mẫu vòng lặp — học thuộc
Hầu hết bài toán chỉ là **biến thể** của các mẫu sau. Khi gặp bài mới, hỏi: *"bài này thuộc mẫu nào?"*

**Mẫu 1 — Tích luỹ (cộng dồn):**
```python
tong = 0                    # giá trị khởi đầu
for x in ds:
    tong += x               # cập nhật
```
Biến thể: đổi khởi đầu và phép toán → **tích** (`tich = 1`, `tich *= x`), **chuỗi** (`s = ""`, `s += ch`), **list** (`kq = []`, `kq.append(x)`).

**Mẫu 2 — Đếm có điều kiện:**
```python
dem = 0
for x in ds:
    if dieu_kien(x):
        dem += 1
```
Biến thể: đếm số chẵn, đếm nguyên âm, đếm từ khoá... chỉ đổi điều kiện.

**Mẫu 3 — Lọc:**
```python
kq = []
for x in ds:
    if dieu_kien(x):
        kq.append(x)        # hoặc append(bien_doi(x)) → lọc + biến đổi
```

**Mẫu 4 — Tìm max/min (giữ "kỷ lục"):**
```python
lon_nhat = ds[0]
for x in ds[1:]:
    if x > lon_nhat:
        lon_nhat = x
```
Biến thể: tìm **vị trí** max (lưu thêm `i`), tìm từ **dài nhất**, min (đổi `>` thành `<`).

**Mẫu 5 — Cờ hiệu / tìm kiếm (dừng sớm):**
```python
for x in ds:
    if dieu_kien(x):
        return True         # thấy là dừng ngay
return False                # duyệt hết không thấy
```
Biến thể: số nguyên tố, có số âm không, có từ khoá không...

**Mẫu 6 — Tách chữ số bằng while:**
```python
while n > 0:
    chu_so = n % 10         # lấy chữ số cuối
    ...                      # dùng chu_so
    n //= 10                # bỏ chữ số cuối
```
Biến thể: tổng chữ số, đếm chữ số, đảo số, kiểm tra số đối xứng.

**Mẫu 7 — Vòng lặp lồng nhau:**
```python
for i in range(1, n + 1):          # mỗi dòng
    dong = ""
    for j in range(i):             # mỗi ký tự trong dòng
        dong += "*"
```

**Mẫu 8 — Cập nhật theo bước (vòng huấn luyện):**
```python
x = x0
for buoc in range(so_buoc):
    grad = dao_ham(x)
    x = x - lr * grad              # gradient descent — trái tim của deep learning!
```

## 6. Mẫu biến đổi — ví dụ cụ thể
| Bài | Mẫu | Thay đổi so với bài gốc "tổng 1..n" |
|---|---|---|
| Tổng 1..n | Tích luỹ | — |
| Tổng số chẵn ≤ n | Tích luỹ | `range(2, n+1, 2)` hoặc thêm `if i % 2 == 0` |
| Giai thừa | Tích luỹ | khởi đầu `1`, phép `*=` |
| Đếm số chia hết cho 3 | Đếm | `+= 1` có điều kiện thay cho `+= i` |
| Danh sách số chia hết cho 3 | Lọc | `append(i)` thay cho `+= 1` |
| Số nhỏ nhất chia hết cho 7 và > n | Cờ hiệu | `while`, gặp là `return` |

## 7. Liên hệ AI
- **Training loop:** `for epoch in range(E): for batch in data: ... cập nhật trọng số` = mẫu 8 lồng mẫu 1.
- **Agent loop:** `while chưa xong: hỏi LLM → match tên tool → gọi tool → nếu "finish" thì break`.
- **Đếm từ khoá** = bước đầu của search engine (Module TinySearch).

## 8. Lab
```python
>>> list(range(5)), list(range(2, 10, 3)), list(range(5, 0, -1))
>>> for i, c in enumerate("abc", start=1): print(i, c)
>>> n = 1234
>>> while n > 0: print(n % 10); n //= 10
>>> [i for i in range(3)]   # (sẽ học ở M05 — chỉ xem thử)
>>> "chẵn" if 7 % 2 == 0 else "lẻ"
```

## 9. Bài tập
| Cấp | Bài | Nội dung |
|---|---|---|
| 🟢 1 | 1–8 | if/elif/else, ternary, điều kiện kép, match-case |
| 🟡 2 | 9–17 | for/range mọi kiểu, while tách chữ số — các bài **cùng mẫu khác chi tiết** |
| 🟠 3 | 18–28 | max/min, cờ hiệu, số nguyên tố, lồng nhau, enumerate, Euclid |
| 🔴 4 | 29–32 | Fibonacci, mô phỏng đoán số, **gradient descent**, đếm từ khoá |

Ở cấp 2, sau khi xong mỗi bài, **ghi ra comment** bài đó thuộc mẫu nào.

## 10. Tự viết lại không nhìn (20 phút)
`la_so_nguyen_to`, `dao_so`, `vi_tri_max`, `tam_giac_sao`, `gradient_descent_1d`.

## Câu hỏi tự kiểm tra
1. Vì sao trong `fizzbuzz` phải kiểm tra chia hết cho 15 **trước** 3 và 5?
2. Kiểm tra số nguyên tố chỉ cần thử ước đến √n — vì sao?
3. `for ... else` khác gì với đặt code ngay sau vòng lặp?
4. Trong gradient descent, `lr` quá lớn thì sao? Quá nhỏ thì sao? (thử với bài 31)
