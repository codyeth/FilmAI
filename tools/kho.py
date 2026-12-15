"""Tra kho kiến thức (kho-kien-thuc/**/*.md, thẻ theo MAU-THE.md).

    python tools/kho.py                      # bảng mọi thẻ: mã, tên, tin cậy, trạng thái, cần chuyên gia, đã làm video
    python tools/kho.py chua-lam             # chỉ thẻ chưa làm video
    python tools/kho.py tim <từ khoá>        # thẻ có từ khoá (không phân biệt hoa thường)
    python tools/kho.py xem <MÃ>             # in nguyên thẻ
    python tools/kho.py da-lam <MÃ> <ma_du_an>   # ghi da_lam_video cho thẻ
    python tools/kho.py muc-luc              # ghi lại kho-kien-thuc/MUC-LUC.md (nhóm theo file)
    python tools/kho.py kiem                 # soát thẻ: thiếu trường, mã trùng, tên gần trùng, nghi có liều thuốc
    python tools/kho.py thu-muc              # gom mục "Sách & sổ tay" mọi file -> kho-kien-thuc/THU-MUC-SACH.md
"""
import difflib
import glob
import os
import re
import sys

GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KHO = os.path.join(GOC, "kho-kien-thuc")
DAU = re.compile(r"^##\s+([A-Z]{1,3}(?:-[A-Z]{1,4})?-\d{2,3})\s*:\s*(.+)$", re.M)


def doc_the():
    the = []
    for f in sorted(glob.glob(os.path.join(KHO, "**", "*.md"), recursive=True)):
        txt = open(f, encoding="utf-8").read()
        mo = list(DAU.finditer(txt))
        moc = [h.start() for h in re.finditer(r"^#{1,2} ", txt, re.M)] + [len(txt)]
        for m in mo:
            het = min(x for x in moc if x > m.start())
            than = txt[m.start(): het]

            def lay(k):
                r = re.search(rf"^-[ \t]*{k}[ \t]*:[ \t]*(.*)$", than, re.M)
                return r.group(1).strip() if r else ""
            the.append({"ma": m.group(1), "ten": m.group(2).strip(), "file": f, "than": than,
                        "tin_cay": lay("do_tin_cay"), "trang_thai": lay("trang_thai"),
                        "chuyen_gia": lay("can_chuyen_gia"), "da_lam": lay("da_lam_video")})
    return the


def bang(ds):
    dong = ["| Mã | Tên | Tin cậy | Trạng thái | Cần chuyên gia | Đã làm |", "|---|---|---|---|---|---|"]
    for t in ds:
        dong.append(f"| {t['ma']} | {t['ten']} | {t['tin_cay']} | {t['trang_thai']} | {t['chuyen_gia']} | {t['da_lam']} |")
    return "\n".join(dong)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    a = sys.argv[1:]
    the = doc_the()
    if not a:
        print(bang(the)); print(f"\n{len(the)} thẻ")
    elif a[0] == "chua-lam":
        ds = [t for t in the if not t["da_lam"]]
        print(bang(ds)); print(f"\n{len(ds)}/{len(the)} thẻ chưa làm")
    elif a[0] == "tim":
        k = " ".join(a[1:]).lower()
        print(bang([t for t in the if k in t["than"].lower()]))
    elif a[0] == "xem":
        for t in the:
            if t["ma"] == a[1]:
                print(t["than"]); return
        sys.exit(f"Không có thẻ {a[1]}")
    elif a[0] == "da-lam":
        for t in the:
            if t["ma"] == a[1]:
                txt = open(t["file"], encoding="utf-8").read()
                moi = re.sub(r"^(-[ \t]*da_lam_video[ \t]*:).*$", lambda m: f"{m.group(1)} {a[2]}", t["than"], count=1, flags=re.M)
                if moi == t["than"]:
                    moi = t["than"].replace("\n", f"\n- da_lam_video: {a[2]}", 1)
                open(t["file"], "w", encoding="utf-8").write(txt.replace(t["than"], moi, 1))
                print(f"OK {a[1]} -> {a[2]}"); return
        sys.exit(f"Không có thẻ {a[1]}")
    elif a[0] == "muc-luc":
        p = os.path.join(KHO, "MUC-LUC.md")
        phan = ["# Mục lục kho kiến thức (tự sinh: python tools/kho.py muc-luc)\n",
                f"{len(the)} thẻ · cần chuyên gia: {sum(1 for t in the if t['chuyen_gia'].startswith('co'))}"
                f" · đã làm video: {sum(1 for t in the if t['da_lam'])}\n"]
        for f in sorted({t["file"] for t in the}):
            ds = [t for t in the if t["file"] == f]
            phan.append(f"## {os.path.relpath(f, KHO).replace(os.sep, '/')} ({len(ds)} thẻ)\n\n{bang(ds)}\n")
        open(p, "w", encoding="utf-8").write("\n".join(phan))
        print("OK", p, len(the), "thẻ")
    elif a[0] == "kiem":
        loi = 0
        can = ["nguon", "do_tin_cay", "trang_thai", "can_chuyen_gia", "ngay"]
        ma_da = {}
        for t in the:
            thieu = [k for k in can if not re.search(rf"^-[ \t]*{k}[ \t]*:", t["than"], re.M)]
            thieu += [k for k in ("Vấn đề", "Cách làm", "Ý tưởng video") if f"**{k}" not in t["than"]]
            if thieu:
                loi += 1; print(f"THIẾU  {t['ma']}: {', '.join(thieu)}")
            if t["ma"] in ma_da:
                loi += 1; print(f"TRÙNG MÃ {t['ma']}: {os.path.basename(ma_da[t['ma']])} và {os.path.basename(t['file'])}")
            ma_da[t["ma"]] = t["file"]
            if t["trang_thai"] and not t["trang_thai"].startswith(("nhap", "tham_khao", "da_duyet")):
                print(f"TRẠNG THÁI lạ {t['ma']}: {t['trang_thai']}")
            if re.search(r"\d+(?:[.,]\d+)?\s*(?:mg|mcg|µg|ml|mL|UI|IU|cc)\s*/\s*(?:kg|con|lít|l)\b", t["than"]) and \
                    re.search(r"thuốc|kháng sinh|vaccine|vắc|tiêm|liều", t["than"], re.I):
                print(f"NGHI LIỀU {t['ma']}: có dạng 'số mg|ml/kg' gần chữ thuốc/tiêm – người duyệt xem lại")
        for i in range(len(the)):
            for j in range(i + 1, len(the)):
                r = difflib.SequenceMatcher(None, the[i]["ten"].lower(), the[j]["ten"].lower()).ratio()
                if r >= 0.72:
                    print(f"GẦN TRÙNG {r:.2f}: {the[i]['ma']} «{the[i]['ten']}» ~ {the[j]['ma']} «{the[j]['ten']}»")
        print(f"\n{len(the)} thẻ, {loi} lỗi định dạng/mã")
    elif a[0] == "thu-muc":
        p = os.path.join(KHO, "THU-MUC-SACH.md")
        phan = ["# Thư mục sách, sổ tay & nguồn đã dùng (tự sinh: python tools/kho.py thu-muc)\n"]
        for f in sorted(glob.glob(os.path.join(KHO, "**", "*.md"), recursive=True)):
            if os.path.basename(f) in ("MUC-LUC.md", "THU-MUC-SACH.md", "MAU-THE.md", "README.md"):
                continue
            txt = open(f, encoding="utf-8").read()
            moc = [(h.start(), h.group(0)) for h in re.finditer(r"^#{2,3} .*$", txt, re.M)]
            lay = []
            for k, (vt, dau) in enumerate(moc):
                if re.search(r"sách|sổ tay|nguồn|tài liệu", dau, re.I) and not DAU.match(dau) and "mâu thuẫn" not in dau.lower():
                    het = moc[k + 1][0] if k + 1 < len(moc) else len(txt)
                    lay.append(txt[vt:het].strip())
            ten = os.path.relpath(f, KHO).replace(os.sep, "/")
            phan.append(f"## {ten}\n\n" + ("\n\n".join(re.sub(r"^#{2,3} ", "### ", x, count=1) for x in lay)
                                            if lay else "_(xem đầu file)_") + "\n")
        open(p, "w", encoding="utf-8").write("\n".join(phan))
        print("OK", p)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
