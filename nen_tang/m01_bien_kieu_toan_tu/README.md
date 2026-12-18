# Module 01 — Biến, kiểu dữ liệu, toán tử

**Mục tiêu:** tính toán thành thạo, hiểu kiểu dữ liệu và chuyển công thức toán thành code.
**Thời gian:** 1.5–2 tiếng · **Bài tập:** 25 bài (`bai_tap.py`)

## 1. Biến
```python
>>> x = 10            # gán
>>> x = x + 1         # dùng giá trị cũ để tính giá trị mới
>>> x += 1            # viết tắt; tương tự -= *= /= //= %= **=
>>> a, b = 1, 2       # gán nhiều biến
>>> a, b = b, a       # hoán đổi — đặc sản Python
>>> so_luong_tu = 5   # đặt tên: chữ thường, nối bằng _, có nghĩa
```

## 2. Kiểu dữ liệu cơ bản
| Kiểu | Ví dụ | Ghi chú |
|---|---|---|
| `int` | `42`, `-7`, `1_000_000` | số nguyên, không giới hạn độ lớn |
| `float` | `3.14`, `1e-3`, `2.0` | số thực, **có sai số** |
| `bool` | `True`, `False` | thực chất là 1 và 0 |
| `str` | `"abc"` | chuỗi (Module 02) |
| `NoneType` | `None` | "không có giá trị" |

```python
>>> type(3), type(3.0), type(True), type(None)
>>> type(3).__name__          # 'int' — lấy tên kiểu dạng chuỗi
>>> isinstance(3, int)        # True
>>> True + True               # 2
```

## 3. Toán tử số học
| Toán tử | Ý nghĩa | Ví dụ | Kết quả |
|---|---|---|---|
| `+ - *` | cộng trừ nhân | `7 * 3` | `21` |
| `/` | chia thực (**luôn ra float**) | `7 / 2`, `6 / 2` | `3.5`, `3.0` |
| `//` | chia lấy phần nguyên (làm tròn **xuống**) | `7 // 2`, `-7 // 2` | `3`, `-4` |
| `%` | chia lấy dư | `7 % 3`, `10 % 2` | `1`, `0` |
| `**` | luỹ thừa | `2 ** 10`, `9 ** 0.5` | `1024`, `3.0` |
| `divmod(a, b)` | `(a // b, a % b)` | `divmod(17, 5)` | `(3, 2)` |

Thứ tự ưu tiên: `**` → `* / // %` → `+ -`. Không chắc thì **thêm ngoặc**.

### Mẫu dùng `//` và `%` cực hay gặp
```python
n % 2 == 0          # n chẵn?
n % k == 0          # n chia hết cho k?
n % 10              # chữ số hàng đơn vị
n // 10             # bỏ chữ số cuối: 1234 -> 123
(n // 10) % 10      # chữ số hàng chục
h, r = divmod(giay, 3600)   # đổi đơn vị thời gian
```

## 4. Toán tử so sánh & logic
```python
>>> 3 == 3, 3 != 4, 3 < 5 <= 5      # so sánh nối chuỗi được: 0 < x < 10
>>> True and False, True or False, not True
>>> (x > 0) and (x % 2 == 0)        # dương VÀ chẵn
```
**Truthiness:** những giá trị coi là `False`: `0`, `0.0`, `""`, `[]`, `{}`, `None`. Còn lại là `True`.
```python
>>> bool(0), bool(""), bool("0"), bool([]), bool([0]), bool(None)
```

## 5. Ép kiểu (type conversion)
```python
>>> int("42"), float("3.5"), str(42), bool(1)
>>> int(3.9), int(-3.9)        # cắt bỏ phần thập phân: 3, -3
>>> round(3.14159, 2)          # 3.14
>>> round(2.5), round(3.5)     # 2, 4  (!! làm tròn về số chẵn gần nhất)
>>> int("1010", 2), bin(10), hex(255)    # cơ số
>>> "12" + "30", int("12") + int("30")   # '1230' vs 42
```

## 6. Module `math`
```python
import math
math.pi, math.e
math.sqrt(16), math.pow(2, 3), math.exp(1), math.log(math.e), math.log10(100), math.log2(8)
math.floor(3.7), math.ceil(3.2)        # 3, 4
abs(-5), max(3, 7), min(3, 7)          # có sẵn, không cần import
math.isclose(0.1 + 0.2, 0.3)           # True
```

## 7. ⚠️ Sai số số thực
```python
>>> 0.1 + 0.2
0.30000000000000004
>>> 0.1 + 0.2 == 0.3
False
>>> abs((0.1 + 0.2) - 0.3) < 1e-9
True
```
**Không bao giờ so sánh float bằng `==`.** Đây là lý do test dùng `pytest.approx`.

## 8. Từ công thức toán → code
| Toán | Python |
|---|---|
| $\sqrt{x^2 + y^2}$ | `math.sqrt(x**2 + y**2)` hoặc `(x**2 + y**2) ** 0.5` |
| $\frac{a+b}{2}$ | `(a + b) / 2` ← nhớ ngoặc! |
| $e^{-x}$ | `math.exp(-x)` |
| $\sigma(x)=\frac{1}{1+e^{-x}}$ | `1 / (1 + math.exp(-x))` |
| $\max(0, x)$ | `max(0, x)` |
| $P(1+r)^n$ | `P * (1 + r) ** n` |

## 9. Mẫu biến đổi — một bài, nhiều phiên bản
Bài gốc: *lấy chữ số hàng đơn vị* → `n % 10`
- Đổi thành *hàng chục* → `(n // 10) % 10`
- Đổi thành *hàng trăm* → `(n // 100) % 10`
- Số âm cũng đúng → `abs(n) % 10`
- *Tổng 3 chữ số* → cộng 3 biểu thức trên
- *Số đó chẵn không* → `n % 2 == 0` (cùng ý tưởng: dùng `%` để kiểm tra)

Bài gốc: *đổi giây → (giờ, phút, giây)* → `divmod` hai lần
- Đổi thành *ngày, giờ, phút, giây* → thêm một lần `divmod(..., 86400)` ở đầu
- Định dạng `"01:02:03"` → `f"{h:02d}:{m:02d}:{s:02d}"`

## 10. Lab — gõ thử trong REPL trước khi làm bài
```python
>>> 17 // 5, 17 % 5, divmod(17, 5), -17 // 5, -17 % 5
>>> 2 ** 0.5, 8 ** (1/3)
>>> int("7") * 3, "7" * 3
>>> round(1.005, 2)         # vì sao ra 1.0 chứ không phải 1.01? (sai số float!)
>>> 1e3, 2.5e-2, 1_000_000
>>> import math; math.ceil(7 / 2), -(-7 // 2)    # hai cách làm tròn lên
```

## 11. Bài tập
| Cấp | Bài | Nội dung |
|---|---|---|
| 🟢 1 | 1–6 | toán tử cơ bản, `//`, `%`, `round` |
| 🟡 2 | 7–14 | ép kiểu, tách chữ số, `divmod`, f-string số, năm nhuận, truthiness |
| 🟠 3 | 15–20 | công thức nhiều bước, cơ số 2, làm tròn lên |
| 🔴 4 | 21–25 | sigmoid, ReLU, MSE, chuẩn hoá min-max, so sánh float |

```bash
python -m pytest nen_tang/m01_bien_kieu_toan_tu -v
python -m pytest nen_tang/m01_bien_kieu_toan_tu -k b07 -v     # chấm riêng bài 7
```

## 12. Tự viết lại không nhìn (cuối module, 15 phút)
Mở file trống, không xem tài liệu, viết lại: `doi_giay`, `la_nam_nhuan`, `sigmoid`, `tong_chu_so_3`,
`lam_tron_len`. Chạy thử với vài giá trị.

## Câu hỏi tự kiểm tra
1. `7 / 2`, `7 // 2`, `-7 // 2`, `7 % -2` lần lượt ra gì? Giải thích `-7 // 2`.
2. Vì sao `0.1 + 0.2 != 0.3`? Trong ML điều này ảnh hưởng gì khi so sánh loss?
3. `bool("False")` ra gì? Vì sao?
4. Khi `x` rất âm (vd -1000), `math.exp(-x)` trong sigmoid có vấn đề gì?
