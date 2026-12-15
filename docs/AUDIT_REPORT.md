# PHASE 0 — BÁO CÁO AUDIT HIỆN TRẠNG & ĐỀ XUẤT KIẾN TRÚC

- **Dự án:** `flow-video-kit` (`e:\flow-video-kit`)
- **Ngày audit:** 2026-12-12
- **Trạng thái Phase 0:** `VERIFIED` (đã kiểm tra toàn bộ source code, agent, skill, kho kiến thức, môi trường runtime, thông số kỹ thuật, khung hình trực quan và transcript audio của 5/5 video thành phẩm)
- **Giới hạn đánh giá (nêu rõ):**
  - Hình ảnh được đánh giá trực tiếp qua contact sheet (0,5 fps, 1 khung/2 s) của 5 video `output/*.mp4`, ảnh test hậu kỳ `kenh/thu-thao/mau_hau_ky.png` và ảnh so sánh mặt `du_an/thaomoi01/clips/so_sanh_mat.png` — chưa kiểm khung 6–8 fps cho khẩu hình từng âm tiết (chỉ áp dụng khi soát clip lẻ trước dựng).
  - Âm thanh được đánh giá bằng công cụ đo `ffmpeg` (`ebur128`, `silencedetect`) và phiên âm tự động `faster-whisper` (`small`, local CPU) — không nghe trực tiếp bằng tai người nên **ngữ điệu/cảm xúc giọng đọc** đánh dấu `NOT_VERIFIED` ở góc độ thính giác trực tiếp.

---

## 1. Hiện trạng & Kiến trúc hiện tại

### 1.1 Mục đích thực tế của project
Giải quyết bài toán **sản xuất hàng loạt video dọc (9:16) bằng AI trên Google Flow** cho kênh **"Thu Thảo - Cuộc sống chăn nuôi"** (tệp người xem nông dân 40+ tuổi nuôi heo nông hộ/trại nhỏ), giảm thiểu lỗi tốn credit trên Flow (nhân đôi người, đổi mặt/áo, mấp máy môi, bị chặn nội dung tiền/nợ) và tự động hóa hậu kỳ (cắt ghép, tăng tốc, chuẩn âm lượng, chữ nổi, logo, watermark ẩn, endcard).

### 1.2 Sơ đồ kiến trúc hiện tại (File-based + CLI + Claude Code)

```
Người dùng <-> Phiên Claude Code / Antigravity (Điều phối thủ công + Trình duyệt Google Flow)
                   ├── .claude/skills/lam-video/   (Quy trình 7 bước + 4 định dạng)
                   ├── .claude/agents/             (4 agent: chuyen-gia, dao-dien, san-xuat, kiem-duyet)
                   ├── kenh/thu-thao/              (kenh.json, so-tay-bien-tap.md, da-lam.md)
                   ├── kho-kien-thuc/heo/          (164 thẻ Markdown, tất cả trang_thai: nhap)
                   ├── nhan-vat-thao/              (Prompt chuẩn + ảnh trang-phuc-chuan.png)
                   ├── tools/                      (7 script Python: prompt_mau, goi, to_khung, xep_clip, hau_ky, kho, chia_kenh)
                   └── du_an/<ma>/ -> output/      (kich_ban.json -> goi.json -> clips/*.mp4 -> dung.json -> final.mp4)
```

### 1.3 Môi trường & hạ tầng hiện có
- **Runtime:** Python `3.12.10`, FFmpeg `8.1`, Node `v25.7.0`, Git `2.53.0`.
- **Thư viện Python đã cài:** `PIL` (Pillow), `faster_whisper` (kèm local cache `small`, `medium`, `large-v3`, `large-v3-turbo`), `pytest`, `pydantic`, `yaml`, `fitz` (PyMuPDF), `python-docx`, `openpyxl`, `sqlite3`, `fastapi`, `uvicorn`.
- **Chưa cài / Chưa kết nối:** Không có SDK/API key cho `google.genai`, `anthropic`, `openai`; không có database; không có web app UI; **chưa khởi tạo Git repository** (`not a git repository`).
- **Dung lượng đĩa (~14,6 GB):** `source/` (11,97 GB, 1.115 video kênh tham khảo), `ẢNH THUML/` (1,50 GB), `du_an/` (953 MB), `output/` (227 MB), `nhan-vat-thao/` (9,4 MB), còn lại < 10 MB.

---

## 2. Baseline chất lượng 5 video thành phẩm (Bằng chứng thực tế)

Kiểm tra toàn bộ 5 file trong `output/thuthao_cuocsongchannuoi01..05.mp4`:

| File `output/` | Dự án gốc | Thời lượng | Video / Bitrate | LUFS / Peak | Khoảng lặng >0,4 s (trừ endcard) | Endcard im lặng | Có chị Thảo? | Lợn biết nói? | Logo / Watermark / Chữ nổi trong video |
|---|---|---:|---|---:|---:|---:|---|---|---|
| `01.mp4` | `du_an/lon01` (Tập 1 mất cám) | 40,22 s | 1080×1920 30fps · 4,62 Mbps | -16,4 / -1,5 | 13 đoạn (đầu 1,02 s; giữa tới 1,30 s) | 6,34 s (2 card) | **Không** | **Có** | Không / Không / Không |
| `02.mp4` | `du_an/lon03` (Tập 2 mất cám) | 52,62 s | 1080×1920 30fps · 5,30 Mbps | -15,9 / -1,4 | 13 đoạn (tới 0,86 s) | 4,11 s | Có (bản cũ) | **Có** | Không / Không / Không |
| `03.mp4` | `du_an/lon04` (Tập 3 khách lạ) | 85,43 s | 1080×1920 30fps · 5,64 Mbps | -16,4 / -1,4 | 23 đoạn (tới 1,24 s) | 4,08 s | Có (bản cũ) | **Có** | Không / Không / Không |
| `04.mp4` | `du_an/lon02` (Đòi chia tiền) | 65,11 s | 1080×1920 30fps · 5,51 Mbps | -16,7 / -1,5 | 25 đoạn (tới 1,23 s) | 4,05 s | **Không** | Không | Không / Không / Không |
| `05.mp4` | `du_an/lon05` (Tập 4 bỏ trốn) | 93,93 s | 1080×1920 30fps · 6,37 Mbps | -16,9 / -1,5 | 24 đoạn (tới 1,10 s) | 4,03 s | Có (bản cũ) | **Có** | Không / Không / Không |

*Thông số kỹ thuật chung đạt tốt:* 0 black frames, 0 freeze frames >1,5 s trên toàn bộ 5 video; chuẩn 1080×1920 yuv420p 30fps, AAC 48 kHz stereo, âm lượng chuẩn quanh -16 LUFS, True Peak ≤ -1,4 dBFS.

### Các phát hiện chất lượng quan trọng từ hình ảnh & transcript
1. **Nhận diện nhân vật chưa đồng nhất ở 5 tập cũ:** `02`, `03`, `05` dùng ảnh cũ `THAO 34 TRAI` (tóc tím khói, áo peplum, ủng trắng) khác hẳn chị Thảo thật trong `nhan-vat-thao/anh/trang-phuc-chuan.png`. Thử nghiệm `du_an/thaomoi01/clips/so_sanh_mat.png` đã khắc phục rất tốt điều này.
2. **Đụng độ tên nhân vật trong Character Bible (`CAST ONG TU`):**
   - `du_an/lon02/kich_ban.json` (lines 10–21): `CAST ONG TU` = nông dân áo sơ mi xanh nhạt, chồng bà Tư.
   - `du_an/lon04/kich_ban.json` (lines 15, 43–48) & `du_an/lon05/kich_ban.json`: `CAST ONG TU` = thương lái áo hoa, dây chuyền vàng, ủng dính bùn.
3. **Lệch thứ tự dự án vs file xuất bản:** `output/02` là `lon03`, `output/03` là `lon04`, `output/04` là `lon02` — không có bảng ánh xạ trong `kenh/thu-thao/da-lam.md`, dễ gây nhầm tập.
4. **Tỷ lệ kiến thức thấp ở Tập 4 (`05.mp4`):** Qua transcript Whisper, phần chị Thảo giải thích kỹ thuật chỉ kéo dài `[47,0–60,0 s]` (**13 s / 93,9 s ≈ 14%**); hơn 44 s đầu là rượt đuổi hài & lợn nói chuyện. Chị Thảo chỉ nói *"dốc nhẹ về phía rãnh"* (không nói con số), nhưng endcard lại ghi *"Nền dốc khoảng 3%"* — lệch giữa thoại và chữ.
5. **Thiếu công thức giữ chân mới ở cả 5 tập:** Không có câu kêu gọi lưu video, không có CTA bằng lời nói (chỉ endcard im lặng 4–6,3 s), không có chữ nổi trong video, không có logo/watermark/metadata kênh.
6. **Chính xác chuyên môn ở Tập 3 (`03.mp4`):** Câu `[42,6–45,6 s]` *"Rắc vôi bột khô thì chưa diệt được mầm bệnh đâu chú"* hơi cực đoan so với thẻ `H-CT-14`/`H-CT-15` (vôi bột có tác dụng nhưng kém hơn sữa vôi ở hố nhúng ủng vì dính không đều và dễ bay), và thiếu lưu ý cọ sạch bùn trước khi nhúng + an toàn tiếp xúc vôi sống.
7. **Điểm sáng biên tập cần kế thừa:**
   - Phim hài tình huống con người (`04.mp4` / `lon02`) không có lợn biết nói vẫn rất duyên, nhịp thoại tự nhiên, cú chốt rõ (`[56,0–61,0 s]`).
   - Endcard 3 ý đánh số nền mờ tối dễ đọc trên điện thoại cho tệp 40+.
   - Kỹ thuật cắt ghép sát lời + `loudnorm -16 LUFS` + `toc_do 1.05` trong `tools/xep_clip.py` cho chất lượng kỹ thuật ổn định, không black/freeze frame.

---

## 3. Lỗi kỹ thuật & Rủi ro phát hiện trong hệ thống hiện tại

| Mức độ | Vấn đề | Bằng chứng cụ thể | Tác động |
|---|---|---|---|
| **CAO (Bug hình ảnh)** | Chữ nổi chồng đè lên nhau và chồng lên khung PiP | `kenh/thu-thao/mau_hau_ky.png` khung #3 (`tieu_de` y=230 bị `luu` đè trực tiếp lên chữ) và khung #9–#12 (`chot` y=700 đè lên khung PiP góc dưới phải); nguyên nhân trong `tools/hau_ky.py:23` (`Y_MAC_DINH`) và thiếu collision check trong `xep_clip.py`. | Video thành phẩm bị hỏng bố cục chữ, mất chuyên nghiệp. |
| **CAO (Rủi ro mất dữ liệu)** | Không có Git / Version Control | `git status` báo `not a git repository`; dự án có 14,6 GB media nằm chung cây thư mục. | Mọi chỉnh sửa code/kịch bản/kho không có lịch sử, không rollback được. |
| **CAO (Bug môi trường)** | `faster_whisper` lỗi khi đọc thẳng file `.mp4` | Chạy `model.transcribe(mp4)` báo `TypeError: av.open() got an unexpected keyword argument 'metadata_errors'` (xung đột phiên bản `PyAV`). Workaround: decode PCM qua `ffmpeg` rồi truyền numpy array. | Agent `kiem-duyet` và `san-xuat` sẽ gãy khi tự chạy script transcribe mẫu. |
| **CAO (Kiến trúc)** | Hardcode dự án Thu Thảo / Windows vào lõi | `tools/prompt_mau.py:40` hardcode đường dẫn `nhan-vat-<ten>`; `tools/hau_ky.py:21` hardcode `C:/Windows/Fonts/`; `tools/hau_ky.py:238` hardcode tên kênh; `CLAUDE.md`, `.claude/agents/chuyen-gia-chan-nuoi.md`, `san-xuat.md` gắn cứng kênh Thu Thảo & nhân vật Thảo. | Không tái sử dụng được Core Engine cho dự án/ngành khác (Multi-Project). |
| **CAO (Vận hành)** | Không có Job State & Checkpoint Recovery | Khi Claude dừng giữa chừng (như đợt 2 nạp kho ghi trong `kho-kien-thuc/TIEP-TUC.md`), phải ghi tay file markdown để nối lại; quy trình video không lưu Job ID, version kịch bản, trạng thái duyệt hay idempotency cho từng clip Flow. | Dễ gen trùng tốn credit hoặc mất ngữ cảnh khi chuyển giữa Claude Code và Antigravity. |
| **TRUNG BÌNH (Kho kiến thức)** | Kho 164 thẻ đang ở `nhap`, đợt 2 viết dở, thiếu ingestion pipeline | `kho-kien-thuc/TIEP-TUC.md` (164 thẻ: 0 thẻ `da_duyet`, 5 file đợt 2 viết dở, thiếu `H-MV-08`, chưa có `H-PP`); 2 cặp thẻ gần trùng (`H-CT-16`~`H-SK-05`, `H-DD-07`~`H-NC-06`); chưa có pipeline nạp PDF/DOCX/chống prompt injection/truy ngược trang. | Không đủ chuẩn kiểm chứng nguồn khi mở rộng sang tài liệu sách người dùng cung cấp. |
| **TRUNG BÌNH (Kiểm duyệt)** | Thiếu cổng kiểm duyệt độc lập & rubric theo format | `cong-thuc.md` dùng 1 thang chấm duy nhất cho mọi định dạng (ép phim hài/cảm xúc theo khung "Lưu video + Bước 1,2,3"); `kiem-duyet.md` không có validator đo đạc tự động (ffprobe/silence/layout overlap/watermark). | Chấm điểm cảm tính, có thể loại nhầm phim hài tốt hoặc lọt lỗi kỹ thuật. |
| **TRUNG BÌNH (Trùng lặp Skill)** | 2 hệ thống Skill tách rời không đồng bộ | `.claude/skills/lam-video/` (vận hành) vs `skills/video-prompt/` + `skills/cinematic-video-prompt/` (chưa kết nối vào `goi.py` hay `san-xuat.md`, thậm chí `lint_prompt.py` cấm từ `handheld`, `phone`, `microphone`, `close-up` vốn lại BẮT BUỘC trong `nhan-vat-thao.json`!). | Mâu thuẫn luật prompt giữa `lint_prompt.py` và `nhan-vat-thao.json`. |
| **THẤP (Pháp lý/Nội dung)** | Chưa có trường minh bạch AI & quyền dùng asset | Không có manifest theo dõi quyền dùng giọng nói/ảnh/video nguồn (`source/` có 1.115 video kênh khác — chỉ dùng tham khảo, tuyệt đối không cắt ghép vào video xuất bản). | Rủi ro bản quyền nếu nhân sự/agent nhầm lẫn `source/` là kho B-roll được phép dùng. |

---

## 4. Bảng phân loại thành phần (KEEP / IMPROVE / REFACTOR / REPLACE / BUILD / REMOVE)

| Thành phần hiện tại | Phân loại | Lý do & Hướng xử lý |
|---|---|---|
| `BAI-HOC.md`, `SOAT.md` | **KEEP** | Kinh nghiệm thực chiến trả bằng credit thật rất giá trị; kế thừa vào `docs/PRODUCTION_STANDARDS.md` và skill production. |
| `nhan-vat-thao/` (ảnh + khối prompt chuẩn) | **KEEP -> REFACTOR** | Giữ nguyên toàn bộ chuẩn đã kiểm chứng, chuyển hóa thành chuẩn hóa `Character Bible` trong Project Profile `unimax` (giữ symlink/tham chiếu ngược để không hỏng script cũ). |
| `tools/xep_clip.py`, `tools/hau_ky.py` | **IMPROVE** | **Kế thừa phong cách biên tập đang tốt**; sửa ngay lỗi chồng đè vị trí `tieu_de`/`luu` và `chot`/PiP, bổ sung safe-zone check, cross-platform font fallback, và kiểm thử nhận dạng watermark sau nén. |
| `tools/prompt_mau.py`, `tools/goi.py`, `tools/to_khung.py` | **IMPROVE** | Đang chạy ổn và sạch; tách phần hardcode `nhan-vat-thao` sang đọc từ Project Profile/Character Bible, kết nối với Shot Manifest & Cost Control. |
| `tools/kho.py` | **REFACTOR** | Nâng cấp từ regex Markdown đơn giản thành module của Knowledge Infrastructure (hỗ trợ PDF/DOCX/MD, trích nguồn đến trang, verification status, Empty Knowledge Mode, chống prompt injection). |
| `kho-kien-thuc/heo/` (164 thẻ hiện có) | **KEEP (Tách rõ trạng thái)** | Giữ nguyên toàn bộ 164 thẻ hiện có ở trạng thái `DRAFT / UNVERIFIED` (chưa duyệt chuyên môn), KHÔNG trộn với dữ liệu test fixture; sẵn sàng để chủ kênh duyệt hoặc nạp thêm tài liệu sách mới sau. |
| `.claude/agents/*` (4 agent) & `.claude/skills/lam-video/` | **REFACTOR** | Tái cấu trúc thành bộ **6 Agent chuyên môn + Master Orchestrator** và **Skill Library chuẩn mở dùng chung giữa Claude Code & Antigravity** (bỏ hardcode Thu Thảo khỏi core agent). |
| `skills/video-prompt/scripts/lint_prompt.py` | **IMPROVE / RECONCILE** | Hiệu chỉnh rule-set theo từng profile (hiện xung đột trực tiếp với `nhan-vat-thao.json` ở các từ `microphone`, `handheld`, `close-up`). |
| `tools/chia_kenh.py`, `tai_kenh/`, `source/` | **KEEP (Cô lập quyền)** | Giữ làm tư liệu nghiên cứu đối thủ (chỉ đọc), gắn nhãn rõ `REFERENCE_ONLY — DO NOT USE IN PRODUCTION` để tránh vi phạm bản quyền. |
| `du_an/lon01..05`, `output/` | **KEEP (Baseline)** | Giữ nguyên làm Baseline đối chiếu chất lượng và lịch sử kênh; bổ sung bảng ánh xạ trong Content Registry. |
| **Core Engine** (`Project Profile`, `Workflow State`, `Checkpoint`, `Approval Manager`, `Cost Control`, `Model Gateway`, `Tool Registry`) | **BUILD** | Chưa tồn tại — đây là xương sống Phase 1 để hệ thống chạy đa dự án, khôi phục khi gián đoạn, không phụ thuộc 1 model/1 nền tảng. |
| **Knowledge Infrastructure** (Ingestion PDF/DOCX/MD, Verification, Empty Knowledge Mode, Test Fixtures) | **BUILD** | Chưa tồn tại — Phase 2 để sẵn sàng tiếp nhận sách/tài liệu người dùng nạp sau. |
| **Content Strategy & Audience Psychology Engine** (7 Pillars, Content Matrix, Semantic Deduplication, Content Registry) | **BUILD** | Hiện mới có bảng `da-lam.md` 6 dòng — cần xây dựng đầy đủ ở Phase 3. |
| **Independent Quality Engine** (Deterministic Validators + Format-specific Rubrics + Blocking Rules + Revision Routing + Golden Dataset) | **BUILD** | Hiện mới có 1 rubric chung và chưa có bộ kiểm thử tự động — Phase 5 & 6. |
| **Operational Dashboard / Local Web UI** | **BUILD (Sau Core)** | Xây dựng giao diện vận hành tinh gọn (FastAPI đã có sẵn) **chỉ sau khi** Core Engine, Knowledge, Strategy, Production và Quality hoạt động thực sự và qua test — không làm UI giả. |

---

## 5. Kiến trúc đề xuất (Tích hợp nâng cấp trên `flow-video-kit`)

Để **không đập đi xây lại** và giữ tương thích 100% với các dự án/script hiện có (`tools/`, `du_an/`, `output/`, `nhan-vat-thao/`, `kho-kien-thuc/`), đề xuất mô hình nâng cấp theo 7 lớp gọn nhẹ bằng **Python 3.12 + SQLite (WAL) + Pydantic + JSON/Markdown artifacts**:

```
e:\flow-video-kit\
├── studio/                         # CORE ENGINE (không hardcode Unimax / Thu Thảo)
│   ├── core/                       # Layer 02: ProjectProfile, WorkflowEngine (24 states), Checkpoint, Approval, CostControl, Logging
│   ├── gateway/                    # Layer 06/Runtime: ModelGateway (abstract), ToolRegistry (FFmpeg, Flow semi-auto, Whisper-via-ffmpeg, PIL)
│   ├── knowledge/                  # Layer 05: Ingestion (PDF/DOCX/TXT/MD), Parser, Search/Retrieval, Verification, EmptyKnowledgeMode, PromptInjectionGuard
│   ├── strategy/                   # Layer 03/05: AudiencePsychology, ContentPillars, ContentMatrix, ContentRegistry, SemanticDedupe
│   ├── production/                 # Layer 06: CharacterBible, Storyboard, ShotManifest, Adapter gọi tools/ hiện có (prompt_mau, goi, xep_clip, hau_ky)
│   ├── quality/                    # Layer 07: DeterministicValidators (ffprobe/ffmpeg/layout/watermark/whisper), Rubrics theo Format, BlockingRules, RevisionRouter
│   ├── learning/                   # Layer 05/07: FeedbackClassifier (7 scope), PreferenceStore, GoldenDataset, RegressionRunner
│   └── cli.py                      # Giao diện CLI vận hành chuẩn cho cả Claude Code, Antigravity và người dùng
├── projects/
│   ├── unimax/                     # Project Profile #1: Unimax / Thu Thảo (7 Pillars, Character Bible, Brand, Formats, tham chiếu tới nhan-vat-thao/ & kho-kien-thuc/)
│   └── _template/                  # Mẫu khởi tạo dự án mới (Multi-project isolation)
├── agents/                         # Định nghĩa chuẩn 6 Agent + Master Orchestrator (nguồn sự thật duy nhất)
├── skills/                         # Skill Library chuẩn mở (dùng chung; đồng bộ sang .claude/ và Antigravity)
├── tests/                          # Bộ pytest cho 16 tình huống kiểm thử bắt buộc + Regression tests
├── docs/                           # Tài liệu bàn giao (AUDIT_REPORT.md, ARCHITECTURE.md, WORKFLOW.md, QUALITY_RUBRICS.md, HANDOVER.md...)
├── tools/                          # GIỮ NGUYÊN & CẢI TIẾN các script thực chiến hiện có (backward-compatible)
├── du_an/, output/, nhan-vat-thao/, kho-kien-thuc/, kenh/  # GIỮ NGUYÊN dữ liệu cũ
└── AGENTS.md                       # Điểm vào chuẩn cho cả Claude Code và Google Antigravity
```

### Tại sao kiến trúc này phù hợp nhất?
1. **Đơn giản, thực dụng, không over-engineering:** Dùng ngay `Python 3.12 + Pydantic + SQLite + pytest + FFmpeg + Pillow + PyMuPDF + python-docx + faster-whisper` **đều đã cài sẵn trên máy**, không cần cài database server hay trả thêm phí API.
2. **Runtime Separation rõ ràng:**
   - Phần deterministic (state machine, checkpoint, approval gate, cost control, knowledge ingestion/retrieval, duplicate check, technical/video validation, rendering) chạy thật bằng code Python trong `studio/`.
   - Phần suy luận sáng tạo (6 Agent) dùng nguồn chuẩn duy nhất trong `agents/` + `skills/`, vận hành trực tiếp qua **Claude Code** hoặc **Google Antigravity** (semi-automated với Google Flow), đồng thời sẵn sàng cắm API vào `ModelGateway` khi người dùng quyết định dùng API trả phí sau này.
3. **Không làm gián đoạn sản xuất hiện tại:** `tools/prompt_mau.py`, `tools/goi.py`, `tools/xep_clip.py` vẫn chạy được ngay cho tập tiếp theo trong khi `studio/` nâng cấp từng lớp phía trên.

---

## 6. Lộ trình triển khai & Các điểm cần phê duyệt trước Phase 1

### Kế hoạch triển khai theo thứ tự ưu tiên
- **Bước chuẩn bị (An toàn source code):** Khởi tạo Git + `.gitignore` chuẩn (loại trừ `source/`, `ẢNH THUML/`, `*.mp4`, `*.png` nặng, `.env`, `storage/`) để bảo vệ toàn bộ code & tài liệu hiện có.
- **Phase 1 — Core Foundation:** Xây `studio/core/` (Project Profile schema, Workflow State Machine 24 trạng thái, Checkpoint/Recovery SQLite, Approval Gates 01–03, Cost Control, Logging, Tool Registry, Model Gateway), `projects/unimax/`, `projects/_template/`, `AGENTS.md`, `AGENT_REGISTRY.md`, `SKILL_REGISTRY.md` + bộ unit/integration test.
- **Phase 2 — Knowledge Infrastructure:** Xây `studio/knowledge/` hỗ trợ nạp PDF/DOCX/TXT/MD/bảng, trích nguồn đến trang, **Empty Knowledge Mode**, chống prompt injection, tách `TEST FIXTURE` khỏi dữ liệu thật, kiểm thử đầy đủ Test 01, 02, 14, 16.
- **Phase 3 — Content Strategy & Creative Engine:** Xây Audience Profile, 7 Content Pillars, Content Matrix, Content Registry + kiểm trùng ngữ nghĩa, Format Registry (14 format + các công thức riêng: kiến thức, hài, drama giáo dục, cảm xúc, giải đáp, tâm lý, kinh tế), định dạng kịch bản `#Bài N` chuẩn + Approval Gate 01.
- **Phase 4 — Film Production Engine:** Sửa bug chồng đè chữ/PiP ở `tools/hau_ky.py` + `xep_clip.py`, sửa lỗi `faster_whisper` decode qua ffmpeg, xây Character Bible (giải quyết trùng `CAST ONG TU`), Storyboard & Shot Manifest, adapter nối với `goi.py`/`prompt_mau.py`/`xep_clip.py`, Approval Gate 02.
- **Phase 5 — Independent Quality Engine:** Xây Deterministic Video/Audio/Brand Validator + Rubric đa chiều theo Format + Scoring Anchors + Blocking Rules + Revision Routing + Audit Gate A–E.
- **Phase 6 — Learning Engine:** Feedback Classifier (7 phạm vi), Preference Store có versioning/rollback, Golden Dataset, Regression Tests.
- **Phase 7–8 — Multi-Project Validation & End-to-End Test + Local Dashboard (FastAPI):** Kiểm thử 2 dự án độc lập (Unimax + 1 dự án mẫu khác ngành), chạy trọn vẹn 16 test case bắt buộc và E2E pipeline (không tiêu credit Flow khi chưa duyệt), dựng dashboard gọn nhẹ nối vào dữ liệu thật.

### Quyết định cần người dùng phê duyệt trước khi bắt đầu Phase 1
1. **Bảo vệ source code bằng Git:** Có đồng ý tạo `.gitignore` (bỏ qua 14+ GB file media nặng) và khởi tạo Git local để theo dõi thay đổi từ Phase 1 không? *(Tôi sẽ không tự commit/push khi chưa có lệnh của bạn.)*
2. **Kiến trúc nâng cấp `studio/` bên cạnh `tools/` cũ:** Có đồng ý giữ nguyên thư mục cũ (`tools/`, `du_an/`, `output/`, `nhan-vat-thao/`, `kho-kien-thuc/`) và xây lõi mới trong `studio/` + `projects/` + `agents/` + `skills/` (tương thích ngược, không phá vỡ quy trình hiện có) không?
3. **Xử lý 164 thẻ `kho-kien-thuc/heo/` hiện có:** Ở Phase 2, giữ chúng trong kho riêng ở trạng thái `DRAFT/UNVERIFIED` (tách biệt hoàn toàn với Knowledge Base mới để bạn nạp sách/tài liệu chuẩn sau và không đưa vào sản xuất khi chưa duyệt), hay bạn muốn import 164 thẻ này vào hệ thống mới ở trạng thái chờ duyệt?
4. **Phạm vi Dashboard UI:** Đồng ý hoàn thiện **CLI + toàn bộ Engine + 16 Test Case (Phase 1→6)** trước, rồi mới dựng **Web Dashboard FastAPI cục bộ** gắn dữ liệu thật ở cuối lộ trình (không làm UI mock trước)?
