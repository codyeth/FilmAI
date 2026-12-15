# Tap07 – việc còn lại

2026-12-14: tài khoản Flow mới (dự án "Thu Thao - Tap 07"). C06, C03 đã gen lại xong, đạt → clips/TAP07-C0x_lan2.mp4, dung.json đã thay, final.mp4 nháp 73,7 s (C01 vẫn bản cũ).
C01 tạo tay xong (24 credit, chủ kênh duyệt), đủ câu. Final 75,6 s → output/thuthao_cuocsongchannuoi08.mp4 + _caption.txt. Chấm (Antigravity) 85/100 ĐẠT, xem cham_diem.md. Còn: thú y duyệt C05/C10/caption; phan-hoi, da-lam, kho da-lam.

(Ghi chú cũ, tạm dừng 2026-12-13 vì hết credit Flow)

Chủ kênh đã duyệt gen lại 3 clip (mỗi clip 1 lần, tổng 60 credit), chờ nạp credit:

| Clip | Lỗi | Cách | Credit |
|---|---|---|---|
| C06 | Thảo tóc đen búi, sai mặt @ME; shot 2 lạc sang trại công nghiệp | tạo tay @ME, 8 s, prompt_tay_C06.txt | 24 |
| C03 | shot 2 (từ 3,5 s) lạc nền tường vàng mái ngói | tạo tay @ME, 8 s, prompt_tay_C03.txt | 24 |
| C01 | mất câu "Mới mười ngày tuổi, thế này còi cả lứa mất!" | tool: `python -X utf8 tools/goi.py tap07 --chi C01` | 12 |

Sau khi có clip mới: đặt tên TAP07-C0x_lan2.mp4 → soát khung + whisper → sửa in/out trong dung.json → `xep_clip.py tap07`
→ kiem-duyet chấm → giao output/thuthao_cuocsongchannuoi08.mp4 + caption → phan-hoi, da-lam, kho da-lam.
Final nháp hiện tại: final.mp4 (73,9 s, C06 bản lỗi giữ chỗ). Nhắc: C05/C10/caption cần thú y duyệt trước khi đăng.
Lưu ý Flow: sau khi tải lại trang, "Tác nhân Flow" tự bật lại → tắt trước khi gửi.
