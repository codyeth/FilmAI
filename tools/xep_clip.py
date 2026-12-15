"""Dựng final từ các clip đã tải: cắt in/out, đổi tốc độ, ghép, scale 1080x1920, chuẩn âm lượng,
rồi gắn chữ nổi, ảnh minh hoạ, người nói ở góc (PiP), endcard, logo kênh và watermark ẩn.

    python tools/xep_clip.py <ma | thư mục dự án>          # đọc <thư mục>/dung.json

dung.json:
{
  "thu_muc_clip": "clips",        # tương đối với thư mục dự án, hoặc đường dẫn tuyệt đối
  "ra": "final.mp4",              # tên file ra (trong thư mục dự án), tuỳ chọn
  "toc_do": 1.0,                  # tốc độ chung (1.05-1.1 cho đỡ lê thê), tuỳ chọn
  "lufs": -16,                    # âm lượng đích, tuỳ chọn
  "kenh": "thu-thao",             # kenh/<kenh>/kenh.json -> logo + watermark ẩn + metadata; bỏ trống = không gắn
  "clip": [
    {"file": "DR01-C01.mp4", "in": 0.4, "out": 4.9,
     "chu": [{"kieu": "tieu_de", "noi": "Heo con cứ rét là tiêu chảy?", "tu": 0, "den": 2.5}]},
    {"file": "DR01-C02.mp4", "in": 0.3,                                 # thiếu out = tới hết clip
     "chu": [{"kieu": "buoc", "noi": "BƯỚC 1: Quây bạt kín gió", "tu": 0.3}],   # thiếu den = hết đoạn
     "anh": [{"file": "anh/bat.png", "tu": 1, "den": 4, "y": 300, "rong": 620}]},
    {"file": "DR01-C03.mp4", "in": 0.2, "out": 5.6, "toc_do": 1.1,
     "nen": "DR01-B03.mp4", "nen_in": 0.5, "pip": {"vi_tri": "duoi_phai", "co": 0.36}}
  ],
  "chu": [{"kieu": "phu", "noi": "...", "tu": 30.5, "den": 33}],       # chữ theo giây của cả final, tuỳ chọn
  "endcard": {"giay": 4, "tieu_de": "CHUỒNG KHÔ, HEO VUI", "nhan": "NHỚ 3 VIỆC",
              "y": [["Nền dốc ~3%", "về phía rãnh"], ["..."]], "nut": "+ Theo dõi"}
}
- "tu"/"den" của chữ/ảnh trong một clip tính theo giây của đoạn đã cắt (sau tốc độ).
- Kiểu chữ: tieu_de, buoc, chot (dùng "dong": [...], "tieu": "..."), phu, binh_luan ("ten"), luu. Xem tools/hau_ky.py.
- "nen": cảnh minh hoạ toàn màn (tắt tiếng), clip chính thu vào khung góc. vi_tri: duoi_phai|duoi_trai|tren_phai|tren_trai.
- Ảnh "file" tương đối với thư mục dự án.
Cần ffmpeg + ffprobe trong PATH, Pillow. Clip không có tiếng thì tự chèn lặng.
"""
import json
import os
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hau_ky  # noqa: E402
from PIL import Image  # noqa: E402

W, H, FPS = 1080, 1920, 30
GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def thoi_luong_va_tieng(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type",
                        "-of", "json", f], capture_output=True, text=True, check=True)
    j = json.loads(r.stdout)
    return float(j["format"]["duration"]), any(s.get("codec_type") == "audio" for s in j.get("streams", []))


def tim_thu_muc(arg):
    if os.path.isdir(arg):
        return os.path.abspath(arg)
    return os.path.join(GOC, "du_an", arg)


def khung_tai(f, giay, ra):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(giay, 0):.3f}", "-i", f, "-frames:v", "1", ra], check=True)
    return Image.open(ra)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    d = tim_thu_muc(sys.argv[1])
    cfg_f = os.path.join(d, "dung.json")
    if not os.path.exists(cfg_f):
        sys.exit(f"LỖI: không thấy {cfg_f}")
    cfg = json.load(open(cfg_f, encoding="utf-8"))
    tm = cfg.get("thu_muc_clip", "clips")
    tm = tm if os.path.isabs(tm) else os.path.join(d, tm)
    ra = os.path.join(d, cfg.get("ra", "final.mp4"))
    toc_chung = float(cfg.get("toc_do", 1.0))
    tam = os.path.join(d, "_hau_ky")
    shutil.rmtree(tam, ignore_errors=True)
    os.makedirs(tam)

    vao, loc, nhan = [], [], []
    lop = []  # (đường dẫn png, x, y, tu, den) theo giây của final

    def them_vao(*args):
        vao.extend(args)
        return sum(1 for a in vao if a == "-i") - 1

    def them_lop(im, x, y, tu, den):
        p = os.path.join(tam, f"lop_{len(lop):03d}.png")
        im.save(p)
        lop.append((p, x, y, tu, den))

    tong = 0.0
    cuoi = None  # (file, giây) để lấy nền endcard
    for c in cfg["clip"]:
        f = os.path.join(tm, c["file"])
        if not os.path.exists(f):
            sys.exit(f"LỖI: thiếu clip {f}")
        dai, co_tieng = thoi_luong_va_tieng(f)
        a = float(c.get("in", 0))
        b = min(float(c.get("out", dai)), dai)
        if b - a < 0.2:
            sys.exit(f"LỖI: {c['file']} in={a} out={b} quá ngắn (clip dài {dai:.2f} s)")
        tdo = float(c.get("toc_do", 1.0)) * toc_chung
        if not 0.5 <= tdo <= 2.0:
            sys.exit(f"LỖI: {c['file']} tốc độ {tdo} ngoài 0.5-2.0")
        k = len(nhan)
        i = them_vao("-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", f)
        chinh = f"[{i}:v]setpts=(PTS-STARTPTS)/{tdo}"
        if c.get("nen"):
            fn = os.path.join(tm, c["nen"])
            if not os.path.exists(fn):
                sys.exit(f"LỖI: thiếu clip nền {fn}")
            dn, _ = thoi_luong_va_tieng(fn)
            na = float(c.get("nen_in", 0))
            if dn - na < b - a:
                print(f"  CẢNH BÁO: nền {c['nen']} ngắn hơn đoạn chính, khung cuối sẽ đứng hình")
            j = them_vao("-ss", f"{na:.3f}", "-t", f"{b - a:.3f}", "-i", fn)
            p = c.get("pip", {})
            co = float(p.get("co", 0.36))
            pw = int(W * co) // 2 * 2
            vt = p.get("vi_tri", "duoi_phai")
            x = "40" if "trai" in vt else f"{W}-w-40"
            y = "260" if "tren" in vt else f"{H}-h-380"
            loc.append(f"[{j}:v]setpts=(PTS-STARTPTS)/{tdo},scale={W}:{H}:force_original_aspect_ratio=increase,"
                       f"crop={W}:{H},fps={FPS},setsar=1,tpad=stop_mode=clone:stop_duration=10[nen{k}]")
            loc.append(f"{chinh},scale={pw}:-2,pad=iw+12:ih+12:6:6:white,fps={FPS},setsar=1[pip{k}]")
            loc.append(f"[nen{k}][pip{k}]overlay=x={x}:y={y}:shortest=1,format=yuv420p[v{k}]")
        else:
            loc.append(f"{chinh},scale={W}:{H}:force_original_aspect_ratio=increase,"
                       f"crop={W}:{H},fps={FPS},setsar=1,format=yuv420p[v{k}]")
        if co_tieng:
            loc.append(f"[{i}:a]asetpts=PTS-STARTPTS,atempo={tdo},aformat=sample_rates=48000:channel_layouts=stereo[a{k}]")
        else:
            loc.append(f"aevalsrc=0:c=stereo:s=48000:d={(b - a) / tdo:.3f}[a{k}]")
        nhan.append(f"[v{k}][a{k}]")
        doan = (b - a) / tdo
        for o in c.get("chu", []):
            im, x0, y0 = hau_ky.ve_chu(o)
            them_lop(im, x0, y0, tong + float(o.get("tu", 0)), tong + float(o.get("den", doan)))
        for o in c.get("anh", []):
            fa = o["file"] if os.path.isabs(o["file"]) else os.path.join(d, o["file"])
            im = hau_ky.ve_anh(fa, int(o.get("rong", 620)))
            them_lop(im, (W - im.width) // 2, int(o.get("y", 300)), tong + float(o.get("tu", 0)),
                     tong + float(o.get("den", doan)))
        print(f"  {c['file']:24} {a:5.2f}-{b:5.2f} s  x{tdo:g}  {'' if co_tieng else '(không tiếng)'}"
              f"{'  + nền ' + c['nen'] if c.get('nen') else ''}{'  chữ x' + str(len(c['chu'])) if c.get('chu') else ''}")
        tong += doan
        cuoi = (f, b - 0.1)

    kenh = {}
    if cfg.get("kenh"):
        kf = os.path.join(GOC, "kenh", cfg["kenh"], "kenh.json")
        if not os.path.exists(kf):
            sys.exit(f"LỖI: không thấy {kf}")
        kenh = json.load(open(kf, encoding="utf-8"))

    ec = cfg.get("endcard")
    if ec:
        g = float(ec.get("giay", 4))
        nen = khung_tai(cuoi[0], cuoi[1], os.path.join(tam, "khung_cuoi.png"))
        pe = os.path.join(tam, "endcard.png")
        hau_ky.ve_endcard(nen, ec, kenh.get("ten", "")).save(pe)
        k = len(nhan)
        i = them_vao("-loop", "1", "-framerate", str(FPS), "-t", f"{g:.3f}", "-i", pe)
        loc.append(f"[{i}:v]scale={W}:{H},setsar=1,format=yuv420p,fade=t=in:st=0:d=0.3[v{k}]")
        loc.append(f"aevalsrc=0:c=stereo:s=48000:d={g:.3f}[a{k}]")
        nhan.append(f"[v{k}][a{k}]")
        print(f"  endcard {g:g} s")
        tong += g

    for o in cfg.get("chu", []):
        im, x0, y0 = hau_ky.ve_chu(o)
        them_lop(im, x0, y0, float(o["tu"]), float(o.get("den", tong)))

    loc.append("".join(nhan) + f"concat=n={len(nhan)}:v=1:a=1[vc][a0]")
    cur = "vc"
    for n, (p, x, y, tu, den) in enumerate(lop):
        i = them_vao("-loop", "1", "-framerate", str(FPS), "-t", f"{den - tu:.3f}", "-i", p)
        loc.append(f"[{i}:v]format=rgba,fade=t=in:st=0:d=0.2:alpha=1,setpts=PTS-STARTPTS+{tu:.3f}/TB[l{n}]")
        loc.append(f"[{cur}][l{n}]overlay=x={x}:y={y}:eof_action=pass[o{n}]")
        cur = f"o{n}"
    meta = []
    if kenh:
        if kenh.get("watermark_an"):
            wm = kenh["watermark_an"]
            p = os.path.join(tam, "watermark.png")
            hau_ky.ve_watermark(wm.get("chu", kenh["ten"]), float(wm.get("do_ro", 0.05))).save(p)
            i = them_vao("-loop", "1", "-framerate", str(FPS), "-t", f"{tong:.3f}", "-i", p)
            loc.append(f"[{cur}][{i}:v]overlay=0:0:eof_action=pass[wm]")
            cur = "wm"
        lg = kenh.get("logo")
        if lg and os.path.exists(os.path.join(GOC, lg["file"])):
            p = os.path.join(tam, "logo.png")
            im = hau_ky.ve_logo(os.path.join(GOC, lg["file"]), int(lg.get("co", 150)), lg.get("tron", True),
                                float(lg.get("do_ro", 0.9)))
            im.save(p)
            vt = lg.get("vi_tri", "tren_phai")
            x = 40 if "trai" in vt else W - im.width - 40
            y = 90 if "tren" in vt else H - im.height - 420
            i = them_vao("-loop", "1", "-framerate", str(FPS), "-t", f"{tong:.3f}", "-i", p)
            loc.append(f"[{cur}][{i}:v]overlay={x}:{y}:eof_action=pass[lg]")
            cur = "lg"
        elif lg:
            print(f"  CẢNH BÁO: không thấy logo {lg['file']}")
        ten = kenh.get("ten", "")
        meta = ["-metadata", f"artist={ten}", "-metadata", f"copyright=© {ten}",
                "-metadata", f"comment=Video gốc của kênh {ten}"]
    loc.append(f"[{cur}]format=yuv420p[v]")
    loc.append(f"[a0]loudnorm=I={cfg.get('lufs', -16)}:TP=-1.5:LRA=11,aresample=48000[a]")

    script = os.path.join(tam, "loc.txt")
    open(script, "w", encoding="utf-8").write(";\n".join(loc))
    lenh = ["ffmpeg", "-v", "error", "-y", *vao, "-filter_complex_script", script, "-map", "[v]", "-map", "[a]",
            "-c:v", "libx264", "-preset", "medium", "-b:v", "6M", "-maxrate", "8M", "-bufsize", "12M",
            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", *meta, "-movflags", "+faststart", ra]
    subprocess.run(lenh, check=True)
    dai, _ = thoi_luong_va_tieng(ra)
    print(f"OK {ra}: {dai:.1f} s (dự tính {tong:.1f} s), {W}x{H}, ~6 Mbps, {len(lop)} lớp chữ/ảnh"
          f"{', logo + watermark ẩn' if kenh else ''}")
    shutil.rmtree(tam, ignore_errors=True)


if __name__ == "__main__":
    main()
