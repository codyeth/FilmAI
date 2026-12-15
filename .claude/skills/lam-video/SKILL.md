---
name: lam-video
description: Quy trình sản xuất video AI theo từng bước có duyệt (ý tưởng từ kho kiến thức → kịch bản phim ~1 phút (vấn đề → tranh cãi → Thảo gỡ rối hai chiều → tổng kết + cảnh báo → CTA + lưu video) → gen trên Google Flow → dựng, chữ nổi, logo, watermark → kiểm duyệt chấm điểm → vòng phản hồi cải tiến). Dùng khi người dùng muốn làm video mới cho kênh (mẹo nói trước máy, phim drama, trả lời bình luận, người nói ở góc…), hỏi "làm video tiếp", "lên ý tưởng", "viết kịch bản", "chấm điểm video".
---

# Làm video AI theo quy trình có duyệt

Bộ phối hợp 4 agent (trong `.claude/agents/`) + công cụ trong `tools/`. Bạn (phiên chính) là **người điều phối**:
gọi agent, đưa kết quả cho người dùng duyệt, và tự làm phần cần trình duyệt/xin phép (Flow). Agent chạy nền
không hỏi được người dùng, nên mọi điểm duyệt đều do phiên chính hỏi.

Đọc trước: `CLAUDE.md` (luật credit), `BAI-HOC.md`, `SOAT.md`, `kenh/<kenh>/kenh.json`,
`kenh/<kenh>/so-tay-bien-tap.md` (bài học từ các lần người dùng sửa, **luật cao nhất về nội dung**),
và `cong-thuc.md` trong thư mục skill này.

## Các bước (mỗi bước có điểm DỪNG chờ duyệt)

| # | Việc | Ai làm | Đầu ra | DỪNG hỏi |
|---|---|---|---|---|
| 0 | Chọn kênh + định dạng (`dinh-dang/*.md`) | phiên chính | mã dự án `du_an/<ma>` | nếu chưa rõ |
| 1 | Đề xuất 3–5 ý tưởng không trùng | agent `dao-dien` (đọc kho qua `chuyen-gia-chan-nuoi`) | bảng ý tưởng | **chọn ý tưởng** |
| 2 | Kịch bản lời + bảng clip theo công thức | `dao-dien` → `chuyen-gia-chan-nuoi` soát đúng/sai | `du_an/<ma>/kich_ban_loi.md` | **duyệt kịch bản** |
| 3 | Kịch bản Flow (`kich_ban.json`), ảnh cần có, chữ nổi, gói + dự toán | agent `san-xuat` | `kich_ban.json`, `goi_<ma>.json`, `dung.json` nháp | **duyệt + đồng ý credit** |
| 4 | Gen trên Flow: clip có Thảo tạo tay với @ME, clip khác qua tool | phiên chính (trình duyệt) | `clips/*.mp4` | chỉ chạy khi được phép |
| 5 | Soát clip, dựng, chữ nổi, logo, watermark | `san-xuat` (soát) + `tools/xep_clip.py` | `final.mp4` | gen lại > 3 clip thì hỏi |
| 6 | Kiểm duyệt chấm điểm | agent `kiem-duyet` | `du_an/<ma>/cham_diem.md` | **giao bản final** |
| 7 | Vòng phản hồi | phiên chính | `phan-hoi.md`, `so-tay-bien-tap.md`, `da-lam.md`, thẻ kho | hỏi số liệu sau đăng |

### Bước 1–2: ý tưởng và kịch bản
- Gọi `dao-dien` với: kênh, định dạng, (tuỳ chọn) chủ đề người dùng gợi ý. Nó đọc `kenh/<kenh>/da-lam.md`
  để không trùng và chọn thẻ trong `kho-kien-thuc/`.
- In cho người dùng: bảng ý tưởng (thẻ nguồn, hook 1 câu, vì sao hay). Chờ chọn.
- Kịch bản lời phải in ra chat dạng bảng: phần công thức | mã clip | giây | ai nói | câu thoại | chữ nổi trên màn.
- Gọi `chuyen-gia-chan-nuoi` soát đúng/sai kỹ thuật trước khi đưa người dùng. Thẻ `can_chuyen_gia: co`
  → ghi rõ "cần bác sĩ thú y/kỹ thuật duyệt trước khi đăng".
- Hỏi: "Duyệt kịch bản hay cần sửa gì?". Mỗi lần người dùng sửa: sửa kịch bản **và** ghi bài học tổng quát
  vào `so-tay-bien-tap.md` (mục "Bài học", có ngày, ví dụ trước/sau) để video sau không lặp lỗi.

### Bước 3: kịch bản Flow
- Gọi `san-xuat` với kịch bản lời đã duyệt. Nó viết `kich_ban.json` theo `CLAUDE.md`, chạy `prompt_mau.py`
  và `goi.py`, soát mục A `SOAT.md`, viết `dung.json` nháp có `chu` (chữ nổi), `kenh`, `endcard` (nếu dùng).
- Đề xuất cách gen tốt nhất (tool hàng loạt hay tạo tay thẻ "Tôi" cho cảnh cận quan trọng) + tổng credit.
- In bảng clip + dự toán. Hỏi duyệt và xin phép chạy.

### Bước 4–5: gen và dựng
- Clip có chị Thảo: tạo tay trên trang project Flow, gắn thẻ @ME ("Tôi") theo `prompt_tay_<id>.txt`
  (cách làm trong CLAUDE.md, mục Nhân vật Thảo). Tải từng clip về, đặt tên `<MA>-<id>.mp4` trong `clips/`.
- Clip không có Thảo: làm đúng mục "Điều khiển tool Flow" trong `CLAUDE.md`.
- `python tools/to_khung.py du_an/<ma>/clips/` + nghe lời → `san-xuat` điền in/out vào `dung.json` (cắt sát,
  bỏ lặng, `toc_do` 1.05–1.1) → `python tools/xep_clip.py <ma>` (tự gắn chữ nổi, logo, watermark ẩn theo kênh).

### Bước 6: kiểm duyệt
- Gọi `kiem-duyet` với đường dẫn `final.mp4` + `kich_ban_loi.md`. Nó chấm thang 100 theo `cong-thuc.md`.
- Giao bản final: chép `final.mp4` vào `output/thuthao_cuocsongchannuoiNN.mp4` (NN = số tiếp theo trong `output/`) kèm
  `output/thuthao_cuocsongchannuoiNN_caption.txt` cùng kiểu các file trước (dòng tiêu đề "THU THẢO CHĂN NUÔI – TẬP n: …",
  tóm truyện có emoji, mẹo, câu hỏi CTA + lưu video, hashtag không dấu `#thuthaochannuoi #nuoilon #channuoi #phimngan …`).
  Caption phải khớp lời thoại thật trong kịch bản.
- < 80 điểm hoặc trượt điểm chặn → sửa (cắt/chữ/gen lại theo luật) rồi chấm lại. ≥ 80 → gửi người dùng
  file + bảng điểm + caption gợi ý. Không tự đăng.

### Bước 7: vòng phản hồi (bắt buộc, để video sau tốt hơn)
Ba nguồn phản hồi, ghi hết vào `kenh/<kenh>/phan-hoi.md` (mỗi tập một mục):
1. **Góp ý của chủ kênh** ở bước 2, 3, 6 (nguyên văn + đã sửa gì).
2. **Bảng điểm `kiem-duyet`** (điểm từng hạng mục, điểm yếu).
3. **Số liệu sau đăng** (hỏi chủ kênh sau 2–3 ngày): lượt xem, xem hết %, lưu, chia sẻ, bình luận, câu hỏi bà con
   hay gặp trong bình luận → câu hỏi hay thành ý tưởng tập sau (định dạng trả lời bình luận).
Rút luật:
- Góp ý của chủ kênh → ngay 1 dòng luật trong `so-tay-bien-tap.md` (có ngày, ví dụ trước/sau).
- Lỗi `kiem-duyet` gặp ≥ 2 tập → thành luật. Điểm mạnh ở tập có số liệu tốt nhất → ghi "nên lặp lại".
- Luật mới trái luật cũ → hỏi chủ kênh, rồi sửa/xoá luật cũ (sổ tay không được tự mâu thuẫn).
- Cứ 5 tập: tổng kết `phan-hoi.md` (điểm trung bình theo hạng mục, tập nào số liệu tốt và vì sao) và đề xuất chỉnh
  `cong-thuc.md` cho chủ kênh duyệt.
- Thêm dự án vào `kenh/<kenh>/da-lam.md` (mã, ngày, thẻ kho đã dùng, chủ đề, điểm) và chạy
  `python -X utf8 tools/kho.py da-lam <MÃ THẺ> <ma>` để đánh dấu thẻ đã dùng.

## Dùng cho kênh/dự án khác
Tạo `kenh/<ten>/kenh.json` (tên, logo, watermark, người xem, CTA), `so-tay-bien-tap.md`, `da-lam.md`.
Kho kiến thức khác chủ đề: thêm thư mục `kho-kien-thuc/<linh-vuc>/` theo `kho-kien-thuc/MAU-THE.md`
và một agent chuyên gia tương ứng (chép `chuyen-gia-chan-nuoi.md`, đổi lĩnh vực).
