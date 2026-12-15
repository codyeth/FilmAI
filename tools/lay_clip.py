"""Chuyển file mp4 MỚI NHẤT vừa tải về (thư mục Tải về) vào du_an/<ma>/clips/<TEN>.mp4.
Dùng ngay sau khi bấm nút tải 1 clip trên trang project Flow.

    python -X utf8 tools/lay_clip.py tap08 TAP08-C03
    python -X utf8 tools/lay_clip.py tap08 TAP08-C03 --cho 60     # chờ tối đa 60 s cho file tải xong

Bỏ qua file đã đặt tên kiểu <MA>-Cxx (file của tool hàng loạt). Chỉ nhận file sửa trong 3 phút gần nhất.
"""
import argparse, shutil, sys, time
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent


def tim(tai, tien_to):
    ds = [f for f in tai.glob("*.mp4")
          if not f.name.upper().startswith(tien_to) and time.time() - f.stat().st_mtime < 180
          and not Path(str(f) + ".crdownload").exists()]
    return max(ds, key=lambda f: f.stat().st_mtime) if ds else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma")
    ap.add_argument("ten", help="tên file đích, vd TAP08-C03")
    ap.add_argument("--cho", type=int, default=40)
    ap.add_argument("--tai", default=str(Path.home() / "Downloads"))
    a = ap.parse_args()
    dich = GOC / "du_an" / a.ma / "clips"
    dich.mkdir(parents=True, exist_ok=True)
    ra = dich / f"{a.ten}.mp4"
    if ra.exists():
        sys.exit(f"LỖI: {ra} đã có. Clip gen lại thì đặt tên {a.ten}_lan2.")
    tien_to = a.ten.split("-")[0].upper() + "-"
    for _ in range(a.cho):
        f = tim(Path(a.tai), tien_to)
        if f:
            time.sleep(1)  # cho trình duyệt ghi xong
            shutil.move(str(f), ra)
            print(f"{a.ten} <- {f.name}")
            return
        time.sleep(1)
    sys.exit("LỖI: không thấy file mp4 mới trong thư mục Tải về.")


if __name__ == "__main__":
    main()
