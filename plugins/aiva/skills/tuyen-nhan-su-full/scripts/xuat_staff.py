#!/usr/bin/env python3
"""Xuất bản khai trọn Nhân sự `aiva.staff.v1` (ADR-051 · L19) từ nhan-su.json của gói, rồi kiểm.

Lõi chung L19: mọi Nhân sự (kể cả Nhân sự mới do plugin này tuyển) nộp đúng MỘT tệp
`<key>.staff.json`; 5 màn Nhân sự trên aiva.vn đọc tệp đó, không màn riêng theo nghề.
Kiểm = schema `aiva-staff-v1.schema.json` + 8 luật `kiem_staff_v1.py` (bản chép docs/ke-hoach/l19/).

nhan-su.json dùng thêm (tuỳ chọn): key (kebab tiếng Anh), xung_ho {goi_chu, tu_xung}, giong, dieu_phoi (slug ★),
agents[].chang, bang[] (khoa, mau, cot_them, cot_trang_thai), lich[], cho {gia_thang|gia_tron_doi, bo}.

Dùng: python3 xuat_staff.py <thu_muc_goi> [<thu_muc_ra>]   → ghi <ra>/<key>.staff.json, in ĐẠT/TRƯỢT, thoát 1 nếu trượt.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kiem_staff_v1  # noqa: E402


def dung(ns):
    flows = ns.get("flows", [])
    agents = [a for a in ns.get("agents", []) if a.get("loai", "sac") == "sac"]
    ma_dau = ns.get("viec_dau", {}).get("agent")
    a_dau = next((a for a in agents if a["ma"] == ma_dau), agents[0] if agents else None)
    # ★ = Quy trình điều phối; Nhân sự chưa có Quy trình thì Agent của việc đầu làm ★ (lõi staff đòi đúng một ★).
    sao = ns.get("dieu_phoi") or (flows[0]["slug"] if flows else (a_dau["slug"] if a_dau else None))
    ds = []
    if sao:
        f = next((x for x in flows if x["slug"] == sao), None) or next((a for a in ns.get("agents", []) if a["slug"] == sao), {})
        ds.append({"slug": sao, "ma": "★", "ten": f.get("ten", "Làm trọn")[:60], "dieu_phoi": True})
    for a in agents:
        if a["slug"] == sao:
            continue
        ds.append({"slug": a["slug"], "ma": a["ma"][:4], "ten": a["ten"][:60], "chang": a.get("chang", "Việc chính")[:40]})
    vd = ns.get("viec_dau", {})
    ma2slug = {a["ma"]: a["slug"] for a in ns.get("agents", [])}
    d = {
        "schema": "aiva.staff.v1",
        "key": ns.get("key") or ns["slug"],
        "ho_so": {"ten": ns["ten"][:30], "vai": ns.get("chuc_danh", "Nhân sự")[:80],
                  "cau_nghe": ns.get("tinh_cach", "")[:120],
                  "xung_ho": ns.get("xung_ho") or {"goi_chu": "bạn", "tu_xung": "em"},
                  "giong": ns.get("giong", "warm")},
        "agents": ds,
        "quy_trinh": [{"slug": f["slug"], "ten": f["ten"][:60], "bat_khi_cai": False} for f in flows],
        "bang": ns.get("bang", []),
        # Lịch của Agent vào bản khai Nhân sự; lịch của Quy trình nằm ở flow.json (kich_hoat «lich», lõi Flow), không khai lại ở đây.
        "lich": [dict(l, schema="aiva.schedule.v1", bat_khi_cai=False) for l in ns.get("lich", [])
                 if l.get("agent") in {x["slug"] for x in ds}],
        "ket_qua": {"kieu_xem": ["theo_agent", "moi_nhat", "can_chu"], "khuon_khai": "theo_agent"},
        "cho": ns.get("cho") or {"gia_thang": 0},
    }
    ma2slug.update({f["ma"]: f["slug"] for f in flows})
    slug_ds = {x["slug"] for x in ds}
    if ma2slug.get(vd.get("agent")) in slug_ds:
        # inputs = khoá việc đầu cần (viec_dau.inputs); không có thì để trống, không đoán «chu_de».
        d["first_day"] = {"inputs": list(vd.get("inputs", []))[:3], "task": ma2slug[vd["agent"]], "max_minutes": 10}
    return d


def kiem_hinh(d):
    try:
        import jsonschema  # type: ignore
    except ImportError:
        return []
    goc = os.path.dirname(os.path.abspath(__file__))
    tep = next((p for p in (os.path.join(goc, "aiva-staff-v1.schema.json"), os.path.join(goc, "..", "references", "aiva-staff-v1.schema.json")) if os.path.exists(p)), None)
    if tep is None:  # thiếu tệp schema: bỏ qua kiểm hình dạng, 8 luật vẫn chạy
        return []
    sch = json.load(open(tep, encoding="utf-8"))
    return [f"KHUÔN · {'/'.join(map(str, e.path)) or '(gốc)'}: {e.message}" for e in jsonschema.Draft202012Validator(sch).iter_errors(d)]


def main(goi, ra=None):
    ns = json.load(open(os.path.join(goi, "nhan-su.json"), encoding="utf-8"))
    d = dung(ns)
    ra = ra or goi
    os.makedirs(ra, exist_ok=True)
    p = os.path.join(ra, f"{d['key']}.staff.json")
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    loi = kiem_hinh(d) + kiem_staff_v1.kiem(p)
    print(json.dumps({"tep": p, "loi": loi, "dat": not loi}, ensure_ascii=False, indent=1))
    return 1 if loi else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:3]))
