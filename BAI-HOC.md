# Bài học thực chiến trên Google Flow

Rút từ vài nghìn clip Omni 1.1 Flash đã gen. Mỗi dòng là một lỗi đã gặp thật.

## 1. Ảnh tham chiếu

- **Nhân vật = sheet 16:9 nhiều góc** của một người (toàn thân trước/sau/nghiêng + mặt 3 góc), tạo bằng Nano Banana ngay trong project (0 credit). Đặt tên ô ảnh rõ ràng: `CAST <TEN>` cho người, `SET <TEN>` cho bối cảnh, `SP <TEN>` cho sản phẩm. Tool gắn ảnh theo tên này.
- **Tối đa 7 ảnh/clip**: ≤5 diễn viên + 1 bối cảnh (+ 1 đồ vật). Chỉ gắn người có mặt trong clip.
- Thứ tự ảnh phải khớp câu trong prompt: "The first reference image shows …, the second …".
- Một nhân vật đổi trang phục = một ảnh CAST mới (`CAST HA AO DAI`), đừng tả áo khác ảnh.
- Đã có nhân vật trong project thì dùng lại, không tạo lại (mặt sẽ khác).
- **Ảnh trang phục có nền riêng sẽ "rò" nền vào clip** (tap05 C10, 2026-12-13: ảnh TRANG PHUC CHUAN chụp trong chuồng
  công nghiệp lan can thép, quạt → cảnh Thảo đứng thẳng nhìn máy ra luôn nền đó, 2 lần liền). Cảnh nói trước máy dáng
  giống ảnh trang phục thì tả nền cụ thể ngay trong câu khung (đừng viết "same framing as the previous scene", Flow
  không biết cảnh trước) và thêm câu: "the outfit photo was shot in a different barn; IGNORE its background… NO metal
  truss roof, NO ventilation fans, NO steel pen rails". Lâu dài: tạo ảnh trang phục nền trơn.
  tap06 C10 (cảnh nói trước máy 10 s) vẫn rò dù đã có 2 câu trên. Lần gen lại đạt khi thêm: "a small open-sided village
  shed in daylight, the misty village sky and green trees visible through the open side, NOT inside a large closed barn,
  no long indoor aisle" và cho Thảo liếc/chỉ tay vào máng cạnh mình (gắn cô vào bối cảnh). Cảnh chính diện nhìn máy
  là cảnh dễ rò nhất: viết sẵn các câu này ngay từ lần gen đầu. **Nên làm ảnh trang phục nền trơn trước tập sau.**

## 2. Tả đúng như ảnh

- **Tả đồ/áo đúng như ảnh ref.** Tả sai màu là Flow vẽ theo chữ, bỏ ảnh.
- **Khoá phông nền:** tả đúng bức tường trong ảnh SET ("a plain cream wall with one round white clock and nothing else on it"). Nếu Flow đã tự thêm thứ gì (lịch, tranh, chữ) thì liệt kê thứ KHÔNG có.
- Nhưng **nhắc chữ X, dù phủ định, cũng dễ gọi X ra.** Chỉ liệt kê thứ Flow đã từng tự thêm, không liệt kê phòng xa.
- Không viết chữ, số tiền, tên thương hiệu, mã nội bộ vào prompt: Flow in ra hình.

## 3. Người và đồ

- Luôn ghi **"exactly N people are here … each person appears only once and nobody is doubled"**. Không ghi thì hay bị nhân đôi người.
- Đồ cầm tay: **"exactly one mobile"**, tay nào, "for the whole clip, never puts it down". Không khoá thì đồ biến mất, đổi tay, nhân đôi.
- Cố định trái/phải của từng người ("Mrs A on the left side of the frame") và giữ qua mọi clip cùng cảnh.
- Đứng hay ngồi cũng khoá: "everyone stands for the whole clip; nobody sits down".

## 4. Thoại và miệng

- Mỗi shot **chỉ một người nói**; người nghe ghi **"lips closed and silent"**.
- Thoại: nêu ngôn ngữ + cách nói + giọng trước, rồi "and says: <câu>" (không ngoặc kép).
- Tiếng Việt nói tự nhiên ~3,5 âm tiết/giây. Thoại dài hơn thời lượng là cụt câu hoặc nói vội.
- **Giọng từ ngoài khung** (loa điện thoại, người ở phòng khác) trong clip 1 shot làm người trong khung mấp máy môi theo. Cách tránh: 2 shot (shot người nói thật + shot người nghe), hoặc cận điện thoại không thấy mặt, hoặc 1 shot chỉ có người nói.
- **Clip 2 shot 4 s dễ cụt câu** → cho 6 s và ghi "shot 1 lasts about 1.5 seconds".
- **Lặp chữ / nói lắp** ("đi, đi về") hay gặp: không gen lại, cắt bỏ đoạn lặp khi dựng.
- Flow còn hay tự thêm một câu ở cuối clip: cắt `out` sớm hơn khi dựng.

## 5. Bị chặn nội dung

- Flow chặn **số tiền cụ thể, đòi nợ, vay mượn tiền** → nói vòng ("khoản đó", "chừng ấy", "cái việc hôm trước").
- Bị chặn thì mỗi lần thử chỉ đổi một chỗ (thoại → hành động → ảnh), ghi lại nguyên nhân.

## 6. Chạy hàng loạt

- Cờ **"hoạt động bất thường"** xuất hiện sau ~2 lô liền (≈50 clip). Khi thấy: dừng hàng đợi, tải hết clip đã xong, **nghỉ ~30 phút** (5–15 phút thường không đủ), chạy lại với **4 luồng cách 20 s**.
- Đừng dồn 6 luồng trở lên.
- id trong gói phải duy nhất: trùng id thì tool gộp dòng và mất clip. Gói nhiều dự án một lô thì id có tiền tố dự án (`goi.py` tự làm).

## 7. Gen lại

- **Mỗi cảnh gen lại tối đa 1 lần.** Nhiều hơn 3 clip cần gen lại thì hỏi người dùng trước.
- Trước khi gen lại, phân loại: tìm clip "anh em" cùng khuôn prompt.
  - Clip anh em đẹp, clip này lỗi → **do Flow** (ngẫu nhiên): gen lại nguyên prompt.
  - Prompt khác nhau → **do prompt**: sửa gốc (`kich_ban.json` / công thức), soát cả các clip khác dùng cùng chỗ đó, rồi mới gen.
- **Lỗi nền mờ** (người lạ ở xa, tranh tường nhòe, lịch) không đáng gen lại. Chỉ gen lại lỗi ở nhân vật chính, đồ trong tay, miệng người nghe, chữ lạ to.
- Lỗi nằm ở đầu/cuối clip mà không dính lời thoại → cắt khi dựng, không gen lại.

## 8. Soát và dựng

- Soát từng clip bằng **cắt 6–8 hình/giây ở chỗ có thoại** (`tools/to_khung.py --fps 6 --tu .. --den ..`): xem miệng người nghe, tay, đồ, mặt.
- Phần còn lại xem 2 hình/giây là đủ.
- Final **1080x1920, ~6 Mbps**, âm lượng −16 LUFS (`tools/xep_clip.py`). Không xuất bản nhỏ hơn.
- Drama: bỏ khoảng lặng đầu/cuối clip, tăng tốc 1,05–1,1 cho đỡ lê thê.
- Chỉ giữ video final; clip lẻ dùng xong có thể xoá.

## Người hay "lọt vào trong ô chuồng" (tap08, 2026-12-14)
Câu "đứng ngoài tường thấp" chưa đủ. Thêm câu bố cục máy ở đầu `giu`: máy đứng trên lối đi nhìn dọc lối đi, tường thấp chạy chéo bên TRÁI khung, chuồng ở phía bên kia tường, mọi người đứng trên nền xi măng bên PHẢI, "giày luôn trên nền xi măng trơn, không trên rơm, không cạnh lợn"; ghi rõ mái "tấm fibro xám, không phải ngói". Gen lại C01/C03/C05 với câu này: cả 3 đạt ngay lần đầu.
