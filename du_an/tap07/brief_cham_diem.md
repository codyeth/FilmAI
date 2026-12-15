# Việc: chấm điểm video Tập 7 (chỉ đọc, chỉ ghi 1 file)

Bạn là kiểm duyệt nội dung. Không sửa file nào khác ngoài file kết quả.

Đọc:
- `.claude/agents/kiem-duyet.md` (cách chấm, điểm chặn)
- `.claude/skills/lam-video/cong-thuc.md` (thang 100 điểm theo mạch phim)
- `SOAT.md` mục E (soát final)
- `du_an/tap07/kich_ban_loi.md` (kịch bản đã duyệt)
- `kenh/thu-thao/so-tay-bien-tap.md` nếu có (luật biên tập)

Bạn KHÔNG có quyền chạy lệnh (không ffmpeg, không python). Đừng thử chạy lệnh.
Video `du_an/tap07/final.mp4` (75,6 s) đã được tách sẵn:
- `du_an/tap07/cham/final_khung_1.png`, `_2.png`, `_3.png`: tờ khung 1 hình/giây, lưới 6x6, đọc từ trái sang phải, trên xuống dưới (khung 1 = giây 0)
- `du_an/tap07/cham/loi_thoai.txt`: lời thoại máy nghe (whisper, có mốc giây; máy nghe có thể sai dấu vài chữ)
Nếu bạn mở được thẳng file mp4 thì xem thêm, không được thì chấm dựa trên hai thứ trên.

Chấm theo thang 100 của cong-thuc.md. Kiểm thêm:
- lời nói có khớp kịch bản, có câu nào cụt, lặp, nuốt chữ không (ghi mốc giây)
- mặt/tóc chị Thảo giữ giống nhau giữa các cảnh (tóc vàng bob, áo xanh nhạt thả ngoài quần)
- bối cảnh ô nái úm giống nhau, có cảnh nào lạc nền không
- người có đứng/trèo vào trong ô heo không (mốc giây)
- chữ nổi, logo, endcard, CTA có đúng và đọc kịp không
- nhịp: chỗ lặng thừa hoặc cắt hụt

Ghi kết quả vào `du_an/tap07/cham_diem.md`:
1. Bảng điểm từng hạng mục + tổng /100, có đạt điểm chặn không
2. Danh sách lỗi, mỗi lỗi: mốc giây, mức (nặng/vừa/nhẹ), gợi ý sửa (cắt/chữ/gen lại)
3. Caption gợi ý cho TikTok/Facebook (2–4 câu + 5 hashtag), không hứa hẹn quá mức, không nêu liều thuốc
