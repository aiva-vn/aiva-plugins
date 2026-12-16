#!/usr/bin/env python3
"""Đối chiếu cả gói sau khi tester chạy (B5): mọi Agent × ca có đầu ra trong <ket_qua>/<mã>/<ca>.md.

Dùng: python3 doi_chieu_tat_ca.py <thu_muc_goi> <thu_muc_ket_qua> [--ca T01,T02,T03]
Ra: bảng markdown Agent × ca (Đạt / KHÔNG ĐẠT / Chưa chạy) + ket_qua/doi-chieu.json (chi tiết từng phép kiểm).
Tệp kết quả của ca gồm <ca>.md và mọi tệp cùng tiền tố (<ca>-*.srt, <ca>-*.txt…) trong thư mục của Agent.
"""
import glob
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main(goc, kq, cas):
    ns = json.load(open(os.path.join(goc, "nhan-su.json"), encoding="utf-8"))
    tong, bang = {}, ["| Agent | " + " | ".join(cas) + " |", "|---|" + "---|" * len(cas)]
    for a in ns["agents"] + ns.get("flows", []):
        dong = []
        for ca in cas:
            da = os.path.join(goc, "tests", "_dap-an", a["ma"], f"{ca}.json")
            tep = sorted(set(glob.glob(os.path.join(kq, a["ma"], f"{ca}.md")) + glob.glob(os.path.join(kq, a["ma"], f"{ca}-*"))))
            mo = []
            for t in tep:
                if os.path.isdir(t):
                    mo += sorted(glob.glob(os.path.join(t, "**", "*"), recursive=True))
                else:
                    mo.append(t)
            tep = [t for t in mo if os.path.isfile(t) and not t.endswith((".png", ".jpg"))]
            if not os.path.exists(da) or not tep:
                dong.append("Chưa chạy")
                tong[f"{a['ma']}/{ca}"] = None
                continue
            r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "doi_chieu.py"), da, *tep, "--goc", goc],
                               capture_output=True, text=True)
            try:
                ct = json.loads(r.stdout)
            except json.JSONDecodeError:
                ct = {"dat": False, "loi": r.stderr[-400:]}
            tong[f"{a['ma']}/{ca}"] = ct
            hong = [c["ten"] for c in ct.get("chi_tiet", []) if not c["dat"]]
            dong.append("Đạt" if ct.get("dat") else "KHÔNG ĐẠT: " + "; ".join(hong or [ct.get("loi", "?")]))
        bang.append(f"| {a['ma']} · {a['ten']} | " + " | ".join(dong) + " |")
    json.dump(tong, open(os.path.join(kq, "doi-chieu.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("\n".join(bang))
    return 0 if all(v and v.get("dat") for v in tong.values()) else 1


if __name__ == "__main__":
    a = sys.argv[1:]
    cas = ["T01", "T02", "T03"]
    if "--ca" in a:
        i = a.index("--ca")
        cas = a[i + 1].split(",")
        a = a[:i] + a[i + 2:]
    sys.exit(main(a[0], a[1], cas))
