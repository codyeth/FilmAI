# Định dạng: Người nói ở góc (PiP) trên cảnh minh hoạ

Cảnh minh hoạ toàn màn (chuồng, tay làm, vật dụng), chị Thảo nói trong khung nhỏ ở góc. 45–75 s.

- Gen 2 loại clip: (a) Thảo nói trước máy (`prompt/01`, có tiếng) và (b) cảnh minh hoạ không người nói
  (`prompt/04` tay làm, hoặc cảnh chuồng; ghi "no speech, ambient farm sound only").
- `dung.json`: mục clip là file Thảo nói, thêm `"nen": "<file cảnh minh hoạ>"` → `xep_clip.py` đặt cảnh
  minh hoạ toàn màn, Thảo vào khung góc (`"pip": {"vi_tri": "duoi_phai", "co": 0.36}`), tiếng lấy từ clip Thảo.
- Phần NÊU VẤN ĐỀ và CTA nên để Thảo toàn màn (bỏ `nen`) cho gần gũi; các BƯỚC dùng PiP.
- Hai clip ghép cùng một mục phải cùng thời lượng sau cắt (lấy theo clip Thảo).
