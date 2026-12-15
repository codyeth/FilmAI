"""Sinh file lệnh gen cho Antigravity (hoặc người làm tay): du_an/<ma>/LENH_GEN.md
+ thư mục du_an/<ma>/antigravity/ chứa các đoạn prompt cắt sẵn quanh thẻ (Cxx_1.txt, Cxx_2.txt, ...).

    python -X utf8 tools/lenh_gen.py tap08

Cần có trước: kich_ban.json, goi_<ma>.json (clip không có Thảo, chạy tool) và prompt_tay_<id>.txt
(clip có Thảo, bản gắn thẻ [[ME]] [[OUTFIT]] [[TÊN Ô ẢNH]] do tao_prompt_tay.py sinh).
"""
import json, re, sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
GIA_TAY = 3  # Omni 1.2 Flash 720p: 3 credit / giây


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    ma = sys.argv[1]
    d = GOC / "du_an" / ma
    kb = json.loads((d / "kich_ban.json").read_text(encoding="utf-8"))
    MA = kb["ma"].upper()
    goi_f = d / f"goi_{ma}.json"
    goi = json.loads(goi_f.read_text(encoding="utf-8")) if goi_f.exists() else []
    if isinstance(goi, dict):
        goi = goi["steps"]
    ag = d / "antigravity"
    ag.mkdir(exist_ok=True)
    for f in ag.glob("C*_*.txt"):
        f.unlink()

    tay, loi = [], []
    for c in kb["clip"]:
        if "thao" not in c.get("nguoi", []):
            continue
        f = d / f"prompt_tay_{c['id']}.txt"
        if not f.exists():
            loi.append(f"thiếu {f.name}")
            continue
        p = f.read_text(encoding="utf-8")
        phan = re.split(r"\[\[([^\]]+)\]\]", p)
        doan, the = phan[0::2], phan[1::2]
        for i, t in enumerate(doan, 1):
            (ag / f"{c['id']}_{i}.txt").write_text(t, encoding="utf-8")
        tay.append((c, doan, the))
    if loi:
        sys.exit("LỖI: " + "; ".join(loi) + " (chạy tao_prompt_tay.py trước)")

    cr_tool = sum(s.get("credit", 0) for s in goi)
    cr_tay = sum(c["sec"] * GIA_TAY for c, _, _ in tay)
    anh = sorted({r for s in goi for r in s.get("refs", [])} | {t for _, _, th in tay for t in th
                                                                 if t not in ("ME", "OUTFIT")})
    rel = f"du_an/{ma}"
    L = []
    w = L.append
    w(f"# LỆNH GEN {MA} – {kb.get('ten', ma)}")
    w("")
    w("Người làm: Antigravity (hoặc người dùng). Đọc `AGENTS.md` trước. Làm ĐÚNG thứ tự dưới đây, "
      f"xong ghi `{rel}/BAO_CAO_GEN.md` theo mẫu cuối file.")
    w("")
    w("## 0. Điều kiện chạy (kiểm trước, thiếu 1 điều là DỪNG)")
    w("")
    w(f"- [ ] Chủ kênh đã duyệt kịch bản + dự toán (dòng `DUYET:` cuối file này có chữ `CO`).")
    w(f"- [ ] Dự toán: tool {cr_tool} + tạo tay {cr_tay} = **{cr_tool + cr_tay} credit** "
      f"(dự phòng gen lại tối đa +{int((cr_tool + cr_tay) * 0.25)}). Credit Flow còn đủ.")
    w(f"- [ ] Project Flow có đủ ô ảnh: {', '.join(anh)}; ảnh trang phục TRANG PHUC CHUAN; "
      "hình đại diện \"Tôi\".")
    w("")
    w("## 1. Clip KHÔNG có Thảo: chạy tool \"Nạp Video Loạt\"")
    w("")
    if goi:
        w(f"Gói: `{rel}/goi_{ma}.json` ({len(goi)} clip, {cr_tool} credit):")
        w("")
        w("| Mã | Giây | Credit | Ảnh |")
        w("|---|---|---|---|")
        for s in goi:
            w(f"| {s['id']} | {s['sec']} | {s.get('credit', '')} | {', '.join(s.get('refs', []))} |")
        w("")
        w("Làm theo mục \"Điều khiển tool Flow\" trong `CLAUDE.md`: đặt clipboard bằng PowerShell")
        w(f"`Get-Content -Raw -Encoding UTF8 {rel}/goi_{ma}.json | Set-Clipboard` → ô dán: Ctrl+End, "
          "Ctrl+Shift+Home, Delete, Ctrl+V → \"Nạp từ ô dán\" → kiểm đủ dòng, đúng giây, ảnh xanh đủ → "
          "số luồng 4, khoảng cách 20 s → chạy, xác nhận credit. Xong bấm \"Tải tất cả 720p\", chuyển "
          f"các file {MA}-Cxx.mp4 từ Tải về vào `{rel}/clips/`.")
    else:
        w("Không có.")
    w("")
    w("## 2. Clip CÓ Thảo: tạo tay trên trang project Flow với thẻ @")
    w("")
    w("Cài đặt một lần: tắt \"Tác nhân Flow\" (nút cạnh nút gửi phải hiện tooltip \"Bật Tác nhân Flow\"); "
      "chip cài đặt: **Video · Thành phần · 9:16 · Omni 1.2 Flash · 720p · x1**; Độ dài chỉnh theo từng clip "
      "(thanh trượt, phím mũi tên; dòng \"Quá trình tạo sẽ tốn N tín dụng\" phải = giây × 3).")
    w("")
    w("Quy trình MỖI clip (ô prompt phải trống trước khi bắt đầu):")
    w("")
    w("1. Đặt clipboard đoạn k: `Get-Content -Raw -Encoding UTF8 "
      f"{rel}/antigravity/Cxx_k.txt | Set-Clipboard`, bấm vào ô prompt, Ctrl+End, Ctrl+V.")
    w("2. Gõ `@` → chọn thẻ k theo bảng: `ME` = mục **Hình đại diện** → \"Tôi\"; `OUTFIT` = mục **Tất cả** → "
      "ô tìm gõ `TRANG PHUC CHUAN`; thẻ khác = gõ đúng tên ô ảnh. **Đọc tên dòng được chọn và ảnh xem trước** "
      "trước khi bấm \"Thêm vào câu lệnh\": tên gần giống nhau (vd `SET O NAI UM` và `SET O NAI UM DA SUA`) "
      "đổi thứ tự theo lần dùng gần nhất.")
    w("3. Sau mỗi thẻ con trỏ nhảy lung tung: luôn Ctrl+End rồi mới dán đoạn tiếp. Lặp tới đoạn cuối.")
    w("4. Kiểm trước khi gửi (chạy JS trên trang): danh sách thẻ đúng thứ tự, độ dài chữ ≥ tổng ký tự các đoạn; "
      "chip cài đặt đúng số giây.")
    w("   ```js")
    w("   const el=[...document.querySelectorAll('[contenteditable=\"true\"]')].sort((a,b)=>b.innerText.length"
      "-a.innerText.length)[0]; [el.innerText.length,[...el.querySelectorAll('.mention-chip')].map(c=>c.innerText)]")
    w("   ```")
    w("5. Bấm gửi (mũi tên). Ô prompt về trống (độ dài 1) là đã gửi. Ghi lại giờ gửi.")
    w("6. Khi clip xong: bấm nút tải của đúng clip đó (nhận ra clip bằng câu thoại trong prompt), rồi chạy "
      f"`python -X utf8 tools/lay_clip.py {ma} {MA}-Cxx`.")
    w("")
    w("| Mã | Giây | Credit | Đoạn | Thẻ theo thứ tự | Tổng ký tự |")
    w("|---|---|---|---|---|---|")
    for c, doan, the in tay:
        w(f"| {c['id']} | {c['sec']} | {c['sec'] * GIA_TAY} | {len(doan)} | {' → '.join(the)} | "
          f"{sum(len(x) for x in doan)} |")
    w("")
    w("Gợi ý thứ tự: làm hết các clip cùng số giây rồi mới đổi Độ dài (ít đổi cài đặt).")
    w("")
    w("## 3. Soát nhanh sau khi tải")
    w("")
    w(f"- `python -X utf8 tools/to_khung.py {rel}/clips/` → xem từng tờ khung: đúng người, đúng áo, "
      "đúng bối cảnh, không người thừa, Thảo mặt giống \"Tôi\".")
    w("- Clip lỗi NẶNG (sai người, sai bối cảnh cả clip, méo mặt, thiếu hẳn câu thoại): ghi vào báo cáo. "
      "**Không tự gen lại**; chủ kênh/Claude quyết.")
    w("")
    w("## 4. Luật dừng (bắt buộc)")
    w("")
    w("- Cờ \"hoạt động bất thường\" hoặc nhiều dòng Lỗi liền: dừng hàng đợi, tải clip đã xong, ghi báo cáo, "
      "nghỉ 30 phút, không thử lách.")
    w("- \"Không có đủ tín dụng\": dừng, ghi clip nào chưa gửi.")
    w("- Không bấm \"Thêm tín dụng\", không đổi gói cước, không sửa kịch bản/prompt, không xoá clip trên Flow.")
    w("- Tổng credit đã dùng vượt dự toán: dừng, hỏi.")
    w("")
    w("## 5. Mẫu BAO_CAO_GEN.md")
    w("")
    w("```markdown")
    w(f"# Báo cáo gen {MA} – <ngày giờ>")
    w("Người làm: Antigravity | Credit đã dùng: <số> | Credit Flow còn: <số nếu thấy>")
    w("| Mã | Cách | Trạng thái (xong/lỗi/chưa gửi) | File | Ghi chú soát khung |")
    w("|---|---|---|---|---|")
    for s in goi:
        w(f"| {s['id'].split('-')[-1]} | tool | | | |")
    for c, _, _ in tay:
        w(f"| {c['id']} | tay @ME | | | |")
    w("Sự cố (cờ bất thường, hết credit, thẻ chọn nhầm...):")
    w("```")
    w("")
    w("---")
    w("DUYET: CHUA   <!-- chủ kênh đổi thành CO khi đồng ý dự toán -->")
    (d / "LENH_GEN.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"Đã ghi {rel}/LENH_GEN.md + {rel}/antigravity/ ({sum(len(x[1]) for x in tay)} đoạn). "
          f"Dự toán: tool {cr_tool} + tay {cr_tay} = {cr_tool + cr_tay} credit.")


if __name__ == "__main__":
    main()
