# Tập 8 – việc còn lại (2026-12-14)
- Đã duyệt: kịch bản lời bản cuối, kich_ban.json, prompt_tay_C01–C08 (tạo tay, tao_prompt_tay.py), dự toán ~198 credit (+48 dự phòng). Chủ kênh đồng ý tạo.
- DỪNG: tài khoản Flow "Hiếu Hoàng" (/u/1/) chỉ còn 3 tín dụng, đặt lại 19:39 ngày 12/1. Chưa gen clip nào.
- Project Flow: "Thu Thao - Tap 07" (9e6c6e55-77c9-44f6-a297-f170afd120e0), có sẵn ảnh SET O NAI UM DA SUA, CAST BAC HAI AO BONG, CAST BAC GAI HAI, TRANG PHUC CHUAN.
- Antigravity: hết quota model Claude đến khoảng 2026-12-20.
- 2026-12-14 tối: đã gen 8 clip (198 credit), tải về clips/TAP08-C01..C08. Whisper: loi_thoai_whisper.txt.
- Soát: ĐẠT C02, C04, C06, C07, C08. CẦN GEN LẠI: C01 (bác gái đứng trong ô + mất câu "Hay cám dở, đổi bao khác đi!"),
  C03 (cả 3 người đứng trong ô), C05 (sai bối cảnh mái ngói, lợn con ra lối đi, shot 2 người trong ô, lợn ăn bát = cảnh kết quả).
- 2026-12-14 đêm: gen lại C01, C03, C05 (72 credit) với câu "Camera layout" (máy ở lối đi, tường thấp chéo bên trái, mọi người đứng nền xi măng bên phải tường). Cả 3 ĐẠT: đủ lời, không ai trong ô. Bản cũ ở clips/lan1/. Tổng tập 8: 270 credit.
- Việc tiếp: dung.json (silencedetect), chữ nổi C07/C08, endcard → xep_clip.py tap08 → chấm điểm → giao.
- 2026-12-14: final.mp4 dựng xong (56,7 s, -16,3 LUFS, chữ nổi C07 + nhãn lưu C08 + endcard 4 ý). Còn: chấm điểm kiem-duyet, da-lam.md, phan-hoi.md, kho.py da-lam.

## 2026-12-15: gen lại C04–C06 "vừa nói vừa làm" (góp ý chủ kênh)
- Viết lại C04 (Thảo bóc chuối, bác gái nghiền), C05 (bác Hai đặt bát, Thảo quệt lông gà), C06 (bác gái định đổ cả bát, Thảo múc ít một). Bản cũ ở `clips/lan2/`, kịch bản cũ `kich_ban_lan2.json`, dung cũ `dung_lan1.json`.
- Gen 5 lần × 24 = 120 credit (C04 1 lần; C05, C06 mỗi clip gen lại 1 lần). Tổng tập 8: 390 credit.
- Dựng: C05 = shot 1 bản a (bát đặt lên mặt tường) + shot 2 bản b (lông gà chạm mõm lợn con). C06 shot 1 cắt khung (`TAP08-C06z.mp4`, crop 540x960) để giấu cái bát nằm sai trên lối đi.
- Final 56,6 s, -15,8 LUFS, thoại đủ, đúng thứ tự.
