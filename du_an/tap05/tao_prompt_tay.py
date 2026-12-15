import sys, os, re
sys.path.insert(0, "E:/flow-video-kit/tools")
from prompt_mau import doc_du_an, ghep, refs_cua, chuan
d, da = doc_du_an("tap05")
bang = da["anh"]
GT = {"bac": "man", "bacgai": "woman"}
NGAN = {"bac": "a Vietnamese farmer around fifty", "bacgai": "a slim, small Vietnamese countrywoman in her mid-fifties, grey-streaked hair in a low bun"}
for c in da["clip"]:
    if "thao" not in c.get("nguoi", []):
        continue
    p = ghep(da, c)
    doan = p.split("\n\n")
    idx = [i for i, x in enumerate(doan) if x.startswith("The first reference image") or "Mô tả: " in x and "The first reference image" in x]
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
    assert out.count("[[ME]]") == 1 and out.count("[[OUTFIT]]") == 1 and "@" not in out, c["id"]
    f = os.path.join(d, f"prompt_tay_{c['id']}.txt")
    open(f, "w", encoding="utf-8").write(out)
    print(c["id"], len(out), re.findall(r"\[\[[^\]]+\]\]", out))
