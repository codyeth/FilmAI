# Việc: viết du_an/tap08/kich_ban.json (Claude Code giao, Claude sẽ soát và chạy tool)

Không chạy lệnh shell (bị chặn). Chỉ dùng công cụ đọc file và ghi file. Chỉ ghi 1 file: `du_an/tap08/kich_ban.json`.

Đọc: `CLAUDE.md` (mục định dạng kich_ban.json), `BAI-HOC.md`, `kenh/thu-thao/so-tay-bien-tap.md` (luật 16 cảnh quay thật),
`du_an/tap08/kich_ban_loi.md` (kịch bản lời ĐÃ DUYỆT – bản cuối, gồm bảng clip, "Ghi chú cảnh quay", vị trí người, đạo cụ),
và **mẫu chính** `du_an/tap07/kich_ban.json` (cùng nhà, cùng nhân vật, cùng ô chuồng). Xem `tools/prompt_mau.py` để biết trường nào được ghép.

Yêu cầu:
1. Giữ cấu trúc và giọng văn prompt của tap07. `ma` = "tap08", `ten` = tên video tập 8.
2. `khung`: chép tap07, sửa cho đúng tập này (lợn con khoảng 2 tuần, có thêm đạo cụ máng nhựa to, bát sành nhỏ, nải chuối, bát cháo, thìa, lông gà; vật lý: cháo sánh, chuối mềm, lông gà nhẹ). Giữ câu "people stand only on the concrete walkway outside the low front brick wall…". Bỏ phần tarpaulin bottom flapping (đã chắn ván).
3. `anh`: chỉ `bac`, `bacgai`, `thao`, `um_sua` (= "SET O NAI UM DA SUA"). Bỏ `um`.
4. `nhan_vat`: chép nguyên tap07 (thao dùng `"chuan": "thao"`).
5. `boi_canh.um_sua`: chép tap07 rồi sửa: trạng thái đã sửa (chân bạt chắn tấm ván gỗ, rơm khô vàng dày trong góc úm, bóng đỏ hạ thấp khoảng nửa mét trên rơm), lợn con khoảng hai tuần tuổi đúng 10 con, máng nhựa to đầy cám ẩm vón cục đặt nửa ô phía nái gần đầu nái (nằm nguyên chỗ mọi clip). Bỏ câu "next morning".
6. `clip`: đúng 8 clip C01–C08 như bảng clip (C01–C07 sec 8, C08 sec 10). Thoại tiếng Việt CHÉP NGUYÊN VĂN từ bảng (từng chữ, kể cả dấu câu). Clip 2 người nói dùng `shots` (mỗi shot 1 người nói, có `giay` cho shot 1 như tap07). Mỗi clip có `giu` khoá vị trí người, đạo cụ, giày ủng trắng của Thảo, câu bỏ nền ảnh outfit (như tap07), và câu khẳng định+cấm "never steps over the wall". `nguoi` chỉ gồm người có trong hình; `vi_tri` đúng mục vị trí người. `canh` = "um_sua".
7. C06: KHÔNG có lợn con nào ăn bát (không cho thấy kết quả); lợn con nằm rơm/bú mẹ. C05: lông gà chỉ chạm nhẹ mép mõm một lợn con đứng sát tường; không ai bế lợn.
8. C07, C08: Thảo nói thẳng vào máy, một shot, theo mẫu clip nói trước máy của tap07 (C10/C11). Không giơ ngón tay đếm.
9. Không chữ/phụ đề trong prompt video (chữ nổi làm khi dựng). Không tên thương hiệu, không số tiền.
JSON phải hợp lệ (UTF-8, không comment). Cuối việc, trả lời ngắn: số clip, tổng giây, điểm nào còn băn khoăn.
