"""Tạo prompt_tay_<id>.txt (bản gắn thẻ, tạo tay trên Flow) + prompt_tay_<id>_doan.txt (các đoạn cắt quanh thẻ)
cho MỌI clip của tap08 (tài khoản mới chưa có tool, clip không Thảo cũng tạo tay). Chép từ du_an/tap06/tao_prompt_tay.py. Thứ tự thẻ = thứ tự refs (nguoi + canh).
    python -X utf8 du_an/tap08/tao_prompt_tay.py
"""
import sys, os, re
sys.path.insert(0, "E:/flow-video-kit/tools")
from prompt_mau import doc_du_an, ghep, refs_cua, chuan
d, da = doc_du_an("tap08")
bang = da["anh"]
GT = {"bac": "man", "bacgai": "woman"}
NGAN = {"bac": "a Vietnamese farmer around fifty",
        "bacgai": "a slim, small Vietnamese countrywoman in her mid-fifties, grey-streaked hair in a low bun"}
TEN_THE = {"ME": "Tôi (hình đại diện)", "OUTFIT": "trang-phuc-chuan / TRANG PHUC CHUAN"}
bang_the = []
for c in da["clip"]:
    co_thao = "thao" in c.get("nguoi", [])
    p = ghep(da, c)
    doan = p.split("\n\n")
    idx = [i for i, x in enumerate(doan) if x.startswith("The first reference image")]
    assert len(idx) == 1, c["id"]
    cau = []
    for r in refs_cua(da, c):
        nv = da["nhan_vat"].get(r)
        if r in da["boi_canh"]:
            cau.append(f"The place looks exactly like [[{bang[r]}]]: keep its layout, walls and colours.")
        elif nv.get("chuan"):
            g = chuan(nv["chuan"])
            ao = g["wardrobe"].replace("@OUTFIT", "[[OUTFIT]]", 1).replace("@OUTFIT", "that outfit photo")
            cau.append(f"{nv['ten']} is [[ME]]: her face, hairstyle and skin come only from that tagged character. "
                       f"{nv['ten']} is wearing a {ao}.")
        else:
            cau.append(f"{nv['ten']} is the {GT[r]} in [[{bang[r]}]]: {NGAN[r]}, wearing {nv['ao']}; "
                       f"in the video this is one single person.")
    doan[idx[0]] = " ".join(cau)
    out = "\n\n".join(doan)
    assert out.count("[[ME]]") == (1 if co_thao else 0) and out.count("[[OUTFIT]]") == (1 if co_thao else 0) and "@" not in out, c["id"]
    open(os.path.join(d, f"prompt_tay_{c['id']}.txt"), "w", encoding="utf-8").write(out)
    # Các đoạn cắt quanh thẻ: dán đoạn 1, gõ @ chọn thẻ 1, đưa con trỏ về CUỐI ô, dán đoạn 2, ...
    phan = re.split(r"\[\[([^\]]+)\]\]", out)
    the = phan[1::2]
    ra = [f"{c['id']} – {c['sec']} s – {len(the)} thẻ theo thứ tự: " + " → ".join(the),
          "Cách dán: dán ĐOẠN 1; gõ @ chọn THẺ 1; bấm Ctrl+End đưa con trỏ về cuối ô; dán ĐOẠN 2; ... "
          "(mỗi đoạn dán nguyên, kể cả dấu cách ở đầu/cuối).", ""]
    for i, t in enumerate(phan):
        if i % 2 == 0:
            ra += [f"===== ĐOẠN {i // 2 + 1} (dán) =====", t, ""]
        else:
            ra += [f"===== THẺ {i // 2 + 1}: gõ @ rồi chọn \"{TEN_THE.get(t, t)}\" =====", ""]
    open(os.path.join(d, f"prompt_tay_{c['id']}_doan.txt"), "w", encoding="utf-8").write("\n".join(ra))
    bang_the.append((c["id"], c["sec"], len(out), the))
    print(c["id"], c["sec"], "s", len(out), "ký tự", the)
