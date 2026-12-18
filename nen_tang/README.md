# Giai đoạn 0 — Python nền tảng vững

Mục tiêu: **tự tay code thành thạo**, đủ nền để sau này tự viết Machine Learning, Deep Learning
(PyTorch), RAG và Agent — không phụ thuộc vibe coding.

## Cách học một module

Mỗi module là một thư mục gồm 3 file:

| File | Vai trò |
|---|---|
| `README.md` | Lý thuyết + **bảng tra lệnh** + Lab gõ thử + **mẫu biến đổi** |
| `bai_tap.py` | 25–32 bài, chia **4 cấp**, điền vào chỗ `TODO` |
| `test_bai_tap.py` | Chấm tự động — **không sửa** |

**4 cấp độ trong mỗi module:**
- 🟢 **Cấp 1 — Làm quen lệnh:** mỗi bài luyện đúng 1 lệnh/khái niệm, 1–2 dòng.
- 🟡 **Cấp 2 — Biến thể:** cùng lệnh nhưng đổi điều kiện/tham số → học cách *sửa* code cho bài mới.
- 🟠 **Cấp 3 — Kết hợp:** ghép nhiều lệnh để giải một bài toán.
- 🔴 **Cấp 4 — Ứng dụng AI/ML:** bài toán thật liên quan ML, NLP, Agent.

**Quy trình mỗi buổi (1.5–2 tiếng):**
1. Đọc README, **gõ lại mọi ví dụ trong REPL** (không copy-paste) — 30'
2. Làm bài theo thứ tự, chấm từng bài: `python -m pytest nen_tang/m01_bien_kieu_toan_tu -k ten_ham -v`
3. Hết cấp nào → commit cấp đó.
4. Cuối module: làm phần **"Tự viết lại không nhìn"** trong README.
5. Gửi code để review → nhận nhận xét + bài bổ sung nếu yếu phần nào.

**Tiêu chí qua module:** 100% test xanh + làm được phần "Tự viết lại không nhìn" ≥ 80%.

## Lộ trình 17 module (~5–6 tuần)

| # | Module | Trọng tâm | Vì sao cần cho AI | Trạng thái |
|---|---|---|---|---|
| 00 | Làm quen | terminal, REPL, chạy file, pytest, git | Quy trình làm việc hằng ngày | ✅ |
| 01 | Biến, kiểu, toán tử | int/float/bool/None, `// % **`, ép kiểu, math | Công thức loss, activation | ✅ |
| 02 | Chuỗi | slicing, ~30 method, f-string, unicode | Tiền xử lý NLP, prompt | ✅ |
| 03 | Điều kiện & vòng lặp | if/elif, ternary, match, for/while, break, mẫu tích luỹ | Vòng huấn luyện, agent loop | ✅ |
| 04 | Hàm | default/keyword args, `*args **kwargs`, scope, lambda, đệ quy, closure, decorator, type hints | Mọi code ML đều là hàm; decorator trong FastAPI, tool agent | ⏳ |
| 05 | List & tuple | method, copy vs tham chiếu, ma trận lồng, comprehension, zip, unpacking | Batch dữ liệu, ma trận | ⏳ |
| 06 | Dict & set | comprehension, dict lồng, Counter, defaultdict | Vocab, config, JSON từ API | ⏳ |
| 07 | Thuật toán cơ bản | Big-O, binary search, sort, two pointers, sliding window, stack/queue, heapq | Phỏng vấn, top-k retrieval | ⏳ |
| 08 | File & dữ liệu | text, JSON, CSV, JSONL, pathlib, os | Đọc dataset | ⏳ |
| 09 | Lỗi & debug | try/except/finally, raise, custom exception, logging, debugger | Code chạy ổn định, gọi API lỗi | ⏳ |
| 10 | OOP | class, kế thừa, `super`, dunder (`__len__ __getitem__ __call__`), property, dataclass, ABC | `nn.Module`, `Dataset` của PyTorch, Agent/Tool class | ⏳ |
| 11 | Iterator & generator | `iter/next`, `yield`, generator expression, itertools, functools | DataLoader, streaming LLM | ⏳ |
| 12 | Module, package, testing | import, package, typing, tự viết pytest | Tổ chức dự án lớn | ⏳ |
| 13 | Regex & xử lý văn bản | `re`, làm sạch text, tách câu | NLP, parse output LLM | ⏳ |
| 14 | NumPy | array, shape, indexing, broadcasting, axis, vector hoá, matmul | Nền tảng của mọi thư viện DL | ⏳ |
| 15 | Pandas & Matplotlib | DataFrame, lọc, groupby, vẽ biểu đồ | Phân tích dữ liệu, vẽ loss | ⏳ |
| 16 | API & async | HTTP, requests, JSON API, `async/await`, biến môi trường | Gọi LLM, Agent gọi tool | ⏳ |

Sau Giai đoạn 0 → **Giai đoạn 1: TinySearch** (search engine, PyTorch, CV, RAG, Agent) như lộ trình
trong `HUONG_DAN.md`.

## Lịch gợi ý
| Tuần | Module |
|---|---|
| 1 | 00, 01, 02, 03 |
| 2 | 04, 05, 06 |
| 3 | 07, 08, 09 |
| 4 | 10, 11, 12 |
| 5 | 13, 14 |
| 6 | 15, 16 |

Chậm hơn cũng được — **nắm chắc quan trọng hơn nhanh.**
