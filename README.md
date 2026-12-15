# flow-video-kit

Bộ công cụ để làm **video AI hàng loạt trên Google Flow** cùng Claude Code: drama có thoại, quảng cáo sản phẩm, review, video giáo dục… Bạn nói ý tưởng, Claude viết kịch bản và prompt, gói thành một file JSON; bạn dán vào tool trên Flow để gen cả loạt clip một lần, rồi Claude soát và dựng thành video final 1080x1920.

## Gói làm được gì

- Ghép prompt Flow theo công thức đã chạy thật (giữ mặt, áo, bối cảnh; một người nói mỗi shot; không nhạc, không phụ đề).
- Kiểm lỗi trước khi tốn credit: id trùng, thời lượng sai, thiếu ảnh, quá 7 ảnh, thoại dài, số tiền trong thoại…
- In **dự toán credit** trước khi chạy.
- Cắt tờ khung hình để soát từng clip.
- Dựng final: cắt đầu/cuối, đổi tốc độ, ghép, chuẩn âm lượng, 1080x1920 ~6 Mbps.

## Cài đặt

1. **Python 3.10+** (https://www.python.org, khi cài nhớ tick "Add to PATH").
2. **ffmpeg** (có kèm ffprobe):
   - Windows: `winget install Gyan.FFmpeg` rồi mở lại terminal.
   - macOS: `brew install ffmpeg`.
   - Kiểm: `ffmpeg -version`.
3. Tuỳ chọn, để Claude nghe lời thoại trong clip: `pip install faster-whisper`.
4. Tuỳ chọn: cài skill viết prompt cho Claude, xem `skills/README.md`.
5. Giải nén gói, mở Claude Code **trong thư mục `flow-video-kit`** (Claude sẽ tự đọc `CLAUDE.md`).

Các script chỉ dùng thư viện chuẩn của Python, không cần `pip install` gì thêm.

## Lấy tool trên Flow

Tool "Nạp Video Loạt" (gen hàng loạt Omni 1.1 Flash, 720p, 9:16):

1. Mở https://flow.google.com/shared/tool/d7824a23-02dd-4716-8da7-6fda26105258
2. Bấm **"Dùng thử trong một dự án"** → chọn project Flow của bạn.
3. Trong tool: ô dán JSON, nút **"Nạp từ ô dán"**, **"Ảnh thư viện"** (gắn ảnh tham chiếu từ thư viện project theo tên), số luồng + khoảng cách giây, hộp xác nhận credit, **"Tải tất cả 720p"**.

Giá Omni 1.1 Flash 720p: 4 s = 7, 6 s = 10, 8 s = 12, 10 s = 15 credit mỗi clip.

## Quy trình 6 bước

1. **Ý tưởng:** nói với Claude bạn muốn video gì, dài bao lâu, có thoại không.
2. **Kịch bản / shot list:** Claude viết `du_an/<ma>/kich_ban.json` và in bảng clip ra chat. Bạn đọc, sửa, duyệt.
3. **Ảnh CAST/SET:** Claude đưa prompt ảnh. Bạn tạo ảnh bằng Nano Banana ngay trong project Flow (0 credit), đặt tên ô đúng như Claude ghi (`CAST HA`, `SET BEP`, `SP BINH`…).
4. **Gói JSON:** Claude chạy `tools/goi.py`, sửa hết lỗi, báo dự toán credit.
5. **Chạy tool:** dán gói vào tool, kiểm ảnh gắn đủ, chạy (4 luồng, cách 20 s). Claude chỉ bấm chạy khi bạn cho phép.
6. **Tải, soát, dựng:** "Tải tất cả 720p", bỏ clip vào `du_an/<ma>/clips/`. Claude soát từng clip, gói lại clip lỗi nếu cần, dựng final.

## Nói với Claude thế nào

- "Làm cho anh video quảng cáo 30 s về máy xay sinh tố, có một cô gái nói 2 câu, giọng Bắc."
- "Làm drama gia đình 1 phút: mẹ chồng hiểu lầm con dâu tiêu hoang, cuối cùng hoá ra là quà sinh nhật."
- "Video giáo dục 45 s giải thích vì sao bầu trời màu xanh, giọng đọc nữ, không người xuất hiện."
- "Gói JSON cho dự án qc02 đi, báo anh bao nhiêu credit."
- "Tải xong rồi, ở thư mục Downloads, soát rồi dựng giúp anh."
- "Clip C03 bị nhân đôi người, gen lại riêng clip đó."

## Thử ngay với ví dụ

```bash
python tools/goi.py vi_du/drama_mon_qua            # drama 4 clip, 42 credit
python tools/goi.py vi_du/quang_cao_binh_nuoc      # quảng cáo 3 clip, 34 credit
python tools/prompt_mau.py vi_du/drama_mon_qua C03 # xem prompt một clip
```
(Windows lỗi chữ tiếng Việt thì thêm `-X utf8` sau `python`.)

## Trong gói có gì

| File | Dùng để |
|---|---|
| `CLAUDE.md` | hướng dẫn cho Claude: quy trình, quy tắc, định dạng file, cách điều khiển tool |
| `BAI-HOC.md` | bài học thực chiến trên Flow (đọc một lần, đáng giá nhiều credit) |
| `SOAT.md` | checklist soát prompt, clip, final |
| `tools/goi.py` | kiểm + đóng gói JSON + dự toán credit |
| `tools/prompt_mau.py` | công thức ghép prompt |
| `tools/to_khung.py` | tờ khung hình để soát |
| `tools/xep_clip.py` | dựng final |
| `vi_du/` | 2 dự án mẫu (drama, quảng cáo) kèm gói đã sinh |
| `du_an/` | để dự án của bạn |
| `skills/` | skill viết prompt cho Claude Code |
