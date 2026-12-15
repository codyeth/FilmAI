"""Vẽ lớp hậu kỳ thành ảnh PNG trong suốt: chữ nổi, thẻ bình luận, ảnh minh hoạ, logo, watermark ẩn, endcard.
Được tools/xep_clip.py gọi; chạy riêng để xem thử:

    python tools/hau_ky.py thu <thư mục ra>      # vẽ mẫu mọi kiểu chữ ra PNG để xem

Kiểu chữ (`kieu`):
  tieu_de   chữ to giữa phía trên (câu hỏi vấn đề, 0-3 s đầu)
  buoc      "BƯỚC 1: Quây bạt kín gió" -> huy hiệu vàng + chữ trắng trên nền tối, phía dưới
  chot      danh sách ý chốt (dòng cách bằng \\n hoặc "dong": [...]) có dấu tích, giữa màn
  phu       một dòng phụ đề nhỏ phía dưới
  binh_luan thẻ bình luận trắng (cần "ten"), phía trên
  luu       nhãn "LƯU LẠI ĐỂ LÀM THEO" có biểu tượng, phía trên
"""
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1920
FONT_DIR = "C:/Windows/Fonts/"
VANG = (255, 214, 0)
Y_MAC_DINH = {"tieu_de": 230, "buoc": 1250, "chot": 700, "phu": 1500, "binh_luan": 260, "luu": 450}
Y_VI_TRI = {"tren": 230, "giua": 760, "duoi": 1250}


def font(co, dam=True):
    for ten in (["seguibl.ttf", "segoeuib.ttf", "arialbd.ttf"] if dam else ["segoeuib.ttf", "segoeui.ttf", "arial.ttf"]):
        p = os.path.join(FONT_DIR, ten)
        if os.path.exists(p):
            return ImageFont.truetype(p, co)
    return ImageFont.load_default()


def xuong_dong(d, chu, fo, rong):
    dong, cur = [], ""
    for tu in chu.split():
        thu = (cur + " " + tu).strip()
        if d.textlength(thu, font=fo) <= rong or not cur:
            cur = thu
        else:
            dong.append(cur)
            cur = tu
    if cur:
        dong.append(cur)
    return dong


def _cat_vua(im):
    bb = im.getbbox()
    return im.crop(bb) if bb else im


def ve_chu(o):
    """o: dict mục chữ. Trả (ảnh RGBA đã cắt sát, x, y) để overlay lên khung 1080x1920."""
    kieu = o.get("kieu", "phu")
    noi = str(o.get("noi", ""))
    im = Image.new("RGBA", (W, 900), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if kieu == "tieu_de":
        fo = font(int(o.get("co", 80)))
        y = 10
        for dong in xuong_dong(d, noi, fo, 960):
            w = d.textlength(dong, font=fo)
            d.text(((W - w) / 2, y), dong, font=fo, fill=o.get("mau", VANG), stroke_width=9, stroke_fill="black")
            y += int(fo.size * 1.2)
    elif kieu == "buoc":
        nhan, than = "", noi
        if ":" in noi and noi.split(":")[0].strip().upper().startswith(("BƯỚC", "BUOC", "ĐẦU TIÊN", "SAU ĐÓ", "CUỐI CÙNG")):
            nhan, than = noi.split(":", 1)[0].strip().upper(), noi.split(":", 1)[1].strip()
        fo_n, fo = font(54), font(int(o.get("co", 62)))
        dong = xuong_dong(d, than, fo, 900)
        cao = 30 + (80 if nhan else 0) + len(dong) * int(fo.size * 1.25) + 30
        d.rounded_rectangle([60, 40, W - 60, 40 + cao], 36, fill=(0, 0, 0, 175))
        y = 70
        if nhan:
            wn = d.textlength(nhan, font=fo_n)
            d.rounded_rectangle([(W - wn) / 2 - 30, 0, (W + wn) / 2 + 30, 84], 42, fill=VANG)
            d.text(((W - wn) / 2, 8), nhan, font=fo_n, fill="black")
            y = 110
        for l in dong:
            w = d.textlength(l, font=fo)
            d.text(((W - w) / 2, y), l, font=fo, fill="white", stroke_width=3, stroke_fill="black")
            y += int(fo.size * 1.25)
    elif kieu == "chot":
        cac = o.get("dong") or [x for x in noi.split("\n") if x.strip()]
        fo, fo_t = font(int(o.get("co", 56))), font(66)
        tieu = o.get("tieu", "")
        y = 30
        tong = (100 if tieu else 0) + len(cac) * 110 + 60
        d.rounded_rectangle([50, 0, W - 50, tong], 40, fill=(0, 0, 0, 185))
        if tieu:
            w = d.textlength(tieu, font=fo_t)
            d.text(((W - w) / 2, y), tieu, font=fo_t, fill=VANG, stroke_width=4, stroke_fill="black")
            y += 100
        for i, l in enumerate(cac):
            d.ellipse([90, y + 4, 160, y + 74], fill=VANG)
            d.line([(106, y + 40), (121, y + 56), (146, y + 22)], fill="black", width=9, joint="curve")
            for k, ll in enumerate(xuong_dong(d, l, fo, 820)[:2]):
                d.text((185, y + k * 62), ll, font=fo if k == 0 else font(46), fill="white")
            y += 110
    elif kieu == "binh_luan":
        ten, fo, fo_ten = o.get("ten", "Người xem"), font(50, False), font(46)
        dong = xuong_dong(d, noi, fo, 760)
        cao = 120 + len(dong) * 64
        d.rounded_rectangle([60, 0, W - 60, cao], 34, fill=(255, 255, 255, 245))
        d.ellipse([90, 30, 170, 110], fill=(120, 144, 156))
        chu_dau = ten.strip()[:1].upper() or "?"
        wc = d.textlength(chu_dau, font=fo_ten)
        d.text((130 - wc / 2, 42), chu_dau, font=fo_ten, fill="white")
        d.text((195, 28), ten, font=fo_ten, fill=(40, 40, 40))
        y = 90
        for l in dong:
            d.text((195, y), l, font=fo, fill=(20, 20, 20))
            y += 64
    elif kieu == "luu":
        chu = noi or "LƯU LẠI ĐỂ LÀM THEO"
        fo = font(64)
        w = d.textlength(chu, font=fo)
        d.rounded_rectangle([(W - w) / 2 - 110, 0, (W + w) / 2 + 40, 110], 55, fill=(229, 57, 53, 235))
        x0 = (W - w) / 2 - 80
        d.polygon([(x0, 22), (x0 + 44, 22), (x0 + 44, 92), (x0 + 22, 72), (x0, 92)], fill="white")
        d.text(((W - w) / 2 + 0, 14), chu, font=fo, fill="white")
    else:  # phu
        fo = font(int(o.get("co", 54)))
        y = 0
        for l in xuong_dong(d, noi, fo, 960):
            w = d.textlength(l, font=fo)
            d.text(((W - w) / 2, y), l, font=fo, fill="white", stroke_width=6, stroke_fill="black")
            y += int(fo.size * 1.2)
    im = _cat_vua(im)
    y = o.get("y")
    if y is None:
        y = Y_VI_TRI.get(o.get("vi_tri"), Y_MAC_DINH.get(kieu, 1250))
    return im, (W - im.width) // 2, int(y)


def ve_anh(duong_dan, rong=620):
    im = Image.open(duong_dan).convert("RGBA")
    im = im.resize((rong, int(im.height * rong / im.width)))
    vien = Image.new("RGBA", (im.width + 24, im.height + 24), (255, 255, 255, 255))
    m = Image.new("L", vien.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, *vien.size], 28, fill=255)
    vien.putalpha(m)
    vien.alpha_composite(im, (12, 12))
    return vien


def ve_logo(duong_dan, co=150, tron=True, do_ro=0.9):
    im = Image.open(duong_dan).convert("RGBA")
    s = min(im.size)
    im = im.crop(((im.width - s) // 2, (im.height - s) // 2, (im.width + s) // 2, (im.height + s) // 2)).resize((co, co))
    if tron:
        m = Image.new("L", (co, co), 0)
        ImageDraw.Draw(m).ellipse([0, 0, co - 1, co - 1], fill=255)
        im.putalpha(m)
        ra = Image.new("RGBA", (co + 10, co + 10), (0, 0, 0, 0))
        ImageDraw.Draw(ra).ellipse([0, 0, co + 9, co + 9], fill=(255, 255, 255, 255))
        ra.alpha_composite(im, (5, 5))
        im = ra
    a = im.getchannel("A").point(lambda v: int(v * do_ro))
    im.putalpha(a)
    return im


def ve_watermark(chu, do_ro=0.05):
    """Chữ tên kênh lặp chéo phủ cả khung, rất mờ (mắt thường gần như không thấy, vẫn chứng minh nguồn)."""
    lon = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(lon)
    fo = font(46, False)
    a = int(255 * do_ro)
    w = d.textlength(chu, font=fo) + 160
    for hang, y in enumerate(range(0, H * 2, 230)):
        x = -(hang % 2) * w / 2
        while x < W * 2:
            d.text((x, y), chu, font=fo, fill=(255, 255, 255, a))
            x += w
    lon = lon.rotate(28, resample=Image.BICUBIC)
    return lon.crop((W // 2, H // 2, W // 2 + W, H // 2 + H))


def ve_endcard(nen_khung, ec, ten_kenh):
    """nen_khung: ảnh khung cuối video (PIL). ec: dict endcard trong dung.json."""
    im = nen_khung.convert("RGB").resize((W, H)).filter(ImageFilter.GaussianBlur(8))
    im = Image.eval(im, lambda v: int(v * 0.4)).convert("RGBA")
    d = ImageDraw.Draw(im)

    def giua(y, t, fo, mau, st=8):
        for l in xuong_dong(d, t, fo, 980):
            w = d.textlength(l, font=fo)
            d.text(((W - w) / 2, y), l, font=fo, fill=mau, stroke_width=st, stroke_fill="black")
            y += int(fo.size * 1.2)
        return y

    y = 420
    if ec.get("tieu_de"):
        y = giua(y, ec["tieu_de"], font(80), "white") + 20
    if ec.get("nhan"):
        y = giua(y, ec["nhan"], font(100), VANG) + 40
    for i, muc in enumerate(ec.get("y", [])):
        a, b = (muc + [""])[:2] if isinstance(muc, list) else (muc, "")
        d.ellipse([90, y + 6, 170, y + 86], fill=VANG)
        fo = font(58)
        n = str(i + 1)
        d.text((130 - d.textlength(n, font=fo) / 2, y + 8), n, font=fo, fill="black")
        d.text((200, y), a, font=fo, fill="white", stroke_width=5, stroke_fill="black")
        if b:
            d.text((200, y + 72), b, font=font(46, False), fill=(230, 230, 230), stroke_width=4, stroke_fill="black")
        y += 175
    nut = ec.get("nut", "+ Theo dõi")
    if nut:
        fo = font(60)
        w = d.textlength(nut, font=fo)
        y = max(y + 40, 1300)
        d.rounded_rectangle([(W - w) / 2 - 50, y, (W + w) / 2 + 50, y + 104], 52, fill=(24, 119, 242))
        d.text(((W - w) / 2, y + 10), nut, font=fo, fill="white")
        y += 140
    giua(y, ec.get("ten_kenh", ten_kenh), font(52), "white", 5)
    return im.convert("RGB")


def thu(thu_muc):
    os.makedirs(thu_muc, exist_ok=True)
    nen = Image.new("RGB", (W, H), (120, 140, 110))
    mau = [
        {"kieu": "tieu_de", "noi": "Heo con cứ rét là tiêu chảy?"},
        {"kieu": "luu"},
        {"kieu": "buoc", "noi": "BƯỚC 1: Quây bạt kín gió, cao hơn lưng heo"},
        {"kieu": "chot", "tieu": "NHỚ 3 VIỆC", "dong": ["Quây bạt kín gió", "Lót rơm khô thật dày", "Bóng sưởi treo vừa tầm"]},
        {"kieu": "phu", "noi": "Ổ úm tuần đầu giữ khoảng 32–35 độ"},
        {"kieu": "binh_luan", "ten": "Bác H. ở Thái Bình", "noi": "Lợn con nhà tôi cứ đến đêm là run, phải làm sao cô?"},
    ]
    for i, o in enumerate(mau):
        im, x, y = ve_chu(o)
        khung = nen.copy().convert("RGBA")
        khung.alpha_composite(im, (x, y))
        khung.convert("RGB").save(os.path.join(thu_muc, f"mau_{i}_{o['kieu']}.jpg"), quality=85)
    wm = ve_watermark("Thu Thảo - Cuộc sống chăn nuôi", 0.25)
    khung = nen.copy().convert("RGBA")
    khung.alpha_composite(wm)
    khung.convert("RGB").save(os.path.join(thu_muc, "mau_watermark_dam_de_xem.jpg"), quality=85)
    print("OK", thu_muc)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) >= 3 and sys.argv[1] == "thu":
        thu(sys.argv[2])
    else:
        sys.exit(__doc__)
