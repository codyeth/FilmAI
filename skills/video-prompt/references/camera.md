# Camera, cỡ cảnh, nhịp

## Bậc rủi ro chuyển động máy (với Flow i2v/t2v)

| Bậc | Chuyển động | Luật |
|---|---|---|
| **A: an toàn** | locked-off (đứng yên), slow lateral glide (trôi ngang chậm), slow push-in / pull-back một trục, gentle handheld sway (lắc nhẹ tay cầm), slow pan hoặc tilt nhẹ, follow ngang song song chủ thể | Dùng thoải mái, mỗi clip **một** kiểu |
| **B: cần không gian hỗ trợ** | cung 60–90° quanh chủ thể, crane nhỏ, push qua vai, parallax push qua vật tiền cảnh có thật | Chỉ dùng khi khung đầu có đủ không gian cho nó |
| **C: rủi ro cao** | orbit 180/360°, FPV bay xuyên, dolly zoom, bullet-time, ghép ≥ 3 chuyển động | Cần khung đầu + cuối, hoặc tách clip. Nếu không thì hạ xuống A/B |

**Dự án có hậu kỳ giả rung điện thoại**: không viết từ camera nào (pan, shake, zoom, tilt, focus) vào prompt, chỉ ghi độ cao máy và cỡ cảnh. Rung, màu và focus để hậu kỳ lo.

## Shot đặc trưng: lệnh gạch chéo `/` của Flow

Nguồn: một reel hướng dẫn trên mạng (10/2026), demo 7 preset góc máy. Cách dùng: gõ `/` trong ô prompt của Flow rồi chọn lệnh. Tên lệnh dưới đây ghi đúng như chữ gõ trong video. **Chưa kiểm chứng trên tài khoản thật**: gõ `/` để xem danh sách thật trước khi đưa vào bảng shot. Reel nói còn nhiều lệnh khác ngoài 7 lệnh này.

Khi Flow không có lệnh, khi dùng model khác, hoặc khi cần kiểm soát chi tiết, thì dán câu tương đương vào đoạn [6]. Cả 7 câu đều đã qua `lint_prompt.py` (04/10).

| Lệnh | Hợp với | Bậc | Câu tương đương |
|---|---|---|---|
| `/pov` | Nấu ăn, làm thủ công, trải nghiệm | B: tay dễ biến dạng, nên để cẳng tay yên ở mép dưới khung | "First-person view at eye height of a person cooking at a wooden counter, both forearms resting low at the bottom edge of the frame, the view tilts gently down toward the steaming skillet and sways softly with their slow breathing." |
| `/macrozoom` | Trang sức, mỹ phẩm, chất liệu sản phẩm | A với vật tĩnh (đẩy vào một trục) | "From medium distance, the view pushes in slowly and steadily along one axis toward a single brilliant diamond on dark velvet until the faceted stone fills the frame, light sparkling across the facets, settling and holding briefly on the sparkle." |
| `/earthzoom` | Mở video, giới thiệu địa điểm | C: dùng khung đầu là Trái Đất, khung cuối là công trình, hoặc tách 2 clip | "The view descends continuously from high orbit above the blue planet, through thin white clouds, down over a sprawling city, slowing smoothly as it settles above a pale stone cathedral on a wide square in bright daylight." |
| `/tvcommerical` | Quảng cáo sản phẩm cao cấp (nước hoa, đồng hồ) | A/B: cung ≤ 30° | "Premium commercial look: the view moves slowly and smoothly in a shallow thirty-degree arc around a faceted crystal perfume flask standing on a glossy dark stone plinth, one warm key light from the left, a soft haze hanging in the air, golden highlights rolling across the crystal." |
| `/productexplosion` | Đồ công nghệ, khoe cấu tạo bên trong | C: số linh kiện dễ trôi, nên dùng khung đầu là sản phẩm nguyên, khung cuối là keyframe exploded tạo bằng Nano Banana | "A white game controller hovers at the centre of a dark studio and its parts separate outward smoothly along clear straight axes, outer shell, buttons, circuit board and battery spreading into a floating exploded view, the view pushing in slowly and steadily." |
| `/360` | Showcase sản phẩm, loop | C: khung đầu và khung cuối giống nhau để loop; nếu không thì hạ xuống cung 90° | "The view circles the rainbow-lit mechanical keyboard in one smooth continuous 360-degree orbit at table height, constant speed, the keyboard staying centred and level, soft studio light on a plain light grey background." |
| `/glambot` | Thời trang, người mẫu, nhân vật ra mắt | C: lia nhanh rồi chậm lại (speed ramp) và đi theo cung. Chỉ dùng cho 1 người, có ảnh danh tính | "Red-carpet glam-robot move: the view swings fast in a short arc from the side of the woman in a cream tailored suit to her front and decelerates into smooth slow motion as she turns her face toward the viewer, her hair swaying gently, settling and holding on a medium shot." |

Cách dùng trong chuỗi:
- Mỗi video chọn **1–2** shot đặc trưng làm "shot đặc trưng" (xem mục Nhịp). Các clip còn lại dùng bậc A để có nhịp nghỉ.
- `/macrozoom`, `/tvcommerical`, `/360` và `/productexplosion` dành cho **sản phẩm tĩnh**. Ở đây được cận vật, khác với luật "tránh cận cảnh" vốn dành cho cảnh có người.
- `/pov` và `/glambot` có người: giữ luật tay và luật chạm ở `failures.md`.
- Các câu tương đương chỉ là đoạn camera. Ghép vào mẫu 7 đoạn ở SKILL.md và thay chủ thể ví dụ bằng chủ thể của mình.

## Góc máy kinh điển (từ vựng điện ảnh, kèm câu dùng được cho Flow)

Tổng hợp ngày 04/10/2026. Cả 25 câu đều qua `lint_prompt.py` sạch, không có cảnh báo. Mỗi câu chỉ là đoạn camera [6] (hoặc phần độ cao, cỡ cảnh của [1]): thay chủ thể ví dụ bằng chủ thể của mình, rồi chạy lint lại.

### Cỡ cảnh

| Góc | Dùng để | Bậc | Câu |
|---|---|---|---|
| Extreme Wide (EWS) | Mở bối cảnh, nhân vật nhỏ bé | A | "Extreme wide view at a high vantage, the lone person small in the lower third of a vast open valley, the view holding steady." |
| Cowboy / Medium-wide | Từ đùi trở lên, khí thế | A | "Medium-wide view from mid-thigh up at waist height, the person standing squarely in the centre of a dusty street, the view holding steady." |
| Close-up (mặt) | Cảm xúc. Chỉ dùng cho **1 người** | A | "Tight shot of the face from the chin to the forehead at eye level, real skin texture, the eyes slowly shifting toward the side of the frame, the view holding steady." |
| Extreme Close-Up (mắt) | Căng thẳng, nội tâm | B: cần ảnh danh tính | "Very tight view across the eyes alone, filling the frame edge to edge, soft natural light, the gaze trembling slightly, the view holding steady." |

Không viết "close up / close-up / macro" vì lint chặn (xem `failures.md`). Viết "tight shot / very tight view" thay vào.

### Độ cao và hướng máy

| Góc | Cảm giác | Bậc | Câu |
|---|---|---|---|
| Low Angle | Quyền lực, đáng sợ | A | "Low-angle view from knee height looking up at the person against a plain pale sky, the figure towering and powerful, the view holding steady." |
| High Angle | Nhỏ bé, yếu thế | A | "High-angle view from above looking down at the person sitting alone in the middle of an empty plaza, the figure small and vulnerable, the view holding steady." |
| Bird's Eye / Top-down | Kiểu bản đồ, góc nhìn của Chúa; hợp flat-lay món ăn, sản phẩm | A | "Top-down overhead view looking straight down at the table, the layout reading like a map, the view holding steady." |
| Worm's Eye | Hùng vĩ | A | "Ground-level view from the pavement looking steeply up at the tall pale tower, the structure soaring into the sky, the view holding steady." |
| Dutch Angle | Bất an, điên loạn | A | "Tilted Dutch angle with the horizon canted about fifteen degrees, the person standing uneasy in a narrow corridor, the view holding steady." |
| Over-the-Shoulder (OTS) | Hội thoại | B: hai người, **không chạm** nhau | "Over-the-shoulder view at eye level from just past one person's shoulder, the other person facing the viewer in medium shot, two people talking calmly." |

Góc POV (góc nhìn thứ nhất) xem `/pov` ở bảng shot đặc trưng.

### Chuyển động máy

| Góc | Dùng để | Bậc | Câu |
|---|---|---|---|
| Push-in | Nhấn cảm xúc | A | "Slow push-in at eye level toward the person sitting alone at the desk, steady along one axis, from medium-wide to medium close, settling briefly." |
| Pull-back | Lộ bối cảnh, cô đơn | A: bối cảnh phải có sẵn trong khung đầu | "Slow pull-back at eye level from the person standing in the field, steady along one axis, widening to show the whole empty landscape around them." |
| Tracking (ngang) | Đi cùng nhân vật | A | "Tracking view moving sideways at walking pace alongside the person as they stroll past plain shop fronts, seen from the side, steady and smooth." |
| Handheld | Chân thực, phim tài liệu | A | "Gentle handheld sway at chest height, documentary feel, the view moving slightly with natural breathing as the group talks." |
| Arc 90° | Khoe chủ thể, tăng kịch tính | B | "The view moves in a smooth ninety-degree arc around the person standing on the rooftop, steady speed, the person staying centred." |
| Crane up | Kết cảnh, lộ quy mô | B | "Crane view rising slowly and smoothly from head height up above the crowd in the square, steady, settling high with the whole square in view." |
| Long take / Oner | Shot đặc trưng, như *1917* hay *Birdman*. Trên Flow giới hạn trong **một phòng, một clip** | B | "One long unbroken view at chest height gliding slowly through the single room, steady and smooth, settling on the people gathered by the far wall." |
| Whip pan | Chuyển cảnh năng lượng cao (Edgar Wright) | C: dễ ra người lạ, nên nối 2 clip ở hậu kỳ | "Whip move: the view swings rapidly to the right with heavy motion blur and settles sharply on the second person standing by the doorway." |
| Dolly zoom (Vertigo) | Choáng, nhận ra sự thật (*Vertigo*, *Jaws*) | C | "The view pulls back steadily while the lens tightens so the person stays the same size, the corridor beyond them warping and receding unnervingly." |
| Snorricam | Say, hoảng loạn (*Requiem for a Dream*) | C: cần ảnh danh tính | "Body-mounted view rigidly locked to the person's chest, their face steady in the centre of the frame while the street around them sways and lurches." |

### Chữ ký đạo diễn

| Phong cách | Bậc | Câu |
|---|---|---|
| Kubrick: one-point perspective | A | "One-point perspective, perfectly symmetrical frame down the centre of a long corridor, lines converging to a single vanishing point, the view pushing in slowly." |
| Wes Anderson: đối xứng chính diện, pastel, trượt ngang 90° | A/B | "Flat frontal symmetrical composition, the person centred against a pastel pink wall, the view sliding sideways ninety degrees in one smooth move." |
| Tarantino: trunk shot | A | "Low view from inside an open car boot looking up at two people standing over it against the sky, the view holding steady." |
| Spielberg face | A | "Slow push-in toward the person's face as they look up in wonder, eyes wide, warm light on the face, settling on a medium close view." |
| Hitchcock: voyeur, góc nhìn lén | A | "Partly hidden view past a doorframe at the edge of the frame, watching the person across the room unaware, the view holding steady." |

**Không viết tên đạo diễn hay tên phim vào prompt**, vì model có thể vẽ lại cảnh trong phim hoặc in chữ. Chỉ dùng câu mô tả. Tên ở cột trái chỉ để người dùng hiểu ý.

## Công thức một câu camera

`<cỡ cảnh + độ cao máy> + <hướng di chuyển> + <tốc độ, độ ổn định> + <bám theo gì> + <không gian lộ ra (phải đã có sẵn)> + <điểm dừng> + <cảm giác ống kính>`

Ví dụ:
> "Medium-wide at chest height, the view glides slowly to the left alongside the group at walking pace, steady and smooth, settling on the wider square with the same people in view."

## Cỡ cảnh và ống kính

- Cỡ cảnh: extreme wide · wide · medium-wide · medium · medium close (mặc định cho thoại) · close.
- Tránh cận cảnh tay, ngón hay vật dí sát ống kính.
- Ống kính:
  - 20–28 mm: lộ không gian, không dùng fisheye.
  - 35–50 mm: đi cùng nhân vật, cảm giác mắt người.
  - 70–100 mm: nén hậu cảnh, chân dung.
- Quãng di chuyển phải khớp với mức đổi cỡ cảnh. Máy nhích 20 cm không thể đi từ cận sang toàn.

## Nhịp và độ dài

- Móc (hook) trong 1–3 s đầu: phải có thứ gì đó *thay đổi thấy được* ngay giây đầu.
- Độ dài clip theo loại:
  - Clip kể chuyện: 4–8 s.
  - Clip cú đánh, tác động: 1,5–3 s, sau đó phải có một nhịp lắng.
  - Clip lộ cảnh lớn: 6–8 s, và dừng 0,5–2 s sau khi lộ.
- Trong một chuỗi:
  - Không lặp một kiểu camera quá 2 lần liên tiếp. Đổi từ đồng nghĩa không tính là đổi kiểu.
  - Đổi tốc độ ít nhất một lần: đứng yên, chậm, tăng tốc, dừng gắt.
  - Có ít nhất một nhịp nghỉ (clip đứng yên, locked-off, vẫn là lựa chọn hợp lệ).
  - Có một "shot đặc trưng": lộ quy mô, một cảnh liền dài, hoặc một chuyển cảnh khớp hình.
- Ngân sách cho cảnh hành động: dồn nén khoảng 30%, bùng nổ khoảng 50%, dư âm khoảng 20%.
- Mọi động tác có ý nghĩa đều có ba pha: chuẩn bị, thực hiện, dư chấn.

## Nối các clip (không cắt trong prompt)

Đổi nơi thì tách thành clip mới. Nối ở hậu kỳ bằng một trong các cách:
- cầu âm thanh (âm thanh clip sau vào trước hình);
- khớp động tác (match on action);
- khớp hình dạng;
- cắt thường.

Clip sau mở đầu bằng đúng **trạng thái cuối** của clip trước: vị trí, hướng mặt, hướng máy, ánh sáng.
