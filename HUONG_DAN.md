# Hướng dẫn dự án TinySearch

Dự án tự học để luyện **code Python tự tay**, đồng thời phủ **NLP, Computer Vision, RAG & Agent**,
và trở thành dự án chính trong CV khi ứng tuyển AI Collaborator / Intern.

---

## 1. Luật chơi
1. **Tự gõ code.** Được hỏi AI về *khái niệm*, không xin *lời giải*.
2. **Test trước, code sau.** Mỗi buổi có sẵn test — làm tới khi xanh hết.
3. **Kẹt > 20 phút** → hỏi, nhận gợi ý từng bước nhỏ.
4. **Mỗi buổi 1 commit**, gửi code + câu trả lời để review.
5. **Giải thích được từng dòng.** Không giải thích được = chưa xong.

---

## 2. Cài đặt (làm 1 lần)

### Bước 1 — Cài công cụ
- **Python 3.10+**: https://www.python.org/downloads/ (Windows: tick "Add Python to PATH")
- **Git**: https://git-scm.com/downloads
- **VS Code** + extension **Python**: https://code.visualstudio.com/

Kiểm tra trong terminal:
```bash
python --version    # macOS/Linux có thể là python3
git --version
```

### Bước 2 — Giải nén dự án & mở bằng VS Code
Giải nén `tinysearch.zip` → VS Code → File → Open Folder → chọn thư mục `tinysearch`.
Mở terminal trong VS Code: `` Ctrl+` ``.

### Bước 3 — Tạo môi trường ảo
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```
Thấy `(.venv)` đầu dòng lệnh là đúng. **Mỗi lần mở lại dự án đều phải activate.**

### Bước 4 — Chạy test lần đầu
```bash
python -m pytest -v
```
Thấy **7 failed** (`NotImplementedError`) là **ĐÚNG** — bạn chưa viết code mà.

### Bước 5 — Khởi tạo Git & GitHub
```bash
git init
git add .
git commit -m "Khởi tạo dự án TinySearch"
```
Tạo repo **tinysearch** (public) trên GitHub, rồi làm theo lệnh GitHub hiện ra
(`git remote add origin ...` và `git push -u origin main`).

> Không cài được trên máy? Dùng Google Colab tạm: upload thư mục, chạy `!python -m pytest -v`.

---

## 3. Cấu trúc thư mục
```
tinysearch/
├── HUONG_DAN.md        ← file này
├── README.md           ← giới thiệu dự án (cho nhà tuyển dụng đọc)
├── requirements.txt    ← thư viện cần cài
├── tinysearch/         ← code chính của bạn
│   └── index.py        ← Buổi 1
├── tests/              ← test có sẵn, không sửa
├── data/               ← dữ liệu
├── lessons/            ← đề bài từng buổi
└── notebooks/          ← thử nghiệm Jupyter
```

---

## 4. Lộ trình 12 tuần (1–2 tiếng/ngày)

| Giai đoạn | Tuần | Xây gì | Học gì |
|---|---|---|---|
| **1. Python & IR cổ điển** | 1 | Tách từ, chỉ mục ngược | string, list, dict, set, hàm, pytest |
| | 2 | TF-IDF → BM25 | vòng lặp, toán → code |
| | 3 | Recall@k, MRR, nDCG + bộ dữ liệu đánh giá | file I/O, JSON |
| **2. Deep learning qua NLP** | 4 | PyTorch cơ bản: tensor, autograd, vòng huấn luyện | PyTorch |
| | 5 | Tự huấn luyện mô hình phân loại văn bản nhỏ | Dataset, DataLoader, loss |
| | 6 | Tokenizer, attention, embedding → dense retrieval | Transformers, numpy |
| **3. Computer Vision** | 7 | Tự huấn luyện CNN trên CIFAR-10 | Conv, augmentation |
| | 8 | CLIP: gõ chữ tìm ảnh trong TinySearch | Multimodal embedding |
| **4. RAG & Agent** | 9 | Hybrid search + rerank, RAG gọi LLM | API, xử lý lỗi |
| | 10 | Agent tự chọn công cụ tìm kiếm (chữ/ảnh) | Thiết kế hệ thống |
| **5. Hoàn thiện** | 11–12 | Bảng đánh giá, demo, README, đẩy GitHub | Trình bày dự án |

### Mốc ứng tuyển
- **Sau tuần 6** → nộp **AI Engineer Collaborator – VNG GreenNode** (TP.HCM).
- **Tuần 8–10** → nộp **NVIDIA Intern 2027** (KHAI Agentic AI Platform, AI Agent Platform).
- **Song song (tuỳ chọn):** xin trợ lý nghiên cứu ở lab NLP/IR, hoặc việc AI evaluation remote.

### Luyện phỏng vấn song song
- Tuần 1–4: 1–2 bài LeetCode **Easy**/ngày (tự gõ).
- Tuần 5+: chuyển **Medium** — array, hash map, two pointers, heap, sorting.

---

## 5. Theo dõi tiến độ
- [ ] Cài đặt xong, 7 test chạy (đỏ)
- [ ] Buổi 1 — Chỉ mục ngược (`lessons/buoi01_chi_muc_nguoc.md`)
- [ ] Buổi 2 — TF-IDF
- [ ] Buổi 3 — BM25
- [ ] Buổi 4 — Bộ đánh giá
- [ ] … (bài mới sẽ được thêm vào `lessons/` sau mỗi buổi review)

## 6. Cách gửi bài để review
Dán vào chat: (1) code file vừa sửa, (2) kết quả `pytest`, (3) câu trả lời câu hỏi tự kiểm tra,
(4) chỗ nào còn mơ hồ.
