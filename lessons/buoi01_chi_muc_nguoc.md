# Buổi 1 — Chỉ mục ngược (inverted index)

**Mục tiêu:** gõ "việt nam" → trả về các văn bản chứa cả hai từ.
**Thời gian:** 1–2 tiếng.
**File cần sửa:** `tinysearch/index.py` (chỉ chỗ `TODO`).
**Kiểm tra:** `python -m pytest tests/test_index.py -v` → 7 test xanh.

## Khái niệm
Thay vì mỗi lần tìm lại đọc hết mọi văn bản, ta chuẩn bị trước một "mục lục ngược":

```
"việt"  -> {0, 1}
"nam"   -> {0, 1}
"python"-> {2}
```

Tìm "việt nam" = lấy phần chung của {0,1} và {0,1} = {0,1}.

## Thứ tự làm
1. `tokenize` → chạy `python -m pytest tests/test_index.py -k tokenize -v`
2. `build_index` → `-k index_structure`
3. `search` → chạy toàn bộ test

## Gợi ý (chỉ đọc khi kẹt > 20 phút)
<details><summary>tokenize</summary>

Tìm hiểu `.lower()`, `.split()`. Để bỏ dấu câu: duyệt từng ký tự, giữ ký tự nào
`ch.isalnum()` hoặc `ch.isspace()`. Ghép lại bằng `"".join(...)`.
</details>

<details><summary>build_index</summary>

`for doc_id, text in docs.items():` rồi duyệt từng từ của `tokenize(text)`.
Nếu từ chưa có trong dict → tạo `set()` trước, rồi `.add(doc_id)`.
(Nâng cao: tra `dict.setdefault` hoặc `collections.defaultdict`.)
</details>

<details><summary>search</summary>

Với mỗi từ trong query lấy set tương ứng (từ không có → `set()`), rồi giao các set
bằng `&`. Cẩn thận: query toàn dấu câu → không có từ nào → trả `set()`.
</details>

## Câu hỏi tự kiểm tra (trả lời rồi gửi kèm code)
1. Vì sao dùng `set` cho doc_id mà không dùng `list`?
2. Với 1 triệu văn bản, chỉ mục ngược nhanh hơn "duyệt từng văn bản" ở điểm nào?
3. Tách từ theo khoảng trắng có vấn đề gì với tiếng Việt? (gợi ý: "thành phố" là 1 hay 2 từ?)

## Xong buổi
- [ ] 7/7 test xanh
- [ ] Trả lời 3 câu hỏi
- [ ] `git commit -m "Buổi 1: inverted index"`
- [ ] Gửi code + câu trả lời để review
