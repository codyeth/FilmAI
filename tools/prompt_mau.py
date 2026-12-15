"""Ghép prompt video Flow theo công thức cố định (dùng cho drama, quảng cáo, review, giáo dục...).

    python tools/prompt_mau.py <ma | thư mục dự án> [C01 C02 ...]    # in prompt ra để đọc soát

Công thức (mỗi khối một đoạn, cách nhau dòng trống):
  1. Mở đầu: tỉ lệ, kiểu hình, số shot, ánh sáng, chất da.
  2. Bối cảnh: tả nơi + bức tường phía sau đúng như ảnh SET (+ thứ KHÔNG có, nếu cần).
  3. Ảnh tham chiếu: ảnh thứ mấy là ai/vật gì, tả mặt + áo/đồ ĐÚNG như ảnh.
  4. Khoá: đúng N người, không ai nhân đôi; vị trí trái/phải; đồ cầm tay giữ suốt clip.
  5. Shot 1..n: khung hình, người, hành động, thoại kèm cách nói; người nghe im, khép môi.
  6. Âm thanh: không nhạc nền, không phụ đề, chỉ nói đúng lời đã viết, giọng gì.
Hàm chính: ghep(du_an, clip) -> str. du_an = nội dung kich_ban.json (dict), clip = một mục trong "clip".

Nhân vật chuẩn: nhan_vat.<khoa>.chuan = "thao" -> lấy NGUYÊN các khối trong nhan-vat-thao/nhan-vat-thao.json
(câu mở đầu, áo thả ngoài, trang phục, biểu cảm, giọng, kết prompt); bỏ qua ta/ao/giong tự viết. Ảnh của khoá đó
phải là ô ảnh tải từ nhan-vat-thao/anh/trang-phuc-chuan.png (mặt + trang phục lấy từ ảnh, không tả mặt bằng chữ).
"""
import json
import os
import re
import sys

THU_TU = ["first", "second", "third", "fourth", "fifth", "sixth", "seventh"]
SO = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven"}

MAC_DINH = {
    "ty_le": "9:16 vertical",
    "kieu_hinh": "live-action photorealistic video with real Vietnamese people",
    "anh_sang": "Bright, clear, even light on every face and every corner, like a well-lit daytime place. Natural true-to-life colours.",
    "da": "Real skin up close with visible pores, fine lines and a natural uneven tone, true to life and unretouched.",
    "ngon_ngu": "Vietnamese",
    "giong_vung": "a natural Northern Hanoi accent",
    "am_thanh": "Only quiet room tone. No background music, no background voices. No subtitles, no captions, no on-screen text. Only the lines written above are spoken.",
}
GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_CHUAN = {}


def chuan(ten):
    """Khối chuẩn nhân vật (vd 'thao' -> nhan-vat-thao/nhan-vat-thao.json)."""
    if ten not in _CHUAN:
        with open(os.path.join(GOC, f"nhan-vat-{ten}", f"nhan-vat-{ten}.json"), encoding="utf-8") as fh:
            _CHUAN[ten] = json.load(fh)
    return _CHUAN[ten]


def _nv_chuan(du_an, clip):
    """[(khoa, ten, goi_chuan)] các nhân vật chuẩn có mặt trong clip."""
    ra = []
    for x in clip.get("nguoi", []):
        nv = du_an.get("nhan_vat", {}).get(x, {})
        if nv.get("chuan"):
            ra.append((x, nv.get("ten", x), chuan(nv["chuan"])))
    return ra


VI_TRI = {"trai": "on the left side of the frame", "giua": "in the centre of the frame", "phai": "on the right side of the frame"}


def khung(du_an):
    k = dict(MAC_DINH)
    k.update(du_an.get("khung", {}))
    return k


def refs_cua(du_an, clip):
    """Danh sách KHOÁ ảnh theo đúng thứ tự gắn: clip['refs'] nếu có, không thì nguoi (+vat) + canh."""
    if clip.get("refs") is not None:
        return list(clip["refs"])
    r = [x for x in clip.get("nguoi", []) + clip.get("vat", []) if du_an.get("nhan_vat", {}).get(x, {}).get("loai") != "giong"]
    if clip.get("canh"):
        r.append(clip["canh"])
    return r


def _ten(du_an, khoa):
    return du_an.get("nhan_vat", {}).get(khoa, {}).get("ten", khoa)


def _ta_ref(du_an, khoa, i):
    nv = du_an.get("nhan_vat", {}).get(khoa)
    bc = du_an.get("boi_canh", {}).get(khoa)
    so = THU_TU[i]
    if bc is not None:
        return (f"The {so} reference image shows the place itself, empty: keep its layout, furniture, walls and colours "
                f"exactly as in that image.")
    if nv is None:
        return f"The {so} reference image shows {khoa}."
    if nv.get("loai") == "vat":
        return (f"The {so} reference image shows {nv['ten']}: {nv.get('ta', '')}. Keep its exact shape, colours and "
                f"details as in that image; in the video there is exactly one of it.").replace(": .", ".")
    if nv.get("chuan"):
        ten = nv.get("ten", khoa)
        ao = (chuan(nv["chuan"])["wardrobe"].replace("the reference photo @OUTFIT", f"the {so} reference image")
              .replace("@OUTFIT", "that image").replace("wardrobe reference", "face and wardrobe reference"))
        return (f"The {so} reference image shows {ten}: a single photo of this one person; keep her face, hairstyle and "
                f"skin exactly as in that photo, and in the video this is one single person. {ten} is wearing a {ao}.")
    ao = f", wearing {nv['ao']}" if nv.get("ao") else ""
    if nv.get("anh_don"):   # ảnh ref là 1 tấm chân dung, không phải sheet nhiều góc
        return (f"The {so} reference image shows {nv['ten']}, who is {nv.get('ta', 'a person')}{ao}; that image is a "
                f"single photo of this one person: keep her face, hairstyle and clothes exactly as in that photo, and in "
                f"the video this is one single person.")
    return (f"The {so} reference image shows {nv['ten']}, who is {nv.get('ta', 'a person')}{ao}; that image is a "
            f"character sheet of this one person seen from several angles, and in the video this is one single person.")


def _hoa(s):
    return s[:1].upper() + s[1:]


def _thoai(du_an, k, t, co_nguoi=True):
    nv = du_an.get("nhan_vat", {}).get(t["ai"], {})
    ten = nv.get("ten", t["ai"])
    giong = t.get("giong") or nv.get("giong", "a natural voice")
    cach = t.get("cach", "natural and clear")
    if nv.get("chuan") and not t.get("ngoai_khung"):
        return (f"{ten} speaks {k['ngon_ngu']}, {cach}, with {chuan(nv['chuan'])['voice_id']}, every word clear, saying "
                f"the line exactly once word for word, and says: {t['noi']} Only {ten} speaks in this shot, and the line "
                f"ends before the cut; everyone else stays silent with lips closed.")
    if nv.get("loai") == "giong" or t.get("ngoai_khung"):
        s = f"A voice from off screen ({ten}, {giong}) speaks {k['ngon_ngu']}, {cach}, and says: {t['noi']}"
        s += (" Nobody in the frame moves their lips; everyone in the frame stays silent with closed lips." if co_nguoi
              else " Nobody appears on screen; the voice is only heard over the picture.")
    else:
        s = (f"{ten} speaks {k['ngon_ngu']}, {cach}, in {giong} with {k['giong_vung']}, every word clear, and says: "
             f"{t['noi']} Only {ten} speaks in this shot, and the line ends before the cut; everyone else stays silent "
             f"with lips closed.")
    return s


def ghep(du_an, clip):
    k = khung(du_an)
    shots = clip.get("shots") or [clip]
    n = len(shots)
    nguoi = [x for x in clip.get("nguoi", []) if du_an.get("nhan_vat", {}).get(x, {}).get("loai", "nguoi") == "nguoi"]
    doan = []

    # 1. Mở đầu
    ke = ("told in one single continuous shot" if n == 1 else f"told in {SO.get(n, n)} shots joined by clean hard cuts")
    cung = "the same place, the same light and the same people" if nguoi else "the same place and the same light"
    doan.append(f"{k['ty_le']} {k['kieu_hinh']}. One short scene in a single place, {ke}; {cung} in every shot. "
                f"{clip.get('anh_sang', k['anh_sang'])}" + (f" {k['da']}" if nguoi else ""))

    # 2. Bối cảnh
    bc = du_an.get("boi_canh", {}).get(clip.get("canh"), {})
    if bc:
        s = bc.get("ta", "")
        if bc.get("tuong"):
            s += f" The background wall is exactly as in the place reference image: {bc['tuong']}."
        if bc.get("khong_co"):
            s += f" There is no {bc['khong_co']} anywhere in the room."
        doan.append(s.strip())

    # 3. Ảnh tham chiếu
    refs = refs_cua(du_an, clip)
    if refs:
        doan.append(" ".join(_ta_ref(du_an, r, i) for i, r in enumerate(refs[:7])))

    # 4. Khoá người / vị trí / đồ
    khoa = []
    vt = clip.get("vi_tri", {})
    if vt:
        khoa.append("Screen direction is fixed: " + ", ".join(f"{_ten(du_an, a)} {VI_TRI.get(b, b)}" for a, b in vt.items()) + ".")
    if nguoi:
        ds = ", ".join(_ten(du_an, x) for x in nguoi)
        khoa.append(f"Exactly {SO.get(len(nguoi), len(nguoi))} {'person is' if len(nguoi) == 1 else 'people are'} here ({ds}), only "
                    f"{'this one' if len(nguoi) == 1 else 'these ones'}; each person appears only once and nobody is doubled. "
                    f"Everyone keeps the same face and clothes for the whole clip.")
    for _, ten, g in _nv_chuan(du_an, clip):
        khoa.insert(0, g["untuck_lead"].replace("@ME", ten))
    khoa += clip.get("giu", [])
    if khoa:
        doan.append(" ".join(khoa))

    # 5. Shot
    for i, sh in enumerate(shots, 1):
        s = sh.get("khung", "a medium shot at eye level").rstrip(". ")
        if sh.get("giay") and n > 1:
            s += f"; this shot lasts about {sh['giay']} seconds"
        s = (f"Shot {i}: {s}." if n > 1 else _hoa(s) + ".")
        if sh.get("hanh_dong"):
            s += " " + _hoa(sh["hanh_dong"].rstrip(". ")) + "."
        t = sh.get("thoai")
        if t:
            s += " " + _thoai(du_an, k, t, co_nguoi=bool(nguoi))
        elif nguoi:
            s += " Nobody speaks in this shot; everyone's lips stay closed."
        doan.append(s)

    # 5b. Biểu cảm chuẩn (theo lời của nhân vật chuẩn trong clip)
    for khoa_nv, ten, g in _nv_chuan(du_an, clip):
        loi = [sh["thoai"] for sh in shots if sh.get("thoai", {}).get("ai") == khoa_nv]
        expr = (", ".join(f"{t.get('cach', 'natural')} on '{t['noi']}'" for t in loi) + "."
                if loi else "calm and attentive while listening.")
        doan.append(g["face"].replace("{expr}", expr).replace("Her face", f"{ten}'s face"))

    # 6. Âm thanh
    doan.append(f"{clip.get('am_thanh', k['am_thanh'])} Every voice speaks {k['ngon_ngu']}"
                + (f" with {k['giong_vung']}." if k.get("giong_vung") else "."))

    # 7. Kết chuẩn (luôn cuối) + câu mở đầu chuẩn (luôn đầu)
    nvc = _nv_chuan(du_an, clip)
    for _, ten, g in nvc:
        doan.append(g["end"].replace("The blouse", f"{ten}'s blouse"))
    ra = "\n\n".join(re.sub(r"\s+", " ", d).strip() for d in doan if d.strip())
    if nvc:
        ra = nvc[0][2]["prompt_prefix"].strip().replace("8 giây", f"{clip.get('sec', 8)} giây") + " " + ra
    return ra


def doc_du_an(ma_hoac_thu_muc):
    """Nhận mã (tìm ở du_an/<ma>) hoặc đường dẫn thư mục; trả (thư mục, dict)."""
    goc = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    d = ma_hoac_thu_muc if os.path.isdir(ma_hoac_thu_muc) else os.path.join(goc, "du_an", ma_hoac_thu_muc)
    f = os.path.join(d, "kich_ban.json")
    if not os.path.exists(f):
        sys.exit(f"LỖI: không thấy {f}")
    with open(f, encoding="utf-8") as fh:
        return os.path.abspath(d), json.load(fh)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    _, da = doc_du_an(sys.argv[1])
    chi = set(sys.argv[2:])
    for c in da["clip"]:
        if not chi or c["id"] in chi:
            p = c.get("prompt") or ghep(da, c)
            print(f"===== {c['id']} ({c.get('sec')} s, {len(p)} ký tự)\n{p}\n")
