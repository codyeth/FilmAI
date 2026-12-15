"""Đóng gói JSON cho tool Flow "Nạp Video Loạt" từ du_an/<ma>/kich_ban.json.

    python tools/goi.py <ma | thư mục dự án>                 # cả dự án  -> goi_<ma>.json
    python tools/goi.py <ma> --chi C03 C05                  # gen lại vài clip -> goi_<ma>_sua.json

Kiểm trước khi ghi: id trùng, thời lượng (4/6/8/10 s), ảnh thiếu trong bảng "anh", prompt rỗng, quá 7 ảnh.
Cảnh báo (không chặn): thoại dài so với thời lượng, số/tiền trong thoại, giọng ngoài khung trong clip 1 shot.
In dự toán credit (Omni 1.1 Flash 720p x1). Chỉ dùng thư viện chuẩn.
"""
import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prompt_mau import doc_du_an, ghep, refs_cua  # noqa: E402

GIA = {4: 7, 6: 10, 8: 12, 10: 15}   # credit / clip, Omni 1.1 Flash 720p x1
AM_TIET_GIAY = 3.5                   # tiếng Việt nói tự nhiên ~3,5-4 âm tiết/giây
TIEN = re.compile(r"\d|triệu|nghìn|ngàn|tỷ|trăm|đô la|\bđô\b|\bnợ\b", re.I)


def kiem_va_goi(d, da, chi):
    ma = da.get("ma") or os.path.basename(d)
    tag = re.sub(r"[^A-Za-z0-9]+", "", ma).upper()
    bang = da.get("anh", {})
    clips = da.get("clip", [])
    loi, canh_bao, steps = [], [], []

    ids = [c.get("id") for c in clips]
    for i in sorted({x for x in ids if ids.count(x) > 1}, key=str):
        loi.append(f"id {i} bị trùng (tool gộp dòng trùng id -> mất clip)")
    if chi:
        thieu = set(chi) - set(ids)
        if thieu:
            loi.append("không có clip " + ", ".join(sorted(thieu)))

    for c in clips:
        cid = c.get("id")
        if not cid:
            loi.append("có clip không có id")
            continue
        if chi and cid not in chi:
            continue
        sec = c.get("sec")
        if sec not in GIA:
            loi.append(f"{cid}: sec={sec}, chỉ được 4/6/8/10")
        refs = refs_cua(da, c)
        for r in refs:
            if r not in bang:
                loi.append(f"{cid}: ảnh '{r}' chưa có trong bảng \"anh\" (khoá -> tên ô ảnh trên Flow)")
        if len(refs) > 7:
            loi.append(f"{cid}: {len(refs)} ảnh, tối đa 7 (≤5 diễn viên + 1 bối cảnh)")
        prompt = (c.get("prompt") or ghep(da, c)).strip()
        if not prompt:
            loi.append(f"{cid}: prompt rỗng")
        if len(prompt) > 8000:
            canh_bao.append(f"{cid}: prompt {len(prompt)} ký tự, dài quá nên rút gọn")

        shots = c.get("shots") or [c]
        loi_noi = [s["thoai"] for s in shots if s.get("thoai")]
        am_tiet = sum(len(t["noi"].split()) for t in loi_noi)
        if sec in GIA and am_tiet > sec * AM_TIET_GIAY - 2:
            canh_bao.append(f"{cid}: {am_tiet} âm tiết thoại trong {sec} s, dễ cụt câu hoặc nói vội -> tăng sec hoặc cắt chữ")
        for t in loi_noi:
            if TIEN.search(t["noi"]):
                canh_bao.append(f"{cid}: thoại có số/tiền/nợ ('{t['noi'][:40]}...') -> Flow hay chặn, nên nói vòng")
            ai = da.get("nhan_vat", {}).get(t["ai"], {})
            if (t.get("ngoai_khung") or ai.get("loai") == "giong") and len(shots) == 1 and c.get("nguoi"):
                canh_bao.append(f"{cid}: giọng ngoài khung trong clip 1 shot có người -> người trong khung dễ mấp máy môi")
        if not refs:
            canh_bao.append(f"{cid}: không gắn ảnh nào")

        steps.append({"id": f"{tag}-{cid}", "name": f"{tag}-{cid}", "prompt": prompt, "duration": sec, "sec": sec,
                      "refs": [bang.get(r, r) for r in refs], "res": "720p", "credit": GIA.get(sec, 0)})
    return ma, steps, loi, canh_bao


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Đóng gói JSON cho tool Nạp Video Loạt")
    ap.add_argument("du_an", help="mã dự án (du_an/<ma>) hoặc đường dẫn thư mục")
    ap.add_argument("--chi", nargs="+", default=[], help="chỉ đóng các clip này (gen lại)")
    a = ap.parse_args()

    d, da = doc_du_an(a.du_an)
    ma, steps, loi, canh_bao = kiem_va_goi(d, da, set(a.chi))
    for x in canh_bao:
        print("CẢNH BÁO", x)
    if loi:
        for x in loi:
            print("LỖI", x)
        sys.exit("Chưa ghi gói. Sửa kich_ban.json rồi chạy lại.")

    out = os.path.join(d, f"goi_{ma}{'_sua' if a.chi else ''}.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(steps, f, ensure_ascii=False, indent=1)
    tong = sum(s["credit"] for s in steps)
    print(f"OK {out}\n{len(steps)} clip, {sum(s['duration'] for s in steps)} s, dự toán {tong} credit (720p x1)")
    for s in steps:
        print(f"  {s['id']:14} {s['duration']:>2}s {s['credit']:>2} cr  {len(s['prompt']):>5} ký tự  {', '.join(s['refs'])}")


if __name__ == "__main__":
    main()
