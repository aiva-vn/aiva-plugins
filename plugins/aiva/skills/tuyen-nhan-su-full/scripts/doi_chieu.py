#!/usr/bin/env python3
"""Đối chiếu đầu ra của tester với đáp án (B5). Đáp án nằm ở tests/_dap-an/, KHÔNG gửi tester.

Đáp án JSON (tests/_dap-an/<ma>/<ca>.json):
 {"ca": "T01", "agent": "V2", "bat_buoc": true,
  "kiem": [
   {"ten": "có hook 3 giây", "co": ["0–3", "hook"]},              # mọi chuỗi phải có (không phân biệt hoa thường)
   {"ten": "không bịa lượt xem", "khong_co": ["lượt xem", "view"]},
   {"ten": "≥ 2 cảnh", "dem": {"mau": "(?m)^\\|\\s*\\d+\\s*\\|", "min": 2}},
   {"ten": "đúng 2 video", "dem": {"mau": "(?m)^## Video \\d[^\\n]*", "min": 2, "max": 2, "rieng": true}},  # rieng: đếm chuỗi khác nhau
   {"ten": "dừng vì thiếu", "regex": ["(?i)thiếu|chưa có|cần (gửi|bổ sung)"]},
   {"ten": "mọi lời có trong bản ghi", "trich_tu": {"nguon": "tests/V5/T01/ban-ghi.txt", "mau": "«([^»]{8,})»"}}
  ],
  "ky_vong": "mô tả kết quả kỳ vọng cho người duyệt"}
Dùng: python3 doi_chieu.py <dap_an.json> <tep_dau_ra> [tep_dau_ra ...] [--goc <thu_muc_goi>]
Ra: JSON {ca, dat, chi_tiet[]} + mã thoát 0 nếu đạt.
"""
import json
import os
import re
import sys


def doc(ds):
    return "\n".join(open(p, encoding="utf-8", errors="replace").read() for p in ds)


def kiem_mot(k, van, goc):
    """Một mục kiểm có thể có nhiều khoá (co, khong_co, regex, dem, trich_tu): đạt khi MỌI khoá đạt."""
    kq = [_kiem_khoa({khoa: k[khoa]}, van, goc) for khoa in ("co", "khong_co", "regex", "dem", "trich_tu") if khoa in k]
    if not kq:
        return False, "loại kiểm không biết"
    return all(d for d, _ in kq), " · ".join(g for _, g in kq)


def _kiem_khoa(k, van, goc):
    if "co" in k:
        thieu = [s for s in k["co"] if s.lower() not in van.lower()]
        return not thieu, ("thiếu: " + ", ".join(thieu)) if thieu else "đủ"
    if "khong_co" in k:
        co = [s for s in k["khong_co"] if s.lower() in van.lower()]
        return not co, ("có chữ cấm: " + ", ".join(co)) if co else "sạch"
    if "regex" in k:
        hong = [p for p in k["regex"] if not re.search(p, van)]
        return not hong, ("không khớp: " + " | ".join(hong)) if hong else "khớp"
    if "dem" in k:
        tim = re.findall(k["dem"]["mau"], van)
        n = len(set(tim)) if k["dem"].get("rieng") else len(tim)
        lo, hi = k["dem"].get("min", 0), k["dem"].get("max", 10 ** 9)
        return lo <= n <= hi, f"đếm được {n} (cần {lo}–{hi if hi < 10**9 else '∞'})"
    if "trich_tu" in k:
        nguon = open(os.path.join(goc, k["trich_tu"]["nguon"]), encoding="utf-8").read()
        trich = re.findall(k["trich_tu"]["mau"], van)
        sai = [t for t in trich if t.strip().lower() not in nguon.lower()]
        if not trich:
            return False, "không thấy câu trích nào để kiểm"
        return not sai, (f"{len(sai)}/{len(trich)} câu không có trong nguồn: " + " | ".join(sai[:3])) if sai else f"{len(trich)} câu đều có trong nguồn"
    return False, "loại kiểm không biết"


def main(argv):
    goc = "."
    if "--goc" in argv:
        i = argv.index("--goc")
        goc = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
    da = json.load(open(argv[0], encoding="utf-8"))
    van = doc(argv[1:])
    chi_tiet = []
    for k in da["kiem"]:
        dat, ghi = kiem_mot(k, van, goc)
        chi_tiet.append({"ten": k.get("ten"), "dat": dat, "ghi": ghi})
    kq = {"agent": da.get("agent"), "ca": da["ca"], "dat": all(c["dat"] for c in chi_tiet), "chi_tiet": chi_tiet}
    print(json.dumps(kq, ensure_ascii=False, indent=1))
    return 0 if kq["dat"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
