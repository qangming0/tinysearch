# Module 02 — Chuỗi (str)

**Mục tiêu:** xử lý văn bản thành thạo — kỹ năng số 1 cho NLP, tiền xử lý dữ liệu, viết prompt,
đọc output của LLM.
**Thời gian:** 2 tiếng · **Bài tập:** 30 bài (`bai_tap.py`)
**Lưu ý:** module này **chưa dùng vòng lặp** — mọi bài đều giải được bằng method có sẵn và slicing.

## 1. Tạo chuỗi
```python
s1 = "nháy kép"
s2 = 'nháy đơn'
s3 = """nhiều
dòng"""
s4 = "Dòng 1\nDòng 2\tcó tab"    # \n xuống dòng, \t tab, \\ dấu \, \" dấu "
s5 = r"C:\new\test"              # raw string: không xử lý \ (dùng cho regex, đường dẫn Windows)
```

## 2. Indexing & slicing — học thuộc
```
 chuỗi:   p   y   t   h   o   n
 chỉ số:  0   1   2   3   4   5
 âm:     -6  -5  -4  -3  -2  -1
```
| Cú pháp | Ý nghĩa | `"python"` → |
|---|---|---|
| `s[i]` | ký tự thứ i | `s[0]`=`'p'`, `s[-1]`=`'n'` |
| `s[a:b]` | từ a đến **trước** b | `s[1:4]`=`'yth'` |
| `s[:b]` | b ký tự đầu | `s[:3]`=`'pyt'` |
| `s[a:]` | từ a đến hết | `s[2:]`=`'thon'` |
| `s[-k:]` | k ký tự cuối | `s[-2:]`=`'on'` |
| `s[:-k]` | bỏ k ký tự cuối | `s[:-2]`=`'pyth'` |
| `s[1:-1]` | bỏ đầu và cuối | `'ytho'` |
| `s[::k]` | bước nhảy k | `s[::2]`=`'pto'` |
| `s[::-1]` | đảo ngược | `'nohtyp'` |
| `s[a:b:k]` | kết hợp | `s[1::2]`=`'yhn'` |

- Slicing **không bao giờ báo lỗi** khi vượt giới hạn: `"abc"[:100]` → `'abc'`. Indexing thì có: `"abc"[5]` → `IndexError`.
- Chuỗi **bất biến**: `s[0] = "P"` lỗi. Muốn "sửa" thì tạo chuỗi mới: `"P" + s[1:]`.

## 3. Toán tử với chuỗi
```python
>>> "ab" + "cd", "ab" * 3, "th" in "python", "x" not in "python"
>>> len("Việt Nam")                       # 8
>>> "apple" < "banana", "Z" < "a"         # so sánh theo mã Unicode
>>> ord("A"), chr(65), ord("a") - ord("A")   # 65, 'A', 32
```

## 4. Bảng method — chia nhóm
**Đổi hoa/thường:**
| Method | `"xin CHÀO bạn"` → |
|---|---|
| `.lower()` / `.upper()` | `'xin chào bạn'` / `'XIN CHÀO BẠN'` |
| `.title()` | `'Xin Chào Bạn'` |
| `.capitalize()` | `'Xin chào bạn'` (chỉ chữ đầu câu) |
| `.swapcase()` | `'XIN chào BẠN'` |

**Cắt khoảng trắng / ký tự:**
| Method | Ví dụ |
|---|---|
| `.strip()` / `.lstrip()` / `.rstrip()` | `"  a  ".strip()` → `'a'` |
| `.strip(chars)` | `"--a--".strip("-")` → `'a'` |
| `.removeprefix(p)` / `.removesuffix(s)` | `"file.txt".removesuffix(".txt")` → `'file'` |

**Tìm kiếm & kiểm tra:**
| Method | Ví dụ |
|---|---|
| `.find(sub)` | vị trí đầu tiên, không có → `-1` |
| `.rfind(sub)` | vị trí cuối cùng |
| `.index(sub)` | như find nhưng không có → **lỗi** |
| `.count(sub)` | đếm số lần xuất hiện |
| `.startswith(p)` / `.endswith(s)` | `True/False`; nhận cả tuple: `.endswith((".jpg", ".png"))` |
| `.isdigit()` `.isalpha()` `.isalnum()` `.isspace()` `.isupper()` `.islower()` | kiểm tra loại ký tự |

**Tách & ghép:**
| Method | Ví dụ |
|---|---|
| `.split()` | tách theo **mọi** khoảng trắng: `"a  b\nc".split()` → `['a','b','c']` |
| `.split(sep)` | `"a,b,,c".split(",")` → `['a','b','','c']` |
| `.split(sep, maxsplit)` | `"a=b=c".split("=", 1)` → `['a','b=c']` |
| `.rsplit(sep, 1)` | tách từ phải: `"a.b.c".rsplit(".", 1)` → `['a.b','c']` |
| `.splitlines()` | tách theo dòng |
| `.partition(sep)` | `"k: v".partition(":")` → `('k', ':', ' v')` — luôn ra 3 phần |
| `sep.join(list)` | `"-".join(["a","b"])` → `'a-b'` |

**Thay thế & căn lề:**
| Method | Ví dụ |
|---|---|
| `.replace(cũ, mới)` / `.replace(cũ, mới, n)` | thay tất cả / n lần đầu |
| `.center(w, ch)` `.ljust(w)` `.rjust(w)` | `"hi".center(6, "*")` → `'**hi**'` |
| `.zfill(w)` | `"7".zfill(3)` → `'007'` |

👉 Xem toàn bộ: `dir(str)`, tra một method: `help(str.partition)`.

## 5. f-string — định dạng chuyên sâu
```python
ten, x, n, p = "Minh", 3.14159, 1234567, 0.1234
f"{ten}"            # 'Minh'
f"{x:.2f}"          # '3.14'          — 2 chữ số thập phân
f"{n:,}"            # '1,234,567'     — phân cách hàng nghìn
f"{n:,.0f}"         # '1,234,567'
f"{p:.1%}"          # '12.3%'         — phần trăm
f"{7:03d}"          # '007'           — đệm số 0
f"{ten:>10}"        # '      Minh'    — căn phải độ rộng 10 (< trái, ^ giữa)
f"{ten:*^10}"       # '***Minh***'
f"{x=}"             # 'x=3.14159'     — debug nhanh
f"{ten.upper()} có {len(ten)} ký tự"   # gọi hàm/biểu thức trong {}
f"{{ngoặc nhọn}}"   # '{ngoặc nhọn}'  — in dấu { }
```
Chuỗi nhiều dòng với f-string (dùng làm **prompt template**):
```python
prompt = f"""Bạn là {vai_tro}.
Câu hỏi: {cau_hoi}
Trả lời:"""
```

## 6. Chuỗi phương thức nối tiếp (method chaining)
```python
"  Xin CHÀO  ".strip().lower().replace("chào", "hi")    # 'xin hi'
```
Đọc từ trái sang phải; mỗi bước trả chuỗi mới cho bước sau.

## 7. Mẫu biến đổi
**Bài gốc:** lấy phần mở rộng file `"report.final.pdf"` → `s.rsplit(".", 1)[1]` → `'pdf'`
- Lấy tên (bỏ đuôi) → `s.rsplit(".", 1)[0]` → `'report.final'`
- Nếu dùng `split(".")` thay `rsplit` → sai với tên có nhiều dấu chấm! Thử xem.
- Lấy tên miền email `"a@gmail.com"` → cùng ý tưởng: `s.split("@")[1]`
- Lấy username → `s.split("@")[0]`
- Lấy giá trị cấu hình `"lr = 0.01"` → `s.partition("=")[2].strip()`

**Bài gốc:** che số thẻ → `"*" * (len(s) - 4) + s[-4:]`
- Che email `minh@gmail.com` → `m***@gmail.com`: kết hợp `split("@")`, slicing, `*`
- Hiện 2 ký tự đầu và cuối → `s[:2] + "*" * (len(s) - 4) + s[-2:]`

## 8. Liên hệ AI/NLP
- Chuẩn hoá văn bản (`lower`, `strip`) là bước đầu của mọi pipeline NLP.
- **Agent** nhận output dạng `"search: thời tiết Hà Nội"` → `partition(":")` để tách *tên tool* và *tham số*.
- Prompt template = f-string nhiều dòng.
- Cắt ngắn văn bản cho vừa context window của LLM.

## 9. Lab
```python
>>> s = "Trí tuệ nhân tạo"
>>> s[0], s[-1], s[:3], s[-3:], s[::-1], s[::2], len(s)
>>> s.split(), s.lower().split(), " | ".join(s.split())
>>> s.find("nhân"), s.find("máy"), s.count("t"), s.lower().count("t")
>>> "a,b,,c".split(","), "a,b,,c".split(",", 1)
>>> "tool: search".partition(":"), "no colon".partition(":")
>>> f"{1/3:.3f}", f"{0.875:.0%}", f"{42:05d}", f"{'AI':^8}|"
```

## 10. Bài tập
| Cấp | Bài | Nội dung |
|---|---|---|
| 🟢 1 | 1–8 | indexing, slicing mọi kiểu, `len`, `*` |
| 🟡 2 | 9–19 | các method: lower, title, count, replace, split, join, find, center, zfill |
| 🟠 3 | 20–26 | tên file, email, che số thẻ, palindrome, định dạng tiền & %, ord/chr |
| 🔴 4 | 27–30 | prompt template, cắt ngắn văn bản, parse lệnh agent, làm sạch truy vấn |

## 11. Tự viết lại không nhìn (15 phút)
`ten_file_va_duoi`, `che_so_the`, `parse_lenh_agent`, `cat_ngan`, `dinh_dang_tien`.

## Câu hỏi tự kiểm tra
1. `"a b".split(" ")` vs `"a  b".split(" ")` vs `"a  b".split()` khác nhau thế nào?
2. `find` và `index` khác nhau ở đâu? Khi nào nên dùng cái nào?
3. Vì sao `s.lower()` không làm thay đổi `s`? Vậy làm sao để `s` thành chữ thường?
4. `partition` hơn `split(":")` ở điểm nào khi chuỗi **không** có dấu `:`?
