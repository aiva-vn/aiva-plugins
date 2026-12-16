#!/usr/bin/env python3
"""Điểm hiệu quả Agent (K2 B) — MỘT bảng số duy nhất cho cả phiên.

Đầu vào JSON:
 {"agent": [{"ma": "A01", "ten": "...", "loai": "sac|flow",
             "viec": [{"ma": "V01", "M": 60, "P": 5, "A": 3, "Q": 10, "N": 22, "nguon": "Câu 2"}],
             "G": 5, "D": 4, "R": 4, "chon": true, "ly_do": "..."}]}
 - M/P/A/Q phút mỗi lần; N lần/tháng. Thiếu P/A/Q → [CHƯA ĐỦ DỮ LIỆU], T=1.
 - Một việc của người dùng chia cho nhiều Agent: ghi cùng mã V ở mỗi Agent kèm "ty_le" (0–1), tổng ≤ 1;
   script tự nhân M theo ty_le (không chia phút bằng tay). Trùng mã không có ty_le → báo lỗi đếm hai lần.
 - T (tiết kiệm) = bậc cao hơn giữa (a) giờ ròng tuyệt đối K2 B và (b) tỷ trọng trong tổng giờ thủ công của vai
   (< 5% = 1 · 5–10% = 2 · 10–20% = 3 · 20–35% = 4 · ≥ 35% = 5) — bản Full chỉ có MỘT vai nên vai nhỏ không bị chấm «đừng làm».
 - Quy trình («flow»; bản cũ «tron») không có giờ riêng (gọi Agent lẻ) → không cộng giờ, chỉ xếp sau.
Ra: bang-so.json + bảng markdown. Không có cột tiền (luật chặn: không quy giờ ra tiền).
Dùng: python3 diem_hieu_qua.py agent.json [thu_muc_ra]
"""
import json
import os
import sys


def bac_t(gio):
    if gio is None or gio < 1:
        return 1
    if gio < 3:
        return 2
    if gio < 6:
        return 3
    if gio < 10:
        return 4
    return 5


def xep_loai(d):
    return "⭐ LÀM NGAY" if d >= 75 else ("▲ TUẦN SAU" if d >= 60 else "○ ĐỂ SAU")


def bac_ty_trong(p):
    return 1 if p < 5 else 2 if p < 10 else 3 if p < 20 else 4 if p < 35 else 5


def tinh(du_lieu):
    da_thay, kq, loi = {}, [], []
    tong_tay = 0.0
    for a in du_lieu["agent"]:
        for v in a.get("viec", []):
            tong_tay += float(v["M"]) * float(v.get("ty_le", 1)) * float(v["N"]) / 60
    ty_le_v = {}
    for a in du_lieu["agent"]:
        thu_cong = ai = rong = 0.0
        thieu = False
        for v in a.get("viec", []):
            if v["ma"] in da_thay and "ty_le" not in v:
                loi.append(f"{v['ma']} đếm hai lần ({da_thay[v['ma']]} và {a['ma']}) — thêm ty_le nếu cố ý chia")
            da_thay[v["ma"]] = a["ma"]
            ty_le_v[v["ma"]] = ty_le_v.get(v["ma"], 0) + float(v.get("ty_le", 1))
            M, N = float(v["M"]) * float(v.get("ty_le", 1)), float(v["N"])
            if any(v.get(k) is None for k in ("P", "A", "Q")):
                thieu = True
                thu_cong += M * N / 60
                continue
            P, A, Q = float(v["P"]), float(v["A"]), float(v["Q"])
            thu_cong += M * N / 60
            ai += (P + A + Q) * N / 60
            rong += (M - P - A - Q) * N / 60
        tron = a.get("loai") in ("tron", "flow")
        gio_rong = None if (thieu or tron) else rong
        T = bac_t(gio_rong)
        if not tron and tong_tay:
            T = max(T, bac_ty_trong(thu_cong / tong_tay * 100))
        G, D, R = int(a.get("G", 1)), int(a.get("D", 3)), int(a.get("R", 3))
        diem = (T * 4 + G * 3 + D * 2 + R) * 2
        kq.append({
            "ma": a["ma"], "ten": a["ten"], "loai": a.get("loai", "sac"),
            "gio_thu_cong": round(thu_cong, 1), "gio_dung_ai": None if thieu else round(ai, 1),
            "gio_rong_du_kien": None if gio_rong is None else round(gio_rong, 1),
            "ghi_chu_gio": "[CHƯA ĐỦ DỮ LIỆU]" if thieu else ("Quy trình gọi Agent lẻ, không tính riêng" if tron else "dự kiến"),
            "T": T, "G": G, "D": D, "R": R, "diem": diem, "xep_loai": xep_loai(diem),
            "chon": bool(a.get("chon", True)), "ly_do": a.get("ly_do", ""),
        })
    for ma, t in ty_le_v.items():
        if t > 1.0001:
            loi.append(f"{ma}: tổng ty_le {t:.2f} > 1")
    sac = sorted([x for x in kq if x["loai"] not in ("tron", "flow")], key=lambda x: -x["diem"])
    tron = [x for x in kq if x["loai"] in ("tron", "flow")]
    so_chon = sum(1 for x in sac if x["chon"])
    if so_chon > 8:
        loi.append(f"Chọn {so_chon} Agent sắc > 8")
    if sac and all(x["chon"] for x in sac) and len(du_lieu.get("viec_loai", [])) == 0:
        loi.append("Không loại/gộp việc nào: phải có ít nhất 1 dòng viec_loai kèm lý do")
    tong = sum(x["gio_rong_du_kien"] or 0 for x in sac if x["chon"])
    return {"agent": sac + tron, "viec_loai": du_lieu.get("viec_loai", []),
            "tong_gio_rong_du_kien": round(tong, 1), "loi": loi}


def bang(kq):
    l = ["| Hạng | Mã | Agent | Giờ ròng dự kiến/tháng | T-G-D-R | Điểm | Xếp loại | Chọn |", "|---|---|---|---|---|---|---|---|"]
    for i, x in enumerate(kq["agent"], 1):
        g = x["gio_rong_du_kien"]
        g = x["ghi_chu_gio"] if g is None else f"{g:.1f}"
        l.append(f"| {i} | {x['ma']} | {x['ten']} | {g} | {x['T']}-{x['G']}-{x['D']}-{x['R']} | {x['diem']} | {x['xep_loai']} | {'✅' if x['chon'] else '—'} |")
    for v in kq["viec_loai"]:
        l.append(f"\n- Loại/gộp {v.get('ma')}: {v.get('ly_do')}")
    l.append(f"\nTổng giờ ròng dự kiến (Agent sắc đã chọn, không cộng trùng): {kq['tong_gio_rong_du_kien']:.1f} giờ/tháng.")
    if kq["loi"]:
        l.append("⚠ LỖI: " + " · ".join(kq["loi"]))
    return "\n".join(l)


if __name__ == "__main__":
    kq = tinh(json.load(open(sys.argv[1], encoding="utf-8")))
    ra = sys.argv[2] if len(sys.argv) > 2 else "."
    os.makedirs(ra, exist_ok=True)
    json.dump(kq, open(os.path.join(ra, "bang-so.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(bang(kq))
    sys.exit(1 if kq["loi"] else 0)
