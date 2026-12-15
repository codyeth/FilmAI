# Checklist soát

Soát hai lần: **prompt trước khi gen** (rẻ) và **clip sau khi tải** (trước khi dựng/giao).

## A. Soát prompt / kịch bản (trước khi tốn credit)

- [ ] `python tools/goi.py <ma>` chạy không LỖI; đọc hết CẢNH BÁO.
- [ ] Mạch truyện/thông điệp đọc lại một lượt: ai nói gì, có hợp lý, có ai nói sai vai không.
- [ ] Mỗi clip: đúng người có mặt được gắn ảnh, đúng thứ tự ảnh.
- [ ] Áo/đồ tả đúng như ảnh CAST/SP. Đồ cầm tay khoá "exactly one … for the whole clip".
- [ ] Thoại vừa thời lượng (~3,5 âm tiết/giây), không số tiền cụ thể, không nói lắp viết sẵn.
- [ ] Không chữ / thương hiệu / mã nội bộ trong prompt.
- [ ] Liên mạch giữa clip: cùng cảnh thì cùng trái/phải, cùng đồ, cùng tư thế đứng/ngồi.

## B. Soát hình từng clip

Tạo tờ khung: `python tools/to_khung.py clips/` (2 hình/giây), chỗ có thoại thêm `--fps 6 --tu <giây> --den <giây>`. Mở ảnh PNG ra xem.

| Mã | Bắt khi |
|---|---|
| SAI_MAT | mặt/tuổi/tóc khác ảnh CAST hoặc khác clip trước của cùng vai |
| SAI_DO | áo đổi màu/kiểu giữa các clip cùng cảnh, khác prompt |
| MAT_DAO_CU | đồ đang cầm biến mất, đổi tay, tự xuất hiện, nhân đôi |
| DOI_PHONG | bối cảnh/ánh sáng nhảy giữa hai clip liền nhau cùng cảnh |
| NGHE_MAP_MAY | người nghe mấp máy môi khi người khác đang nói (cận tay/đồ không thấy miệng thì ổn) |
| CHU_LA | chữ, phụ đề, logo lạ in lên hình |
| DI_HINH | tay/ngón dị, mặt méo, người nhân đôi, vật xuyên nhau, hình nháy 0,1–0,3 s |
| SAI_NGUOI | thừa/thiếu người, người nói không đúng vai |
| TOI_MO | cảnh tối, xám, mờ khi kịch bản là cảnh sáng |
| KHUNG_GIAT | giật hình quanh giây 7 (đường nối của Omni) |

Chỉ báo điều THẤY trên hình. Không chắc thì ghi "cần người xem lại".

## C. Soát lời từng clip

- [ ] Nghe hết từng clip có thoại (hoặc chạy faster-whisper nếu đã cài).
- [ ] Đủ câu, đúng người nói, đúng ngôn ngữ và giọng vùng, không lẫn tiếng nước ngoài.
- [ ] Không lặp chữ, nói lắp, câu tự thêm ở cuối clip. Có thì ghi giây để cắt.
- [ ] Không nhạc nền nếu prompt đã cấm; không tiếng lạ.

## D. Xử lý (rẻ nhất trước)

1. **giữ**: lỗi nhẹ, người xem khó thấy (nền mờ, chi tiết xa).
2. **cắt**: lỗi ở đầu/cuối hoặc ngoài lời thoại → chỉnh `in`/`out` trong `dung.json`. 0 credit.
3. **gen lại**: lỗi nằm giữa lời thoại, không cắt được. Tối đa 1 lần/clip, phân loại do Flow hay do prompt trước (xem BAI-HOC.md mục 7). Đóng gói bằng `goi.py <ma> --chi C03 C05`.

## E. Soát final

- [ ] 1080x1920, ~6 Mbps, khoảng −16 LUFS (`xep_clip.py` tự làm).
- [ ] `python tools/to_khung.py final.mp4 --fps 2`: không khung đen, không chữ lạ, không nhảy hình ở chỗ nối.
- [ ] Nghe lại cả bản: đủ câu, đúng thứ tự, không lặp chữ ở chỗ nối, không cụt chữ cuối.
