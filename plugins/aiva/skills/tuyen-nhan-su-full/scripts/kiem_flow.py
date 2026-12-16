#!/usr/bin/env python3
"""Máy kiểm Quy trình (Flow) cho gói Nhân sự: 9 luật lõi aiva.flow.v1 (ADR-049 · SP-126, bản chép
`kiem_flow_v1.py` + `aiva-flow-v1.schema.json` từ docs/ke-hoach/sp126/) + luật hợp đồng với Agent của gói.

Gói có:
  agents/<slug>/SKILL.md   — frontmatter metadata.aiva.hop_dong = {nhan: [...], tra: [...], gui_ngoai?: bool}
  flows/<slug>/flow.json   — bản khai máy đọc
  flows/<slug>/SKILL.md    — bản điều phối chạy liền mạch (frontmatter metadata.aiva.kind = flow)

Luật riêng của gói (thêm vào 9 luật lõi):
 1. buoc[].ma duy nhất; `sau` chỉ trỏ bước đã khai; không vòng lặp (bước không có `sau` = sau bước liền trước).
 2. loai ∈ agent (mặc định) · duyet. Bước agent trỏ gói trong `phu_thuoc` và có trong agents/ (kind skill).
 3. Biểu thức: $flow.<khoá> · $<ma>.<trường> · $<ma>.<trường>[] · $item. Trị không bắt đầu bằng $ là hằng.
 4. Hợp đồng: khoá `nhan` của bước ∈ hop_dong.nhan của Agent; trường trỏ tới ∈ hop_dong.tra của bước nguồn
    (bước duyet: `chon[]` khi có chon_tu, `dong_y` khi không); bước nguồn phải là tổ tiên. $flow.x ∈ dau_vao hoặc khoá có sẵn.
 5. Agent có hop_dong.gui_ngoai = true phải có một bước duyet là tổ tiên.
 6. kich_hoat.loai ∈ tay · lich (cron, tz) · trang_thai (bang, cot, gia_tri) · ket_qua (agent, trang_thai) · tep (duoi[]). Chờ = cho_truoc.phut của bước.
 7. ban_giao.noi ∈ bang · trang · tep · ket_qua.
Thêm: số bước ≤ gioi_han.buoc_toi_da ≤ 12; lap_toi_da ≤ 5; che_do ⊂ {lien_mach, bang_chuyen}; SKILL.md ≤ 12.000 byte.
Dùng: python3 kiem_flow.py <thu_muc_goi> [slug ...]   → JSON {loi[], dat}
"""
import json
import os
import re
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kiem_flow_v1  # noqa: E402  bản chép máy kiểm lõi SP-126

BIEU_THUC = re.compile(r"^\$(?:flow\.([a-z0-9_]+)|([a-z0-9]+)\.([a-z0-9_]+)(\[\])?|item)$")
KICH_HOAT = {"tay": [], "lich": ["cron", "tz"], "trang_thai": ["bang", "cot", "gia_tri"],
             "ket_qua": ["agent", "trang_thai"], "tep": ["duoi"]}
NOI = {"bang", "trang", "tep", "ket_qua"}


def goc(t):
    return t[:-2] if t.endswith("[]") else t


def doc_fm(p):
    m = re.match(r"^---\n(.*?)\n---\n", open(p, encoding="utf-8").read(), re.S)
    return yaml.safe_load(m.group(1)) if m else {}


def hop_dong_agent(goi):
    hd = {}
    d = os.path.join(goi, "agents")
    for s in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        p = os.path.join(d, s, "SKILL.md")
        if os.path.exists(p):
            a = ((doc_fm(p).get("metadata") or {}).get("aiva") or {})
            hd[s] = a.get("hop_dong")
    return hd


def kiem_mot(goi, slug, hd):
    loi = []
    thu = os.path.join(goi, "flows", slug)
    try:
        f = json.load(open(os.path.join(thu, "flow.json"), encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        return [f"{slug}: flow.json không đọc được ({e})"]
    loi += [f"{slug}: LÕI {x}" for x in kiem_flow_v1.kiem(f) + kiem_flow_v1.kiem_hinh(f)]
    sk = os.path.join(thu, "SKILL.md")
    if not os.path.exists(sk):
        loi.append(f"{slug}: thiếu SKILL.md điều phối")
    else:
        fm = doc_fm(sk)
        if fm.get("name") != slug or ((fm.get("metadata") or {}).get("aiva") or {}).get("kind") != "flow":
            loi.append(f"{slug}: SKILL.md phải có name = {slug} và metadata.aiva.kind = flow")
        if os.path.getsize(sk) > 12000:
            loi.append(f"{slug}: SKILL.md {os.path.getsize(sk)} byte > 12.000 (đang chép cách làm Agent?)")
    if f.get("schema") != "aiva.flow.v1" or f.get("slug") != slug:
        loi.append(f"{slug}: schema phải aiva.flow.v1 và slug khớp thư mục")
    if not set(f.get("che_do", [])) <= {"lien_mach", "bang_chuyen"} or not f.get("che_do"):
        loi.append(f"{slug}: che_do phải ⊂ {{lien_mach, bang_chuyen}}")
    gh = f.get("gioi_han", {})
    if gh.get("buoc_toi_da", 12) > 12 or gh.get("lap_toi_da", 5) > 5:
        loi.append(f"{slug}: gioi_han vượt 12 bước / 5 lặp")
    for k in f.get("kich_hoat", []):
        if k.get("loai") not in KICH_HOAT:
            loi.append(f"{slug}: kich_hoat loai lạ {k.get('loai')}")
            continue
        thieu = [x for x in KICH_HOAT[k["loai"]] if x not in k]
        if thieu:
            loi.append(f"{slug}: kich_hoat {k['loai']} thiếu {thieu}")
    vao = {x["khoa"] for x in f.get("dau_vao", [])}
    phu = set(f.get("phu_thuoc", []))
    buoc = f.get("buoc", [])
    if len(buoc) > gh.get("buoc_toi_da", 12):
        loi.append(f"{slug}: {len(buoc)} bước > buoc_toi_da")
    ma = [b.get("ma") for b in buoc]
    if len(ma) != len(set(ma)):
        loi.append(f"{slug}: trùng mã bước")
    cha, tra, bmap = {}, {}, {}
    for i, b in enumerate(buoc):
        m = b.get("ma")
        bmap[m] = b
        sau = b.get("sau")
        if sau is None:
            sau = [ma[i - 1]] if i else []
        for s in sau:
            if s not in ma[:i]:
                loi.append(f"{slug}/{m}: sau = {s} không phải bước đã khai trước đó (luật 1)")
        cha[m] = sau
        loai = b.get("loai", "agent")
        if loai == "agent":
            ag = b.get("agent")
            if ag not in phu:
                loi.append(f"{slug}/{m}: Agent {ag} không có trong phu_thuoc (luật 2)")
            if ag not in hd:
                loi.append(f"{slug}/{m}: không thấy agents/{ag}/SKILL.md (luật 2)")
                tra[m] = set()
                continue
            if not hd[ag]:
                loi.append(f"{slug}/{m}: Agent {ag} chưa khai metadata.aiva.hop_dong (luật 4)")
                tra[m] = set()
                continue
            tra[m] = {goc(x) for x in hd[ag].get("tra", [])}
            nhan_ag = {goc(x) for x in hd[ag].get("nhan", [])}
            for k in (b.get("nhan") or {}):
                if goc(k) not in nhan_ag:
                    loi.append(f"{slug}/{m}: {ag} không nhận trường «{k}» (luật 4)")
            nb = b.get("ban_giao")
            if nb and nb.get("noi") not in NOI:
                loi.append(f"{slug}/{m}: ban_giao.noi lạ {nb.get('noi')} (luật 7)")
        elif loai == "duyet":
            tra[m] = {"chon"} if b.get("chon_tu") else {"dong_y"}
            tra[m] = {goc(x) for x in tra[m]}
            if not b.get("hoi"):
                loi.append(f"{slug}/{m}: bước duyet thiếu câu hỏi «hoi»")
        else:
            loi.append(f"{slug}/{m}: loai lạ {loai} (luật 2)")
            tra[m] = set()

    def to_tien(m, seen=None):
        seen = seen or set()
        for c in cha.get(m, []):
            if c not in seen:
                seen.add(c)
                to_tien(c, seen)
        return seen

    for m, b in bmap.items():
        anc = to_tien(m)
        bieu = list((b.get("nhan") or {}).values()) + [b.get("lap_theo"), b.get("chon_tu")]
        for v in bieu:
            if not isinstance(v, str) or not v.startswith("$"):
                continue
            mm = BIEU_THUC.match(v)
            if not mm:
                loi.append(f"{slug}/{m}: biểu thức lạ «{v}» (luật 3)")
                continue
            if mm.group(1) and mm.group(1) not in vao | {"ngay", "dong", "ket_qua", "tep"}:
                loi.append(f"{slug}/{m}: $flow.{mm.group(1)} không có trong dau_vao (luật 4)")
            if mm.group(2):
                nguon, truong = mm.group(2), mm.group(3)
                if nguon not in anc:
                    loi.append(f"{slug}/{m}: {v} trỏ bước {nguon} không phải tổ tiên (luật 4)")
                elif truong not in tra.get(nguon, set()):
                    loi.append(f"{slug}/{m}: {v} — bước {nguon} không trả «{truong}» (luật 4, hợp đồng)")
            if v == "$item" and not b.get("lap_theo"):
                loi.append(f"{slug}/{m}: dùng $item mà bước không có lap_theo (luật 3)")
        if b.get("loai", "agent") == "agent" and (hd.get(b.get("agent")) or {}).get("gui_ngoai"):
            if not any(bmap[a].get("loai") == "duyet" for a in anc if a in bmap):
                loi.append(f"{slug}/{m}: Agent gửi ra ngoài mà không có cổng duyệt đứng trước (luật 5)")
    for p in phu:
        if p not in hd:
            loi.append(f"{slug}: phu_thuoc {p} không có trong agents/")
    return loi


def main(goi, slugs):
    hd = hop_dong_agent(goi)
    fd = os.path.join(goi, "flows")
    slugs = slugs or (sorted(os.listdir(fd)) if os.path.isdir(fd) else [])
    loi = []
    for s in slugs:
        loi += kiem_mot(goi, s, hd)
    print(json.dumps({"flows": slugs, "loi": loi, "dat": not loi}, ensure_ascii=False, indent=1))
    return 1 if loi else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2:]))
