# Hướng dẫn dự án TinySearch

Dự án tự học để **code Python thành thạo bằng tay**, rồi xây một search engine + RAG + Agent đa
phương thức (NLP + Computer Vision) làm dự án chính trong CV khi ứng tuyển AI Collaborator / Intern.

---

## 1. Luật chơi
1. **Tự gõ code.** Được hỏi AI về *khái niệm*, không xin *lời giải*.
2. **Gõ lại mọi ví dụ** trong README vào REPL — không copy-paste.
3. **Test trước, code sau.** Làm tới khi test xanh. **Không sửa file test.**
4. **Kẹt > 20 phút** → hỏi, nhận gợi ý từng bước nhỏ.
5. **Giải thích được từng dòng.** Không giải thích được = chưa xong.
6. Mỗi cấp/bài xong → commit. Mỗi module xong → gửi review.

---

## 2. Cài đặt (đã làm)
```bash
conda activate tinysearch      # mỗi lần mở lại dự án
python -m pytest -q            # chạy toàn bộ test
```
Lần đầu sẽ thấy tất cả **failed** (`NotImplementedError`) — đúng, vì bạn chưa viết code.

## 2b. Học bằng giao diện — TinySearch Lab (khuyên dùng)
```bash
conda activate tinysearch
python lab/server.py          # tự mở http://127.0.0.1:8765
```
- Cột trái: module + tiến độ. Tab **Bài học**: lý thuyết + REPL gõ thử. Tab **Bài tập**: viết từng hàm.
- Code **tự lưu thẳng vào** `nen_tang/<module>/bai_tap.py` → sửa ở Lab hay ở VS Code đều được
  (quay lại tab Lab là tự nạp lại từ file).
- **Chấm bài** (Ctrl+Enter) chạy **pytest thật** trên máy bạn — đúng như `python -m pytest`.
- Lặp vô hạn → tự dừng sau 12 giây. Lỗi cú pháp → chỉ rõ hàm và dòng.
- Nút **Commit** = `git add nen_tang && git commit`. Đẩy lên GitHub vẫn dùng `git push`.
- Dừng server: `Ctrl+C` trong terminal.

---

## 3. Cấu trúc thư mục
```
tinysearch/
├── HUONG_DAN.md          ← file này
├── README.md             ← giới thiệu dự án (cho nhà tuyển dụng)
├── pytest.ini            ← cấu hình pytest
├── lab/                ← giao diện học: python lab/server.py
├── nen_tang/             ← GIAI ĐOẠN 0: Python nền tảng
│   ├── README.md         ← lộ trình 17 module — ĐỌC ĐẦU TIÊN
│   ├── m00_lam_quen/
│   │   ├── README.md     ← lý thuyết + bảng lệnh + mẫu biến đổi
│   │   ├── bai_tap.py    ← bài tập 4 cấp
│   │   └── test_bai_tap.py
│   ├── m01_bien_kieu_toan_tu/
│   ├── m02_chuoi/
│   └── m03_dieu_kien_vong_lap/
├── tinysearch/           ← GIAI ĐOẠN 1: code dự án search engine
│   └── index.py
├── tests/                ← test của dự án TinySearch
├── data/                 ← dữ liệu
└── notebooks/            ← nháp, LeetCode, thử nghiệm
```

---

## 4. Lộ trình tổng thể

### Giai đoạn 0 — Python nền tảng (~5–6 tuần)
Chi tiết: [`nen_tang/README.md`](nen_tang/README.md). 17 module, mỗi module 25–32 bài chia 4 cấp
(làm quen → biến thể → kết hợp → ứng dụng AI), từ biến/vòng lặp đến OOP, generator, NumPy, API, async.

### Giai đoạn 1 — TinySearch (~10 tuần)
| Phần | Nội dung | Mảng |
|---|---|---|
| 1 | Chỉ mục ngược, TF-IDF, BM25, bộ đánh giá Recall@k/MRR/nDCG | IR, NLP cổ điển |
| 2 | PyTorch: huấn luyện mô hình phân loại văn bản, embedding, dense retrieval | Deep learning, NLP |
| 3 | CNN trên CIFAR-10, CLIP tìm ảnh bằng chữ | Computer Vision, multimodal |
| 4 | Hybrid search + rerank, RAG, Agent chọn tool | LLM, Agent |
| 5 | Đánh giá, demo, README, GitHub | Trình bày dự án |

### Mốc ứng tuyển
- Xong Giai đoạn 0 + phần 1–2 của Giai đoạn 1 → nộp **AI Engineer Collaborator – VNG GreenNode**.
- Có bản multimodal/agent → nộp **NVIDIA Intern 2027** (KHAI Agentic AI Platform, AI Agent Platform).
- Song song (tuỳ chọn): trợ lý nghiên cứu ở lab NLP/IR, hoặc việc AI evaluation remote.

### Luyện phỏng vấn song song
- Từ Module 03: mỗi ngày 1 bài LeetCode **Easy** (tự gõ).
- Từ Module 07: chuyển **Medium**.

---

## 5. Theo dõi tiến độ
**Giai đoạn 0**
- [ ] M00 Làm quen (6 bài)
- [ ] M01 Biến, kiểu, toán tử (26 bài)
- [ ] M02 Chuỗi (30 bài)
- [ ] M03 Điều kiện & vòng lặp (32 bài)
- [ ] M04 Hàm · [ ] M05 List & tuple · [ ] M06 Dict & set · [ ] M07 Thuật toán cơ bản
- [ ] M08 File & dữ liệu · [ ] M09 Lỗi & debug · [ ] M10 OOP · [ ] M11 Iterator & generator
- [ ] M12 Module & testing · [ ] M13 Regex · [ ] M14 NumPy · [ ] M15 Pandas & Matplotlib
- [ ] M16 API & async

**Giai đoạn 1** — bắt đầu sau M16.

---

## 6. Cách gửi bài để review
Dán vào chat: (1) code các bài vừa làm (hoặc link commit GitHub), (2) dòng cuối của `pytest`,
(3) câu trả lời "Câu hỏi tự kiểm tra", (4) bài nào thấy mơ hồ / phải tra nhiều.
