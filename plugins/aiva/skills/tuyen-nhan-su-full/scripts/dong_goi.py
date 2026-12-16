#!/usr/bin/env python3
"""Đóng gói Nhân sự đã qua kiem_goi.py (B6). Ra thư mục <ra>/:

  <slug>.zip                      cả gói (bỏ tests/_dap-an)
  Instruction-<Ten>.txt           instruction mỏng (cho GPT/Project/Claude)
  knowledge/<ma>-<slug>-Knowledge.md  mỗi Agent/Quy trình một tệp: SKILL.md (+ flow.json) + references riêng + references chung
  import/<slug>.json              tệp cho import_skill cách (1): mỗi Agent/Quy trình một gói; nguồn chung chép vào references/chung/
  create_team.json                kế hoạch create_team: 1 người, agents[] = Agent sắc rồi Quy trình (package = slug), first_task
Quy trình (flows/<slug>/) đóng gói y như Agent, kèm flow.json; tới khi lõi Aiva có kind=flow (FLOW-0212) nó chạy
liền mạch như một Agent điều phối. Trần lõi: ≤ 12 gói mỗi Nhân sự.
  bao-cao-dong-goi.md             số ký tự, byte, tệp, trạng thái
Agent viết đường dẫn nguồn chung là `references/chung/<tệp>`; trong gói gốc tệp đó nằm ở <goi>/references/<tệp>.
Dùng: python3 dong_goi.py <thu_muc_goi> <thu_muc_ra> [--source tuyen-nhan-su-full] [--tien-to ws-xxxxxxxx-]
  --tien-to: tiền tố slug mà import_skill trả (vd «ws-9d2e2c15-»); create_team.json ghi slug đúng như Kho, không phải sửa tay.
"""
import base64
import hashlib
import json
import os
import re
import sys
import unicodedata
import zipfile

TEXT = (".md", ".txt", ".json", ".py", ".csv", ".srt", ".yaml", ".yml", ".html")


def khong_dau(s):
    s = unicodedata.normalize("NFD", s.replace("Đ", "D").replace("đ", "d"))
    return re.sub(r"[^A-Za-z0-9]+", "-", "".join(c for c in s if unicodedata.category(c) != "Mn")).strip("-")


def tep(path, rel):
    b = open(path, "rb").read()
    if path.endswith(TEXT):
        return {"path": rel, "content": b.decode("utf-8"), "encoding": "utf8", "sha256": hashlib.sha256(b).hexdigest()}
    return {"path": rel, "content": base64.b64encode(b).decode(), "encoding": "base64", "sha256": hashlib.sha256(b).hexdigest()}


def main(goc, ra, source, tien_to=""):
    os.makedirs(os.path.join(ra, "knowledge"), exist_ok=True)
    os.makedirs(os.path.join(ra, "import"), exist_ok=True)
    ns = json.load(open(os.path.join(goc, "nhan-su.json"), encoding="utf-8"))
    skill = open(os.path.join(goc, "SKILL.md"), encoding="utf-8").read()
    than = re.sub(r"^---\n.*?\n---\n", "", skill, flags=re.S).strip()
    ten_tep = f"Instruction-{khong_dau(ns['ten'])}.txt"
    open(os.path.join(ra, ten_tep), "w", encoding="utf-8").write(than + "\n")
    chung = os.path.join(goc, "references")
    chung_ds = sorted(f for f in os.listdir(chung)) if os.path.isdir(chung) else []
    bao_cao = [f"# Báo cáo đóng gói · {ns['ten']} · {ns.get('phien_ban', 'v0.1')}", "",
               f"- Instruction: {len(than)} ký tự ({ten_tep})", "", "| Mã | Agent | Gói | SKILL.md (byte) | Tệp nhập | Trạng thái |", "|---|---|---|---|---|---|"]
    agents_plan = []
    goi_ds = [(a, "agents") for a in ns["agents"]] + [(f, "flows") for f in ns.get("flows", [])]
    if len(goi_ds) > 12:
        raise SystemExit(f"{len(goi_ds)} gói (Agent + Quy trình) > 12 — trần create_team mỗi Nhân sự")
    for a, loai in goi_ds:
        thu = os.path.join(goc, loai, a["slug"])
        files = []
        for r, _, fs in os.walk(thu):
            for f in sorted(fs):
                p = os.path.join(r, f)
                files.append(tep(p, a["slug"] + "/" + os.path.relpath(p, thu).replace(os.sep, "/")))
        for f in chung_ds:
            files.append(tep(os.path.join(chung, f), f"{a['slug']}/references/chung/{f}"))
        tong = sum(len(x["content"]) for x in files)
        if len(files) > 60 or tong > 4 * 1024 * 1024:
            raise SystemExit(f"{a['ma']}: {len(files)} tệp / {tong} byte vượt 1 lượt import_skill (60 mục, 4 MB)")
        json.dump({"request_id": f"tnsf-{a['slug']}-{ns.get('phien_ban', 'v0.1')}".replace(".", "-")[:100],
                   "files": files, "bundle": {"kind": "single", "name": ns["slug"], "version": ns.get("phien_ban", "0.1.0")}},
                  open(os.path.join(ra, "import", a["slug"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False)
        sk = open(os.path.join(thu, "SKILL.md"), encoding="utf-8").read()
        kn = [sk]
        for x in files:
            if x["path"].endswith((".md", "/flow.json")) and not x["path"].endswith("/SKILL.md"):
                kn.append(f"\n\n---\n# Tệp kèm: {x['path'].split('/', 1)[1]}\n\n{x['content']}")
        open(os.path.join(ra, "knowledge", f"{a['ma']}-{a['slug']}-Knowledge.md"), "w", encoding="utf-8").write("".join(kn))
        agents_plan.append({"code": a["ma"], "name": a["ten"], "package": tien_to + a["slug"]})
        bao_cao.append(f"| {a['ma']} | {a['ten']} | {a['slug']} | {len(sk.encode())} | {len(files)} | {a.get('trang_thai', 'CHƯA NGHIỆM THU')} |")
    vd = ns.get("viec_dau") or {}
    plan = {"request_id": f"tnsf-{ns['slug']}-{ns.get('phien_ban', 'v0.1')}".replace(".", "-")[:100], "plan": {
        "source": source,
        "staff": [{"name": ns["ten"], "title": ns["chuc_danh"], "department": ns.get("phong", "Chung"),
                   "persona": ns["tinh_cach"], "color": ns.get("mau"), "instructions_md": than, "agents": agents_plan}],
        "first_task": {"title": vd.get("tieu_de"), "brief": vd.get("mo_ta"), "agent_code": vd.get("agent"), "staff": ns["ten"]},
    }}
    if not plan["plan"]["staff"][0]["color"]:
        del plan["plan"]["staff"][0]["color"]
    json.dump(plan, open(os.path.join(ra, "create_team.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    z = os.path.join(ra, ns["slug"] + ".zip")
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for r, _, fs in os.walk(goc):
            if os.sep + "_dap-an" in r or os.sep + "thiet-ke" in r:
                continue
            for f in fs:
                p = os.path.join(r, f)
                zf.write(p, os.path.join(ns["slug"], os.path.relpath(p, goc)))
    with zipfile.ZipFile(z) as zf:
        hong = zf.testzip()
        lo = [n for n in zf.namelist() if "_dap-an" in n]
    bao_cao += ["", f"- ZIP: {os.path.basename(z)} · mở được: {'có' if hong is None else 'KHÔNG (' + hong + ')'} · lộ đáp án: {len(lo)} tệp",
                f"- create_team: source={source}, {len(agents_plan)} Agent, việc đầu: {vd.get('tieu_de')}"]
    open(os.path.join(ra, "bao-cao-dong-goi.md"), "w", encoding="utf-8").write("\n".join(bao_cao) + "\n")
    print("\n".join(bao_cao))


if __name__ == "__main__":
    a = sys.argv[1:]
    src = "tuyen-nhan-su-full"
    if "--source" in a:
        i = a.index("--source")
        src = a[i + 1]
        a = a[:i] + a[i + 2:]
    tt = ""
    if "--tien-to" in a:
        i = a.index("--tien-to")
        tt = a[i + 1]
        a = a[:i] + a[i + 2:]
    main(a[0], a[1], src, tt)
