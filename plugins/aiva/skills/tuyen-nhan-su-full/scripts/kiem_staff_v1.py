#!/usr/bin/env python3
"""ADR-051 · Bộ kiểm mẫu bản khai `aiva.staff.v1` trọn một Nhân sự (luồng L19 · SP-130).

Bản mẫu chạy được để Duy nâng thành `scripts/kiem-staff.py` (130-D1). Kiểm 8 luật ADR-051 §2.3;
phần cần kho thật (gói có trên Chợ, Flow qua `kiem-flow.py`, mẫu Bảng có cờ một bản) ghi «CẦN KHO».

Chạy: python3 -I docs/ke-hoach/l19/kiem-staff-mau.py docs/ke-hoach/l19/vi-du/*.staff.json
Thoát 1 khi có lỗi.
"""
from __future__ import annotations

import json
import re
import sys

KEBAB = re.compile(r"^[a-z][a-z0-9]*(-[a-z0-9]+)*$")
SLUG = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
KIEU_XEM = {"theo_agent", "moi_nhat", "can_chu", "theo_viec", "ban_bien_tap"}


def kiem(path: str) -> list[str]:
    loi: list[str] = []
    try:
        d = json.load(open(path, encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        return [f"không đọc được JSON: {e}"]
    if d.get("schema") != "aiva.staff.v1":
        loi.append("schema phải là aiva.staff.v1")
    for k in ("key", "ho_so", "agents", "quy_trinh", "bang", "ket_qua", "cho"):
        if k not in d:
            loi.append(f"thiếu trường {k}")
    if loi:
        return loi
    # luật 7 · key tiếng Anh kebab-case
    if not KEBAB.match(d["key"]) or len(d["key"]) > 40:
        loi.append(f"key «{d['key']}» phải là tiếng Anh kebab-case ≤ 40")
    hs = d["ho_so"]
    for k in ("ten", "vai"):
        if not (1 <= len(hs.get(k, "")) <= (30 if k == "ten" else 80)):
            loi.append(f"ho_so.{k} sai độ dài")
    xh = hs.get("xung_ho") or {}
    if not xh.get("goi_chu") or not xh.get("tu_xung"):
        loi.append("ho_so.xung_ho cần goi_chu và tu_xung")
    # luật 1 · đúng một ★, đứng đầu; ma duy nhất; Agent thường có chang
    ag = d["agents"]
    dp = [i for i, a in enumerate(ag) if a.get("dieu_phoi")]
    if len(dp) != 1:
        loi.append(f"agents[] phải có đúng một dieu_phoi (★), đang có {len(dp)}")
    elif dp[0] != 0:
        loi.append("Agent ★ dieu_phoi phải đứng đầu agents[]")
    ma = [a.get("ma") for a in ag]
    if len(set(ma)) != len(ma):
        loi.append("agents[].ma bị trùng")
    slugs = [a.get("slug", "") for a in ag]
    if len(set(slugs)) != len(slugs):
        loi.append("agents[].slug bị trùng")
    for a in ag:
        if not SLUG.match(a.get("slug", "")):
            loi.append(f"slug Agent «{a.get('slug')}» sai dạng")
        if not a.get("dieu_phoi") and not a.get("chang"):
            loi.append(f"Agent {a.get('ma')} thiếu chang")
    # luật 3 · Flow: slug đúng dạng, không trùng slug Agent một việc (★ làm trọn được trùng, ADR-049)
    for f in d["quy_trinh"]:
        if not SLUG.match(f.get("slug", "")):
            loi.append(f"quy_trinh slug «{f.get('slug')}» sai dạng")
        if f.get("slug") in slugs and not any(a.get("dieu_phoi") and a["slug"] == f["slug"] for a in ag):
            loi.append(f"quy_trinh «{f['slug']}» trùng slug một Agent một việc")
        # luật 5 · mặc định không tự bật khi cài
        if f.get("bat_khi_cai") is True:
            loi.append(f"quy_trinh «{f['slug']}» bat_khi_cai=true: Nhân sự từ Chợ cài vào phải để lịch tắt (C-204)")
    # luật 4 · Bảng chỉ trỏ mẫu lõi
    for b in d["bang"]:
        if not SLUG.match(b.get("khoa", "")) or not SLUG.match(b.get("mau", "")):
            loi.append("bang[] cần khoa và mau dạng slug")
    # luật 5 · lịch
    for l in d.get("lich", []):
        if l.get("schema") != "aiva.schedule.v1":
            loi.append("lich[].schema phải là aiva.schedule.v1")
        if l.get("agent") not in slugs:
            loi.append(f"lich[] trỏ Agent «{l.get('agent')}» không có trong agents[]")
        if l.get("bat_khi_cai") is True:
            loi.append(f"lich[] Agent «{l.get('agent')}» bat_khi_cai=true: phải tắt khi cài")
    # luật 6 · kiểu xem thuộc sổ L24
    kx = d["ket_qua"].get("kieu_xem") or []
    if not kx:
        loi.append("ket_qua.kieu_xem trống")
    for v in kx:
        if v not in KIEU_XEM:
            loi.append(f"ket_qua.kieu_xem «{v}» chưa có trong sổ kiểu xem L24 (thêm một dòng sổ, không sửa KetQuaList)")
    fd = d.get("first_day")
    if fd:
        if fd.get("task") not in slugs:
            loi.append("first_day.task phải là một Agent trong agents[]")
        if not (1 <= int(fd.get("max_minutes", 0)) <= 10):
            loi.append("first_day.max_minutes 1–10")
    c = d["cho"]
    if "gia_thang" not in c and "gia_tron_doi" not in c:
        loi.append("cho cần gia_thang hoặc gia_tron_doi (số nguyên VND)")
    for k in ("gia_thang", "gia_tron_doi"):
        if k in c and (not isinstance(c[k], int) or c[k] < 0):
            loi.append(f"cho.{k} phải là số nguyên ≥ 0")
    return loi


def main(argv: list[str]) -> int:
    tep = [a for a in argv if not a.startswith("--")]
    if not tep:
        print(__doc__)
        return 2
    hong = 0
    for p in tep:
        loi = kiem(p)
        if loi:
            hong += 1
            print(f"TRƯỢT · {p}")
            for l in loi:
                print(f"  - {l}")
        else:
            print(f"ĐẠT · {p}")
    print("CẦN KHO (130-D1 làm): gói agents[] có trên Chợ/seed · Flow qua kiem-flow.py · mẫu Bảng có bang.mot_ban_moi_khong_gian")
    return 1 if hong else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
