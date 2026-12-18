# TinySearch

Search engine & RAG **đa phương thức** (văn bản + hình ảnh) tự xây từ đầu bằng Python.

> 🚧 Đang xây dựng. Hướng dẫn học & lộ trình: xem [HUONG_DAN.md](HUONG_DAN.md).

## Tính năng (dự kiến)
- [ ] Chỉ mục ngược + tìm kiếm boolean
- [ ] TF-IDF, BM25 tự cài đặt
- [ ] Bộ đánh giá: Recall@k, MRR, nDCG
- [ ] Dense retrieval (embedding + cosine)
- [ ] Hybrid search + rerank
- [ ] Tìm ảnh bằng chữ (CLIP)
- [ ] RAG + agent

## Học bằng giao diện
```bash
python lab/server.py   # http://127.0.0.1:8765
```

## Chạy thử
```bash
pip install -r requirements.txt
python -m pytest -v
```
