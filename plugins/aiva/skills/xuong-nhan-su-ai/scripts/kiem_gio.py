#!/usr/bin/env python3
"""Kiểm hợp lý số giờ của MỘT vai (B1, sau câu 2).

Đầu vào: tệp JSON (hoặc stdin) dạng
  {"viec": [{"ma": "V01", "ten": "Viết kịch bản", "tan_suat": "ngay|tuan|thang|phat_sinh", "phut": 30,
             "so_lan": 1}]}
  - so_lan: số lần mỗi kỳ (mặc định 1). «ngay» = 22 ngày làm việc/tháng, «tuan» = 4, «thang» = 1.
  - phat_sinh: không cộng vào tổng nếu không có so_lan_thang.

Ra: bảng giờ/tháng từng việc, tổng, % sức người (176 giờ/tháng) và cờ:
  VUOT_SUC   tổng > 176 giờ/tháng → hỏi xác nhận đúng 1 câu trước khi chấm
  NGHI_VAN   một việc ≥ 4 giờ/ngày hoặc chiếm > 50% tổng → hỏi lại đúng việc đó
Không có cột tiền. Mọi số giữ 1 chữ số thập phân.
Dùng: python3 kiem_gio.py viec.json   (in JSON + bảng markdown)
"""
import json
import sys

SUC_NGUOI = 176.0
N_KY = {"ngay": 22, "tuan": 4, "thang": 1}


def tinh(du_lieu):
    dong, tong, chua_tinh = [], 0.0, []
    for v in du_lieu.get("viec", []):
        ts = str(v.get("tan_suat", "")).strip().lower()
        phut = float(v.get("phut") or 0)
        so_lan = float(v.get("so_lan") or 1)
        if ts == "phat_sinh":
            n = v.get("so_lan_thang")
            if n is None:
                chua_tinh.append(v.get("ma"))
                dong.append({**v, "lan_thang": None, "gio_thang": None})
                continue
            n = float(n)
        elif ts in N_KY:
            n = N_KY[ts] * so_lan
        else:
            raise SystemExit(f"Tần suất không hợp lệ ở {v.get('ma')}: {ts!r} (dùng ngay|tuan|thang|phat_sinh)")
        gio = phut * n / 60.0
        tong += gio
        dong.append({**v, "lan_thang": n, "gio_thang": round(gio, 1)})
    co = []
    if tong > SUC_NGUOI:
        co.append("VUOT_SUC")
    nghi_van = []
    for d in dong:
        g = d.get("gio_thang")
        if g is None:
            continue
        gio_ngay = (float(d.get("phut") or 0) * float(d.get("so_lan") or 1) / 60.0) if d.get("tan_suat") == "ngay" else 0
        if gio_ngay >= 4 or (tong and g / tong > 0.5):
            nghi_van.append(d.get("ma"))
    if nghi_van:
        co.append("NGHI_VAN")
    return {
        "dong": dong,
        "tong_gio_thang": round(tong, 1),
        "phan_tram_suc_nguoi": round(tong / SUC_NGUOI * 100, 1),
        "co": co,
        "nghi_van": nghi_van,
        "chua_tinh_phat_sinh": chua_tinh,
    }


def bang(kq):
    l = ["| Mã | Việc | Tần suất | Phút/lần | Lần/tháng | Giờ/tháng |", "|---|---|---|---|---|---|"]
    for d in kq["dong"]:
        g = "chưa biết" if d["gio_thang"] is None else f"{d['gio_thang']:.1f}"
        n = "chưa biết" if d["lan_thang"] is None else f"{d['lan_thang']:g}"
        l.append(f"| {d.get('ma')} | {d.get('ten')} | {d.get('tan_suat')} | {d.get('phut')} | {n} | {g} |")
    l.append(f"\nTổng: {kq['tong_gio_thang']:.1f} giờ/tháng = {kq['phan_tram_suc_nguoi']:.1f}% sức một người (176 giờ).")
    if "VUOT_SUC" in kq["co"]:
        l.append("⚠ VƯỢT SỨC: hỏi xác nhận đúng 1 câu trước khi chấm.")
    if kq["nghi_van"]:
        l.append("⚠ NGHI VẤN: " + ", ".join(kq["nghi_van"]) + " — hỏi lại phút/lần hoặc tần suất.")
    return "\n".join(l)


if __name__ == "__main__":
    src = open(sys.argv[1], encoding="utf-8") if len(sys.argv) > 1 else sys.stdin
    kq = tinh(json.load(src))
    print(json.dumps(kq, ensure_ascii=False, indent=1))
    print()
    print(bang(kq))
