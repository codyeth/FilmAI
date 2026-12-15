"""Chia file danh sách video kênh (định dạng zookit_channel_videos) thành nhiều phần.

    python tools/chia_kenh.py <file.json>                 # chia 2 phần
    python tools/chia_kenh.py <file.json> --phan 3        # chia 3 phần
    python tools/chia_kenh.py <file.json> --toi-da 199    # tự tính số phần để mỗi phần <= 199 video

Ghi <ten>_phan1.json, <ten>_phan2.json... cạnh file gốc. Giữ nguyên phần đầu (version, format,
platform, channelUrl, scrapedAt), chỉ chia mảng "videos" theo đúng thứ tự.
"""
import argparse
import json
import math
import os


def main():
    ap = argparse.ArgumentParser(description="Chia file video kênh thành nhiều phần")
    ap.add_argument("file")
    ap.add_argument("--phan", type=int, default=2, help="số phần (mặc định 2)")
    ap.add_argument("--toi-da", type=int, default=199, help="tối đa video mỗi phần (mặc định 199)")
    a = ap.parse_args()

    with open(a.file, encoding="utf-8") as f:
        goc = json.load(f)
    videos = goc.get("videos", [])
    n = len(videos)
    phan = max(a.phan, math.ceil(n / a.toi_da) if n else 1)
    co = math.ceil(n / phan) if n else 0

    goc_ten, _ = os.path.splitext(a.file)
    print(f"{n} video -> {phan} phần, mỗi phần tối đa {co}")
    for i in range(phan):
        khuc = videos[i * co:(i + 1) * co]
        out = {k: v for k, v in goc.items() if k != "videos"}
        out["videos"] = khuc
        ra = f"{goc_ten}_phan{i + 1}.json"
        with open(ra, "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=2)
        print(f"  {ra}: {len(khuc)} video")


if __name__ == "__main__":
    main()
