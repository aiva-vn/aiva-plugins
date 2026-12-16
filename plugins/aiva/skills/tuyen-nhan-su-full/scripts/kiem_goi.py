#!/usr/bin/env python3
"""Máy chặn chất lượng gói Nhân sự (B4–B6). Lỗi → mã thoát 1, không được đóng gói/cài.

Kiểm:
 1. Instruction Nhân sự (SKILL.md gốc, bỏ frontmatter) 1.200–2.500 ký tự; không chép cách làm Agent.
 2. Số Agent sắc 3–8; Quy trình (flows trong nhan-su.json) 0–3, mỗi Quy trình qua kiem_flow.py (7 luật).
 3. Mỗi agents/<slug>/SKILL.md: frontmatter name/description hợp lệ; có «ĐIỀN VÀO ĐÂY»; DoD 3–7 ô «- [ ]»;
    ≤ 58.000 byte; không còn ngoặc chưa điền; metadata.aiva khai đủ lớp cho công cụ Cầu nhắc tới (ADR-038 rút gọn).
 4. Test: tests/<ma>/T01–T03 có giao-viec.md đã điền; tests/_dap-an/<ma>/T01–T03.json đã điền;
    không tệp nào trong tests/<ma>/ chứa chữ «ĐÁP ÁN» hay câu ky_vong.
 5. Luật chặn: không quy giờ ra tiền; không «vẽ logo»/«vẽ mặt Sếp»; Quy trình không chép lại cách làm Agent lẻ (≤ 12.000 byte).
 6. Mỗi flows/<slug>/: SKILL.md có ĐIỀN VÀO ĐÂY + DoD 3–7; tests/F*/T01–T03 + đáp án, T05 giao-viec.
Dùng: python3 kiem_goi.py <thu_muc_goi> [--ma V1,V2,V3]
  --ma: chỉ kiểm các Agent của lô (B4); instruction gốc và số Agent để lần kiểm cả gói. Không có --ma = kiểm cả gói (B6).
"""
import json
import os
import re
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kiem_flow  # noqa: E402

CHUA_DIEN = re.compile(r"\[(?:ĐIỀN|điền|Tên [^\]]*|TODO|\.\.\.|…)\]")
TIEN = re.compile(r"\d[\d.,]*\s*(?:k|đ|đồng|vnđ|vnd|triệu|tr)\s*/\s*(?:giờ|h)\b|quy (?:ra|đổi) (?:tiền|đồng)", re.I)
VE_CAM = re.compile(r"(?:tự\s+)?(?:vẽ|tạo|sinh)\s+(?:lại\s+)?(?:logo|mặt\s+(?:sếp|chủ))", re.I)
LOP = {  # công cụ → (đường khai, giá trị cần có)
    "add_database_row": ("outputs", "sheet"), "upsert_database_row": ("outputs", "sheet"),
    "create_page": ("outputs", "doc"), "save_site": ("outputs", "site"), "create_team": ("outputs", "team"),
    "finish_work": ("outputs", None), "save_result": ("outputs", None),
    "request_upload": ("files", None), "read_context": ("reads", None), "save_context": ("writes", None),
    "register_schedule": ("schedule", None),
}


def tach(md):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", md, re.S)
    if not m:
        return None, md
    return yaml.safe_load(m.group(1)), m.group(2)


PHU_DINH = re.compile(r"(?:không|cấm|chặn|đừng|tránh)\b", re.I)


def bi_phu_dinh(van, vi_tri, cua_so=40):
    dau = van.rfind("\n", 0, vi_tri) + 1
    return bool(PHU_DINH.search(van[max(dau, vi_tri - cua_so):vi_tri]))


def kiem_lop(fm, than, ten, loi):
    aiva = ((fm or {}).get("metadata") or {}).get("aiva") or {}
    core = aiva.get("core") or {}
    outputs = core.get("outputs") or []
    ctx = core.get("context") or {}
    for cc, (lop, gt) in LOP.items():
        if not any(not bi_phu_dinh(than, m.start()) for m in re.finditer(r"\b" + cc + r"\b", than)):
            continue
        if lop == "outputs" and (not outputs or (gt and gt not in outputs)):
            loi.append(f"{ten}: gọi {cc} nhưng core.outputs thiếu {gt or '(rỗng)'}")
        if lop == "files" and not (aiva.get("output") or {}).get("files"):
            loi.append(f"{ten}: gọi request_upload nhưng thiếu output.files")
        if lop in ("reads", "writes") and not ctx.get(lop):
            loi.append(f"{ten}: gọi {cc} nhưng thiếu core.context.{lop}")
        if lop == "schedule" and not aiva.get("schedule"):
            loi.append(f"{ten}: gọi register_schedule nhưng thiếu khối schedule")


def main(goc, chi_ma=None):
    loi, canh_bao = [], []
    ns = json.load(open(os.path.join(goc, "nhan-su.json"), encoding="utf-8"))
    if chi_ma is None:
        p0 = os.path.join(goc, "SKILL.md")
        if not os.path.exists(p0):
            loi.append("Thiếu SKILL.md gốc (instruction Nhân sự)")
        else:
            fm, than = tach(open(p0, encoding="utf-8").read())
            n = len(than.strip())
            if not 1200 <= n <= 2500:
                loi.append(f"Instruction Nhân sự {n} ký tự (cần 1.200–2.500)")
            if re.search(r"(?m)^#+\s*(QUY TRÌNH\s*$|TIÊU CHUẨN NGHIỆM THU)", than):
                loi.append("Instruction Nhân sự đang chép cách làm của Agent")
        sac = [a for a in ns["agents"] if a.get("loai", "sac") == "sac"]
        if not 3 <= len(sac) <= 8:
            loi.append(f"{len(sac)} Agent sắc (cần 3–8)")
        if any(a.get("loai") == "tron" for a in ns["agents"]):
            loi.append("Còn Agent loại ★ «tron» — từ v0.3 việc trọn chuỗi là Quy trình trong flows/")
        if len(ns.get("flows", [])) > 3:
            loi.append(f"{len(ns['flows'])} Quy trình (tối đa 3)")
    for a in ns["agents"]:
        if chi_ma is not None and a["ma"] not in chi_ma:
            continue
        p = os.path.join(goc, "agents", a["slug"], "SKILL.md")
        if not os.path.exists(p):
            loi.append(f"{a['ma']}: thiếu {p}")
            continue
        raw = open(p, encoding="utf-8").read()
        afm, athan = tach(raw)
        ten = f"{a['ma']} {a['slug']}"
        if not afm or afm.get("name") != a["slug"] or not afm.get("description"):
            loi.append(f"{ten}: frontmatter name phải = {a['slug']} và có description")
        elif not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", afm["name"]) or len(afm["name"]) > 64:
            loi.append(f"{ten}: name không hợp lệ")
        if len(raw.encode()) > 58000:
            loi.append(f"{ten}: {len(raw.encode())} byte > 58.000")
        if "ĐIỀN VÀO ĐÂY" not in athan:
            loi.append(f"{ten}: thiếu khu ĐIỀN VÀO ĐÂY")
        dod = re.search(r"(?m)^#+\s*TIÊU CHUẨN NGHIỆM THU.*?\n(.*?)(?:\n#|\Z)", athan, re.S)
        so = len(re.findall(r"(?m)^\s*- \[ \]", dod.group(1))) if dod else 0
        if not 3 <= so <= 7:
            loi.append(f"{ten}: DoD có {so} tiêu chí (cần 3–7)")
        if CHUA_DIEN.search(athan):
            loi.append(f"{ten}: còn chỗ chưa điền {CHUA_DIEN.search(athan).group(0)}")
        kiem_lop(afm, athan, ten, loi)
        gv5 = os.path.join(goc, "tests", a["ma"], "T05", "giao-viec.md")
        if not os.path.exists(gv5) or "[ĐIỀN" in open(gv5, encoding="utf-8").read():
            loi.append(f"{ten}: T05 (dữ liệu thật, chạy sau cài) chưa có/chưa điền giao-viec.md")
        for ca in ("T01", "T02", "T03", "T04", "T06"):
            gv = os.path.join(goc, "tests", a["ma"], ca, "giao-viec.md")
            da = os.path.join(goc, "tests", "_dap-an", a["ma"], f"{ca}.json")
            if not os.path.exists(gv) or "[ĐIỀN" in open(gv, encoding="utf-8").read():
                loi.append(f"{ten}: {ca} chưa có/chưa điền giao-viec.md")
            if not os.path.exists(da) or "[ĐIỀN" in open(da, encoding="utf-8").read():
                loi.append(f"{ten}: {ca} chưa có/chưa điền đáp án")
                continue
            kv = json.load(open(da, encoding="utf-8")).get("ky_vong", "")
            for r, _, fs in os.walk(os.path.join(goc, "tests", a["ma"])):
                for f in fs:
                    t = open(os.path.join(r, f), encoding="utf-8", errors="ignore").read()
                    if "ĐÁP ÁN" in t.upper() or (len(kv) > 30 and kv in t):
                        loi.append(f"{ten}: {os.path.join(r, f)} lộ đáp án cho tester")
    flows = [f for f in ns.get("flows", []) if chi_ma is None or f["ma"] in chi_ma]
    for f in flows:
        ten = f"{f['ma']} {f['slug']}"
        p = os.path.join(goc, "flows", f["slug"], "SKILL.md")
        if not os.path.exists(p):
            continue  # kiem_flow báo thiếu
        _, fthan = tach(open(p, encoding="utf-8").read())
        if "ĐIỀN VÀO ĐÂY" not in fthan:
            loi.append(f"{ten}: thiếu khu ĐIỀN VÀO ĐÂY")
        dod = re.search(r"(?m)^#+\s*TIÊU CHUẨN NGHIỆM THU.*?\n(.*?)(?:\n#|\Z)", fthan, re.S)
        so = len(re.findall(r"(?m)^\s*- \[ \]", dod.group(1))) if dod else 0
        if not 3 <= so <= 7:
            loi.append(f"{ten}: DoD có {so} tiêu chí (cần 3–7)")
        for ca in ("T01", "T02", "T03"):
            gv = os.path.join(goc, "tests", f["ma"], ca, "giao-viec.md")
            da = os.path.join(goc, "tests", "_dap-an", f["ma"], f"{ca}.json")
            if not os.path.exists(gv):
                loi.append(f"{ten}: {ca} chưa có giao-viec.md")
            if not os.path.exists(da):
                loi.append(f"{ten}: {ca} chưa có đáp án")
        if not os.path.exists(os.path.join(goc, "tests", f["ma"], "T05", "giao-viec.md")):
            loi.append(f"{ten}: T05 (dữ liệu thật, chạy sau cài) chưa có giao-viec.md")
    import contextlib
    import io
    if flows:
        with contextlib.redirect_stdout(io.StringIO()) as buf:
            kiem_flow.main(goc, [f["slug"] for f in flows])
        loi += ["Quy trình · " + x for x in json.loads(buf.getvalue())["loi"]]
    # Bản khai trọn Nhân sự aiva.staff.v1 (ADR-051 · L19) — dựng tạm vào /tmp để kiểm, không ghi vào gói
    import tempfile
    import xuat_staff
    with contextlib.redirect_stdout(io.StringIO()) as buf2:
        xuat_staff.main(goc, tempfile.mkdtemp(prefix="staff-"))
    loi += ["Bản khai Nhân sự · " + x for x in json.loads(buf2.getvalue())["loi"]]
    for r, _, fs in os.walk(goc):
        if "/tests/" in r + "/" or "/thiet-ke" in r + "/":
            continue
        for f in fs:
            if f.endswith((".md", ".json", ".txt")):
                t = open(os.path.join(r, f), encoding="utf-8", errors="ignore").read()
                for m in TIEN.finditer(t):
                    if not bi_phu_dinh(t, m.start()):
                        loi.append(f"{os.path.join(r, f)}: quy giờ ra tiền «{m.group(0)}»")
                for m in VE_CAM.finditer(t):
                    if not bi_phu_dinh(t, m.start()):
                        loi.append(f"{os.path.join(r, f)}: «{m.group(0)}» bị cấm")
    print(json.dumps({"loi": loi, "canh_bao": canh_bao, "dat": not loi}, ensure_ascii=False, indent=1))
    return 1 if loi else 0


if __name__ == "__main__":
    a = sys.argv[1:]
    ma = None
    if "--ma" in a:
        i = a.index("--ma")
        ma = set(a[i + 1].split(","))
        a = a[:i] + a[i + 2:]
    sys.exit(main(a[0], ma))
