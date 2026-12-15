# CHUẨN NHÂN VẬT THẢO (@ME) – dùng chung cho mọi dự án

Gói này giúp mọi dự án video tạo ra **chị Thảo giống hệt** kênh "Thu Thảo – Bà Trùm Chăn Nuôi": cùng mặt, cùng trang phục,
cùng giọng Bắc, cùng cách nói và biểu cảm. Các khối prompt được **trích tự động từ code đang chạy** của Studio Video
(`tools/tu_dong.py`) – đúng từng chữ đã tạo ra các video đã đăng. Ngày đóng gói ghi trong `nhan-vat-thao.json`.

## Trong gói có gì

| File | Dùng để |
|---|---|
| `anh/trang-phuc-chuan.png` | **Ảnh chuẩn duy nhất**: gắn làm `@OUTFIT`; cũng là ảnh để tạo hình đại diện `@ME` nếu tài khoản chưa có |
| `anh/ket-qua-canh-thao-noi.jpg` | Khung hình video thật – chị Thảo nói trước máy (để so kết quả) |
| `anh/ket-qua-canh-tay-pov.jpg` | Khung hình video thật – cảnh tay chị Thảo làm mẹo, góc nhìn thứ nhất |
| `anh/phu/anh-goc-tach-nen.png` | Ảnh đã tách nền, chèn ở góc video khi dựng (KHÔNG gửi lên Flow) |
| `video-mau/video-mau-2-thao-noi.mp4` | Video mẫu anh duyệt ("Xô nước ấm 40 độ cho nái sau đẻ") – nghe giọng, xem dáng chuẩn |
| `prompt/01-canh-thao-noi-truoc-may.txt` | **Prompt chính**: chị Thảo nói trước máy 8 giây – chỉ thay các chỗ `[...]` |
| `prompt/02-canh-mo-dau-hook.txt` | Như 01 + khối HOOK nhấn 2 từ khoá – dùng cho cảnh mở đầu video |
| `prompt/03-giong-doc-khi-khong-thay-mat.txt` | Khối giọng cho cảnh không thấy mặt (chỉ nghe chị Thảo đọc) – giữ giọng đồng bộ |
| `prompt/04-tay-thao-lam-meo-pov.txt` | Cảnh chỉ thấy 2 tay chị Thảo làm mẹo + giọng đọc |
| `prompt/05-cau-mo-dau-tieng-viet.txt` | Câu tiếng Việt đặt TRƯỚC mọi prompt (ép đúng 8 giây, nói ngay, đúng nhân vật) |
| `prompt/06-khoi-rieng-le.txt` | Từng khối tách riêng (trang phục, áo thả ngoài, biểu cảm, giọng, nhịp, hook, kết) để ghép prompt kiểu khác |
| `prompt/07-vi-du-prompt-that.txt` | 1 prompt hoàn chỉnh đã tạo video thật – xem cách điền các chỗ `[...]` |
| `nhan-vat-thao.json` | Mọi khối ở dạng JSON – cho code/agent của dự án khác đọc thẳng |

## Cách dùng trên Google Flow (3 bước)

1. **Nhân vật `@ME`** – mặt, tóc, dáng lấy từ **hình đại diện "Tôi"**:
   - Dự án dùng tài khoản Flow **Land Việt Group**: hình đại diện "Tôi" có sẵn, dùng luôn (giống nhất).
   - Tài khoản Flow khác: Flow → ảnh tài khoản → **Quản lý hình đại diện** → tạo mới từ `anh/trang-phuc-chuan.png`,
     đặt tên **"Tôi"**. Không tạo "nhân vật" kiểu khác.
2. **Trang phục `@OUTFIT`** – trong mỗi dự án Flow mới, tải `anh/trang-phuc-chuan.png` lên (tên `trang-phuc-chuan`).
3. **Dán prompt**: `05-cau-mo-dau-tieng-viet.txt` + `01-…txt` (hoặc 02/03/04), điền các chỗ `[...]`. Ở chỗ chữ `@ME` và
   `@OUTFIT`, phải gõ `@` rồi **chọn đúng** "Tôi" / "trang-phuc-chuan" trong danh sách – gõ chữ trơn thì Flow không nhận.

## Luật đã chốt (đừng đổi nếu không có lý do)

- **Không tả mặt bằng chữ** – mặt lấy từ hình đại diện; tả thêm dễ làm lệch mặt.
- **Áo thả ngoài, không sơ vin** – nhắc ở ĐẦU (`untuck_lead`) và CUỐI prompt (`end`): lỗi hay gặp nhất khi quay toàn thân.
- **Tay không cầm đồ** trừ khi lời nói cần đúng món đó; đồ đã cầm giữ nguyên trong cả cảnh.
- **Một giọng cho mọi cảnh**: giọng Bắc (Hà Nội), nữ trẻ, trong, sáng, hơi cao, thân thiện; dùng NGUYÊN khối giọng ở mọi
  cảnh, kể cả cảnh chỉ nghe giọng. Xưng **"em"** với người xem, từ ngữ miền Bắc ("nhé", "đấy", "xem").
- **Lời 8 giây = 22–28 từ** (nhịp nhanh 4–5 từ/giây); nói ngay từ khung đầu, nói đúng 1 lần, không lặp chữ.
- **Biểu cảm theo lời nói**, không cười cứng suốt; da thật, không bóng như búp bê.
- **Quay liền 1 đoạn**, máy cầm tay rung nhẹ, không cắt cảnh trong 8 giây; vật lý thật (5 ngón tay, không trượt chân).
- **Bối cảnh (`[BỐI CẢNH CHUNG]`) giống hệt nhau ở mọi cảnh** của cùng 1 video.
- Cuối prompt luôn có: không phụ đề, không chữ trên hình, không watermark.

## Công cụ khác (không có hình đại diện)

Đưa `anh/trang-phuc-chuan.png` làm ảnh tham chiếu nhân vật, dùng `01-…txt` và thay `@ME` / `@OUTFIT` bằng
"the woman in the reference image". Nếu công cụ không nhận ảnh, thêm câu tả ngoại hình:
`a Vietnamese woman in her early thirties with a chin-length ash-blonde bob with dark roots and a side part, slim build, friendly bright smile`.

## Cập nhật gói

Chuẩn nhân vật đổi trong Studio Video (sửa `tools/tu_dong.py`) thì đóng gói lại để lấy khối mới:
`python -I -X utf8 tools/dong_goi_nhan_vat.py` (trong thư mục Studio-Video).

Lưu ý: ảnh và video trong gói là hình thật của chủ kênh – chỉ dùng cho các dự án của kênh, không chia sẻ công khai.
