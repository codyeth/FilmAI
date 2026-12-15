"""Cắt khung hình một clip thành ảnh lưới để Claude xem soát (đọc trái -> phải, trên -> dưới).

    python tools/to_khung.py clip.mp4                       # 2 hình/giây cả clip -> clip_khung.png
    python tools/to_khung.py clip.mp4 --fps 6 --tu 1.5 --den 3.5   # soi chỗ có thoại (miệng người nghe, tay, đồ)
    python tools/to_khung.py thu_muc_clip/                  # mỗi clip .mp4 trong thư mục một tờ

Khung thứ k (đếm từ 1) ứng với giây  tu + (k-1)/fps.  Quá 36 khung thì tách nhiều tờ (_1, _2...).
"""
import argparse
import glob
import math
import os
import subprocess
import sys

MAX_KHUNG = 36


def dai(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def to(f, fps, tu, den, cot, rong, ra):
    den = min(den or dai(f), dai(f))
    n = max(1, math.floor((den - tu) * fps + 1e-6))
    cot = min(cot, n)
    hang = math.ceil(min(n, MAX_KHUNG) / cot)
    so_to = math.ceil(n / (cot * hang))
    goc = os.path.splitext(ra or (os.path.splitext(f)[0] + "_khung.png"))[0]
    mau = goc + ("_%d.png" if so_to > 1 else ".png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{tu:.3f}", "-t", f"{den - tu:.3f}", "-i", f,
                    "-vf", f"fps={fps},scale={rong}:-2,tile={cot}x{hang}:padding=4:color=white",
                    "-frames:v", str(so_to), mau], check=True)
    ra_list = [mau % (i + 1) for i in range(so_to)] if so_to > 1 else [mau]
    print(f"{os.path.basename(f)}: {n} khung ({fps}/s, {tu:.2f}-{den:.2f} s), lưới {cot}x{hang} -> " + ", ".join(ra_list))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("vao", help="file .mp4 hoặc thư mục")
    ap.add_argument("--fps", type=float, default=2)
    ap.add_argument("--tu", type=float, default=0.0)
    ap.add_argument("--den", type=float, default=None)
    ap.add_argument("--cot", type=int, default=6)
    ap.add_argument("--rong", type=int, default=240, help="chiều rộng mỗi khung (px)")
    ap.add_argument("-o", "--ra", default=None)
    a = ap.parse_args()
    files = sorted(glob.glob(os.path.join(a.vao, "*.mp4"))) if os.path.isdir(a.vao) else [a.vao]
    if not files:
        sys.exit("Không có clip .mp4")
    for f in files:
        to(f, a.fps, a.tu, a.den, a.cot, a.rong, a.ra if len(files) == 1 else None)


if __name__ == "__main__":
    main()
