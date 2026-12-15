# flow-video-kit: hướng dẫn cho Claude

Gói làm video AI hàng loạt trên Google Flow (drama, quảng cáo, review sản phẩm, giáo dục…). Nói tiếng Việt với người dùng.

Đọc trước khi làm: `BAI-HOC.md` (luật đã trả giá bằng credit), `SOAT.md` (checklist soát). Nếu đã cài skill `video-prompt` / `cinematic-video-prompt` thì dùng để chọn góc máy, ánh sáng.

## Quy tắc bắt buộc

1. **Không bấm chạy / Tạo / xác nhận credit trên Flow khi người dùng chưa cho phép.** Mỗi clip tốn credit thật.
2. **Báo dự toán credit trước** (in ra từ `tools/goi.py`) và chờ người dùng đồng ý.
3. **Soát trước khi giao:** kịch bản soát theo `SOAT.md` mục A trước khi gen; clip soát mục B–C trước khi dựng; final soát mục E trước khi gửi.
4. Mỗi clip gen lại tối đa 1 lần. Hơn 3 clip cần gen lại thì hỏi trước.
5. Viết/sửa kịch bản xong thì in bảng clip (mã, giây, ai nói, câu thoại) ra chat cho người dùng đọc.
6. Gặp cờ "hoạt động bất thường" trên Flow: dừng, tải clip đã xong, báo người dùng, nghỉ ~30 phút.

## Nhân vật Thảo (@ME) – BẮT BUỘC theo chuẩn

Mọi video/cảnh có chị Thảo phải dùng gói `nhan-vat-thao/`: đọc `nhan-vat-thao/HUONG-DAN.md` trước.
- Prompt: `prompt/05` (câu mở đầu, luôn đặt trước) + `prompt/01` cảnh nói trước máy / `02` cảnh mở đầu có hook /
  `03` cảnh chỉ nghe giọng / `04` cảnh tay làm mẹo. Chỉ điền các chỗ [...], giữ NGUYÊN khối trang phục, áo thả ngoài,
  biểu cảm, giọng, kết prompt. `prompt/07` là ví dụ đã tạo video thật.
- Mặt = hình đại diện "Tôi" trong Google Flow (gắn @ME bằng cách gõ @ rồi chọn "Tôi"); không tả mặt bằng chữ.
- Trang phục = ảnh `anh/trang-phuc-chuan.png`, tải lên dự án Flow và gắn @OUTFIT.
- Giọng Bắc, xưng "em", 22–28 từ cho 8 giây, cùng một khối giọng ở mọi cảnh.
- Bối cảnh giống hệt nhau ở mọi cảnh của cùng 1 video.
- Code/agent đọc các khối từ `nhan-vat-thao/nhan-vat-thao.json`.
- Chuẩn gốc nằm ở "E:\Chăn nuôi\Studio-Video\goi-prompt\_SKILL-nhan-vat-thao"; khi tôi báo chuẩn đã đổi thì chép lại thư mục đó.
- **Áp cho cả phim drama** (từ Tập 5 "Thu Thảo chăn nuôi" trở đi; lon01–lon05 giữ bản cũ "THAO 34 TRAI"). Trong
  `kich_ban.json`: `"nhan_vat": {"thao": {"ten": "Ms Thao", "chuan": "thao"}}` (không viết ta/ao/giong) và
  `"anh": {"thao": "TRANG PHUC CHUAN"}` = ô ảnh tải lên từ `nhan-vat-thao/anh/trang-phuc-chuan.png`. `prompt_mau.py`
  tự chèn nguyên các khối chuẩn (câu mở đầu 05 với số giây của clip, áo thả ngoài, trang phục, giọng, biểu cảm, kết).
  Tool "Nạp Video Loạt" gắn ảnh theo tên ô, nên ảnh này làm cả mặt lẫn trang phục (cách "công cụ khác" trong HUONG-DAN).
  Trong phim, chị Thảo xưng hô tự nhiên với nhân vật khác (cháu/chú với bác Hai); xưng "em" khi nói với người xem.
- **Chọn cách gen (chủ kênh chốt 2026-12-13):** **mọi clip có chị Thảo = 100% tạo tay trên Flow với thẻ @ME ("Tôi")**
  (Omni 1.2 Flash, **24 credit/8 s**) để mặt chuẩn nhất. Clip không có Thảo mới chạy hàng loạt qua tool (12 credit/8 s).
  Cách tạo tay:
  tắt "Tác nhân Flow", chọn Video · 9:16 · 720p · 8 giây · x1, gõ @ để gắn từng thẻ. Sau mỗi lần gắn thẻ con trỏ nhảy
  lung tung: đưa con trỏ về cuối ô rồi mới gõ tiếp. Mẫu prompt bản gắn thẻ: `du_an/thaomoi01/prompt_tay_C01.txt`.
  Bản "Tôi" giữ được chân tóc tối, mặt gần ảnh gốc hơn một chút; bản tool mặt hơi gầy, mất chân tóc tối.

## Sản xuất có duyệt: skill `lam-video` + 4 agent (ưu tiên dùng cho video mới)

Gõ `/lam-video` hoặc nói "làm video mới". Skill `.claude/skills/lam-video/` điều phối các agent trong `.claude/agents/`:
`chuyen-gia-chan-nuoi` (kho `kho-kien-thuc/`, soát đúng/sai) → `dao-dien` (ý tưởng không trùng, kịch bản lời) →
`san-xuat` (kich_ban.json, gói, dung.json, dựng) → `kiem-duyet` (chấm 100 điểm). Phiên chính hỏi duyệt ở từng bước.
- Kênh làm **phim ~1 phút**: phát hiện vấn đề → tranh cãi/đổ lỗi → Thảo xuất hiện → mẹo từng bước có hỏi–đáp hai chiều →
  hiểu ra, áp dụng → tổng kết + cảnh báo hậu quả → CTA tương tác + lưu video (`.claude/skills/lam-video/cong-thuc.md`). Định dạng: `dinh-dang/` (mẹo nói trước máy, drama, trả lời bình luận, người nói ở góc).
- Kênh: `kenh/<kenh>/kenh.json` (logo, watermark ẩn, CTA), `so-tay-bien-tap.md` (luật học từ góp ý, **mỗi lần
  người dùng sửa phải ghi thêm**), `phan-hoi.md` (vòng phản hồi: góp ý, điểm, số liệu sau đăng), `da-lam.md` (chủ đề đã làm).
- `dung.json` có thêm `kenh`, `chu` (chữ nổi), `anh`, `nen`/`pip`, `endcard`: xem đầu `tools/xep_clip.py`.
- Thẻ kho máy viết luôn `trang_thai: nhap`; thẻ `can_chuyen_gia: co` phải có bác sĩ thú y/kỹ thuật duyệt trước khi đăng.

## Chia việc gen với Antigravity (từ 2026-12-13, để tiết kiệm token)

Chủ kênh duyệt **một lần** kịch bản + dự toán; phần thao tác trình duyệt trên Flow giao Antigravity.
1. Claude làm xong kịch bản, `kich_ban.json`, `goi_<ma>.json`, `prompt_tay_<id>.txt` (clip có Thảo), rồi chạy
   `python -X utf8 tools/lenh_gen.py <ma>` → `du_an/<ma>/LENH_GEN.md` + `du_an/<ma>/antigravity/Cxx_k.txt`.
2. In bảng clip + dự toán cho chủ kênh. Chủ kênh đồng ý → Claude đổi dòng cuối LENH_GEN thành `DUYET: CO`.
3. Chủ kênh mở Antigravity ở thư mục này, gõ: `Làm theo du_an/<ma>/LENH_GEN.md` (Antigravity đọc `AGENTS.md`).
4. Antigravity ghi `du_an/<ma>/BAO_CAO_GEN.md`. Chủ kênh báo Claude "gen xong" → Claude đọc báo cáo, soát clip
   (bước 5–7 skill lam-video). Clip cần gen lại: Claude tự làm hoặc sinh LENH_GEN mới chỉ gồm clip đó.
Claude không điều khiển trực tiếp Antigravity; hai bên chỉ trao đổi qua file.

## Quy trình 6 bước

| Bước | Làm gì | Đầu ra |
|---|---|---|
| 1. Ý tưởng | Hỏi: chủ đề, thời lượng, tỉ lệ (mặc định 9:16), có thoại không, giọng vùng, sản phẩm/thông điệp, phong cách. Không tự điền thứ quan trọng. | Brief 5–8 dòng |
| 2. Kịch bản / shot list | Chia clip 4/6/8/10 s. Drama: mỗi clip 1 phân cảnh 1–3 shot, mỗi shot 1 người nói. Quảng cáo: mỗi clip 1 shot liền. Ghi `du_an/<ma>/kich_ban.json`. | kich_ban.json + bảng clip in ra chat |
| 3. Ảnh CAST/SET | Liệt kê ảnh cần có, viết prompt Nano Banana cho từng ảnh (xem BAI-HOC mục 1). Người dùng tạo ảnh trong project Flow (0 credit), đặt tên ô đúng bảng `anh`. | Danh sách tên ô ảnh |
| 4. Gói JSON | `python tools/goi.py <ma>` → sửa đến khi hết LỖI → báo dự toán. | `du_an/<ma>/goi_<ma>.json` |
| 5. Chạy tool | Chỉ khi được phép. Dán gói vào tool "Nạp Video Loạt", chạy, tải tất cả. | `du_an/<ma>/clips/*.mp4` |
| 6. Soát + dựng | `tools/to_khung.py` soát từng clip → ghi `dung.json` (in/out) → `tools/xep_clip.py <ma>` → soát final. | `du_an/<ma>/final.mp4` |

## Định dạng `du_an/<ma>/kich_ban.json`

Xem mẫu đầy đủ ở `vi_du/drama_mon_qua/` (drama thoại) và `vi_du/quang_cao_binh_nuoc/` (quảng cáo sản phẩm).

```jsonc
{
  "ten": "Tên dự án",
  "ma": "dr01",                       // tiền tố id + tên file tải về (DR01-C01.mp4)
  "khung": {                          // tuỳ chọn, ghi đè mặc định trong tools/prompt_mau.py
    "ty_le": "9:16 vertical", "kieu_hinh": "...", "anh_sang": "...", "da": "...",
    "ngon_ngu": "Vietnamese", "giong_vung": "a natural Northern Hanoi accent", "am_thanh": "..."
  },
  "anh": { "me": "CAST BA LOAN", "bep": "SET BEP" },   // khoá -> TÊN Ô ẢNH trên Flow
  "nhan_vat": {
    "me":   { "ten": "Mrs Loan", "ta": "tuổi, mặt, tóc", "ao": "áo đúng như ảnh", "giong": "her firm older-woman voice" },
    "binh": { "loai": "vat", "ten": "the thermos bottle", "ta": "hình dạng, màu" },        // sản phẩm/đồ vật có ảnh
    "dan":  { "loai": "giong", "ten": "the narrator", "giong": "a warm female voice-over" }  // giọng đọc, không ảnh
  },
  "boi_canh": {
    "bep": { "ta": "tả nơi", "tuong": "tả đúng bức tường trong ảnh SET", "khong_co": "chỉ ghi thứ Flow đã tự thêm" }
  },
  "clip": [
    {                                  // cách 1: các trường để prompt_mau.py ghép
      "id": "C01", "sec": 6, "canh": "bep",
      "nguoi": ["me", "ha"], "vat": [],                 // refs tự sinh = nguoi + vat + canh (đúng thứ tự)
      "vi_tri": { "me": "trai", "ha": "phai" },         // trai | giua | phai
      "giu": ["câu khoá đồ / tư thế, tiếng Anh"],
      "khung": "a medium shot at eye level onto ...",   // 1 shot: khung + hanh_dong + thoai ngay trong clip
      "hanh_dong": "...",
      "thoai": { "ai": "me", "cach": "suspicious and sharp", "noi": "Câu thoại tiếng Việt." },
      "shots": [ { "khung": "...", "giay": 1.5, "hanh_dong": "...", "thoai": {...} } ],  // nhiều shot thì dùng shots thay khung/hanh_dong/thoai
      "am_thanh": "ghi đè câu âm thanh cho riêng clip này"
    },
    { "id": "C09", "sec": 8, "refs": ["me", "bep"], "prompt": "cách 2: prompt viết tay đầy đủ" }
  ]
}
```

- `sec` chỉ được 4/6/8/10. id duy nhất. Tối đa 7 ảnh.
- `thoai.ngoai_khung: true` = giọng ngoài khung (loa điện thoại…). Clip 1 shot có người thì goi.py cảnh báo (xem BAI-HOC mục 4).
- Xem prompt sẽ sinh ra: `python tools/prompt_mau.py <ma> C01`. Đọc lại trước khi đóng gói.

## Lệnh

```bash
python tools/prompt_mau.py <ma> [C01 ...]        # in prompt ra để đọc
python tools/goi.py <ma>                          # kiểm + ghi goi_<ma>.json + dự toán credit
python tools/goi.py <ma> --chi C03 C05            # gói gen lại -> goi_<ma>_sua.json
python tools/to_khung.py du_an/<ma>/clips/        # tờ khung 2 hình/giây mỗi clip
python tools/to_khung.py clip.mp4 --fps 6 --tu 1.5 --den 3.5   # soi chỗ có thoại
python tools/xep_clip.py <ma>                     # dựng theo dung.json -> final
```
`<ma>` là tên thư mục trong `du_an/`, hoặc đường dẫn thư mục bất kỳ (vd `vi_du/drama_mon_qua`). Trên Windows thêm `-X utf8` nếu terminal lỗi chữ: `python -X utf8 tools/goi.py ...`.

Định dạng gói (tool nhận mảng hoặc `{"steps": [...]}`), mỗi bước:
`{"id": "DR01-C01", "name": "DR01-C01", "prompt": "...", "duration": 6, "sec": 6, "refs": ["CAST BA LOAN", "SET BEP"], "res": "720p", "credit": 10}`.
Giá Omni 1.1 Flash 720p x1: 4 s = 7, 6 s = 10, 8 s = 12, 10 s = 15 credit.

`dung.json` (cùng thư mục dự án):
```json
{"thu_muc_clip": "clips", "ra": "final.mp4", "toc_do": 1.05, "lufs": -16,
 "clip": [{"file": "DR01-C01.mp4", "in": 0.4, "out": 4.9}, {"file": "DR01-C02.mp4", "in": 0.3, "toc_do": 1.1}]}
```
Tìm `in`/`out` theo tiếng: `ffmpeg -i clip.mp4 -af silencedetect=n=-32dB:d=0.25 -f null -` → in = đầu tiếng − 0,12 s, out = cuối tiếng + 0,3 s. Muốn cắt bỏ đoạn lặp chữ giữa clip: thêm hai mục cùng file (đoạn trước, đoạn sau).

## Điều khiển tool Flow "Nạp Video Loạt"

Người dùng mở tool trong project của họ (link ở README). Nếu được phép điều khiển trình duyệt:

1. **Kiểm ảnh:** trong project phải có đủ ô ảnh đúng tên trong gói (so tên bỏ hoa thường, gạch dưới, khoảng trắng, đuôi file). Thiếu thì báo người dùng tạo; dùng nút **"Ảnh thư viện"** trong tool để xem/gắn ảnh từ thư viện project.
2. **Đặt clipboard** bằng PowerShell (giữ đúng UTF-8):
   ```powershell
   Get-Content -Raw -Encoding UTF8 du_an\<ma>\goi_<ma>.json | Set-Clipboard
   ```
3. Click vào ô dán JSON của tool → Ctrl+End, Ctrl+Shift+Home, Delete (xoá nội dung cũ; đừng dùng Ctrl+A, trong ô này nó hay bị gõ thành chữ "a") → Ctrl+V → bấm **"Nạp từ ô dán"**. Clipboard có thể bị chương trình khác ghi đè: đặt clipboard xong thì dán ngay, rồi kiểm số bước/credit tool hiện ra.
4. Kiểm bảng tool hiện: đủ số dòng, đúng thời lượng, ảnh gắn đủ (dòng nào báo thiếu ảnh thì dừng, sửa tên ô).
5. Chỉnh **số luồng = 4, khoảng cách = 20 s**.
6. **DỪNG, báo dự toán credit, chờ người dùng đồng ý.** Chỉ khi được phép mới bấm chạy và xác nhận ở hộp xác nhận credit.
7. Xong: bấm **"Tải tất cả 720p"** → các file `<name>.mp4` vào thư mục Tải về. Chuyển vào `du_an/<ma>/clips/`. Đừng đóng tab Flow khi chưa tải xong. Nút "Tải tất cả" chỉ tải lô đang hiện trong tool: nạp lô mới là mất nút tải của lô cũ. Clip gen lại tải về có đuôi " (1)".
8. **Gặp cờ "hoạt động bất thường"** (các dòng báo Lỗi hàng loạt): bấm **"Dừng hàng đợi"**, tải các clip đã xong, nghỉ khoảng 30 phút, rồi tạo gói chỉ gồm các clip còn thiếu (`--chi`) và chạy lại. Không thử lách.

Nếu không điều khiển được trình duyệt: đưa người dùng đường dẫn file gói + các bước trên để họ tự làm.
