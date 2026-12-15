---
name: video-prompt
description: Viết prompt cho video THUẦN PROMPT AI trên Google Flow (Omni 1.1 Flash, Veo 3.x, Nano Banana cho keyframe/ảnh tham chiếu). Dùng khi người dùng đưa ý tưởng/kịch bản/video mẫu và muốn ra bộ prompt từng clip để dán vào Flow, khi cần soát prompt trước khi tốn credit, hoặc khi soát clip Flow đã tạo. Kích hoạt với "/video-prompt", "viết prompt video", "prompt Flow", "prompt Veo", "prompt Omni", "shot list", "storyboard cho AI video".
---

# /video-prompt — prompt video thuần AI cho Google Flow

Biến một ý tưởng thành bộ prompt từng clip cho Flow. Dựa trên phương pháp của các skill đạo diễn mã nguồn mở và bài học đã kiểm chứng trên Flow. **Khi lý thuyết và dữ liệu Flow mâu thuẫn, dữ liệu Flow thắng.**

Đọc thêm khi cần:
- `references/camera.md`: từ vựng camera, bậc rủi ro chuyển động, nhịp, shot đặc trưng, góc máy kinh điển.
- `references/failures.md`: lỗi hay gặp, cách viết thay, checklist soát clip.
- `scripts/lint_prompt.py`: soát chữ dễ gây lỗi. Bộ từ cấm của nó viết cho video **đám đông không thoại**; với drama/quảng cáo có thoại, coi các cảnh báo về phone/hand/cup là gợi ý, không phải lỗi.
- Nếu đang ở trong gói flow-video-kit: `BAI-HOC.md` và `tools/prompt_mau.py` là luật đã chạy thật, ưu tiên hơn skill này.

---

## 0. Ba nguyên tắc gốc

1. **Model vẽ mọi danh từ bạn viết ra, kể cả trong câu phủ định.** Viết "no phone" vẫn dễ ra điện thoại.
   - Tránh "no X / without X" cho đồ vật. Thay bằng mô tả khẳng định: "plain walls", "arms relaxed".
   - Ngoại lệ đã kiểm: "No background music", "No subtitles, no captions, no on-screen text", "single continuous shot". Liệt kê thứ KHÔNG có ở bối cảnh chỉ khi Flow đã tự thêm thứ đó ở lần gen trước.
2. **Một clip là một nơi, một ánh sáng, một chuỗi hành động liên tục.** Từ kể chuyện (then, next, suddenly, finally, cut to, reveal) và mốc giờ "0–4s" làm Omni tự cắt cảnh hoặc đổi nơi. Đổi nơi thì tách clip.
3. **Chữ không nằm trong prompt.** Caption, tên thương hiệu, tiêu đề làm ở hậu kỳ. Không nêu tên thương hiệu, sự kiện, địa danh cụ thể; sản phẩm thì gắn ảnh tham chiếu.

---

## 1. Quy trình và các cổng duyệt

**Mỗi cổng dừng chờ người dùng duyệt. Không tự bấm tạo video khi chưa được cho phép, vì tốn credit.**

| Cổng | Làm gì | Đầu ra |
|---|---|---|
| **G1 · Brief** | Hỏi đủ, không tự điền mặc định: ý tưởng, tổng thời lượng, tỉ lệ, phong cách, luật thương hiệu, có thoại không (ngôn ngữ, giọng vùng). | Brief 5–8 dòng |
| **G2 · Bảng clip** | Chia clip theo mục 2. Mỗi clip: mã `C01…` (không đánh số lại khi bỏ), giây, cỡ cảnh, **một** hành động chính, **một** kiểu camera, thoại, trạng thái cuối. | Bảng (mục 4a) |
| **G3 · Khoá + tài sản** | Thẻ khoá (mục 5). Danh sách ảnh tham chiếu cần tạo (CAST/SET/SP), prompt Nano Banana cho từng ảnh. | Thẻ khoá + prompt ảnh |
| **G4 · Prompt video** | Viết prompt theo mục 3, soát lại bằng checklist mục 7. | File JSON các prompt |
| **G5 · Tạo** | Chỉ khi người dùng bảo tạo. Báo dự toán credit trước. Mỗi clip gen lại tối đa 1 lần. | Clip trên đĩa |
| **G6 · Soát clip** | Theo `references/failures.md` mục D. | `DAT` / `CAT <giây>` / `LAM_LAI <mã> + nguyên nhân + sửa prompt` |

Người dùng nói "làm nhanh, khỏi duyệt" thì gộp G1–G4. G5 vẫn phải được cho phép rõ ràng.

---

## 2. Thông số Flow

| Chế độ | Khi nào dùng | Ghi chú |
|---|---|---|
| **Text → Video** | Cảnh đơn, không cần giữ nhân vật | Dễ trôi mặt/đồ nhất |
| **Frames → Video** | Đã có keyframe duyệt | Prompt chỉ tả *chuyển động* |
| **Ảnh tham chiếu (Ingredients)** | Giữ danh tính người/sản phẩm/bối cảnh qua nhiều clip | Tối đa 7 ảnh (≤5 người + 1 bối cảnh). Nói **đúng thứ tự và vai trò** từng ảnh: "The first reference image shows …" |
| **Extend** | Nối tiếp clip đạt | Mở đầu bằng đúng trạng thái cuối clip trước |

- **Thời lượng Omni 1.1 Flash:** 4 / 6 / 8 / 10 s. Clip thực tế có thể dài hơn 0,1–0,7 s.
- **Số clip theo tổng thời lượng:** 15 s → 2–3; 30 s → 4–6; 60 s → 8–11.
- **Độ dài prompt:** 1.500–4.000 ký tự đều chạy; prompt có ảnh tham chiếu + thoại thường 2.500–3.500.
- **Ngôn ngữ prompt:** tiếng Anh. Lời thoại viết đúng ngôn ngữ nhân vật nói, đặt sau dấu hai chấm, nêu ngôn ngữ **trước** câu thoại.
- **Khung giật khoảng giây 7** là đường nối của Omni, không sửa bằng prompt: cắt hoặc crossfade khi dựng.

---

## 3. Mẫu prompt (mỗi khối một đoạn)

Mỗi prompt **tự đứng một mình**: không "same as above", không mã nội bộ, nhân vật và trang phục tả lại đầy đủ ở mọi clip.

```
[1 MỞ ĐẦU]  <tỉ lệ> <kiểu hình>. One short scene in a single place, told in one single continuous shot (hoặc: in N shots joined by clean hard cuts); <ánh sáng>; <chất da thật>.
[2 BỐI CẢNH] <nơi cụ thể nhưng chung chung>, <thời điểm>, <một nguồn sáng chính>. The background wall is exactly as in the place reference image: <tả đúng bức tường>.
[3 ẢNH THAM CHIẾU] The first reference image shows <Tên>, who is <tuổi, mặt, tóc>, wearing <áo ĐÚNG như ảnh>; ... The Nth reference image shows the place itself, empty: keep its layout...
[4 KHOÁ]    Screen direction: A on the left, B on the right. Exactly N people are here...; nobody is doubled. <đồ cầm tay: exactly one ..., tay nào, suốt clip>.
[5 SHOT]    Shot k: <cỡ cảnh + góc> onto <ai>, <hành động nhỏ, liên tục>. <Tên> speaks <ngôn ngữ>, <cách nói>, in <giọng>, and says: <câu>. Only <Tên> speaks...; everyone else stays silent with lips closed.
[6 ÂM THANH] Only quiet room tone. No background music. No subtitles, no captions, no on-screen text. Only the lines written above are spoken. Every voice speaks <ngôn ngữ> with <giọng vùng>.
```

Luật từng khối:
- **[1]** kiểu hình khai báo một lần. Tránh "perfect skin / flawless / 8K" (ra da nhựa).
- **[2]** một nguồn sáng chính. Tả đúng bức tường trong ảnh SET để khoá phông.
- **[3]** tả áo/đồ **đúng màu như ảnh**: tả sai, Flow vẽ theo chữ.
- **[5]** tả quỹ đạo động tác, không tả kết quả. Động tác nhỏ, tại chỗ an toàn hơn. Thoại ~3,5 âm tiết tiếng Việt/giây, chừa 0,6 s.
- **[6]** âm thanh khớp số người thấy được. Danh từ trong câu âm thanh sinh ra vật ("tiếng chó sủa" sinh ra con chó): chỉ tả tiếng.

---

## 4. Định dạng đầu ra

### 4a. Bảng clip (G2)

| Mã | Giây | Cỡ cảnh / góc | Hành động chính | Camera | Thoại | Trạng thái cuối → clip sau |
|---|---|---|---|---|---|---|

### 4b. Prompt (G4)
Mỗi clip: tiêu đề `C01 · <nhãn>`, dòng `Flow: Omni 1.1 Flash · 9:16 · <giây> · ảnh: 1) … 2) …`, khối prompt trong code block, dòng số ký tự. Cần file cho tool thì ghi theo định dạng của dự án (trong flow-video-kit: `kich_ban.json` rồi `tools/goi.py`).

### 4c. Ảnh tham chiếu bằng Nano Banana (G3)
- **Nhân vật (CAST):** sheet 16:9 nhiều góc của một người: nửa trên toàn thân trước/sau/nghiêng, nửa dưới mặt 3 góc, nền xám trơn, áo đúng như sẽ mặc trong phim.
- **Bối cảnh (SET):** không người, đúng tỉ lệ video, tường phía sau rõ ràng.
- **Sản phẩm (SP):** riêng trên nền trơn, đúng màu và hình dạng.
Ảnh có chữ rác thì tạo lại ảnh, đừng cố sửa bằng prompt video.

---

## 5. Thẻ khoá liên tục (chép vào [3]/[4] của mọi clip)

- **Nhân vật:** tuổi, vóc, tóc, áo (màu + kiểu), đồ mang theo, trạng thái.
- **Thế giới:** trái/phải của từng người (giữ qua các clip), hướng sáng, bảng màu.
- **Ảnh tham chiếu:** vai trò từng ảnh.
- **Trạng thái cuối mỗi clip:** vị trí, hướng mặt, đồ trong tay → clip sau mở đầu bằng đúng trạng thái đó.
- Nói thẳng với người dùng: giữ y hệt mặt qua các lần tạo là gần đúng, không tuyệt đối.

---

## 6. Lặp khi clip hỏng

1. Xác định lỗi do Flow (ngẫu nhiên: clip anh em cùng khuôn prompt vẫn đẹp) hay do prompt (thiếu ảnh, tả sai, câu gợi động tác lạ).
2. Do Flow: gen lại nguyên prompt, 1 lần. Do prompt: sửa gốc rồi mới gen.
3. Clip hỗn loạn thì **bỏ bớt** (bỏ camera thứ hai, bỏ tính từ, rút hành động), đừng thêm tính từ.

---

## 7. Tự soát trước khi trả lời

- [ ] Tổng giây các clip bằng thời lượng đã chốt; mỗi clip 4/6/8/10 s.
- [ ] Mỗi clip: 1 nơi, 1 ánh sáng, 1 hành động chính, 1 camera.
- [ ] Không có chữ, tên thương hiệu, số tiền cụ thể, mã nội bộ trong prompt.
- [ ] Nhân vật và trang phục tả lại đầy đủ ở từng clip, thứ tự ảnh khớp câu "first/second… reference image".
- [ ] Mỗi shot có thoại: chỉ một người nói, người nghe "lips closed and silent".
- [ ] Thoại vừa thời lượng; clip 2 shot có thoại ≥ 6 s.
- [ ] Camera đa dạng qua cả chuỗi, không lặp một kiểu quá 2 lần liên tiếp.

---

## 8. Một clip mấy shot?

- **Quảng cáo, b-roll, video không thoại:** 1 clip = 1 shot liền. Lỗi chuyển cảnh (đồ biến mất, ngày/đêm nhảy) nằm ở nhát cắt *bên trong* clip.
- **Drama có thoại:** 1 clip = 1 phân cảnh 1–3 shot ("told in N shots joined by clean hard cuts"), mỗi shot một đoạn "Shot k: …". Flow cắt đúng số shot ghi trong prompt. Shot phản ứng ngắn ghi "this shot lasts about 1.5 seconds".
- Cảnh lắng, cảnh kết: một shot liền.
