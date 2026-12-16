#!/usr/bin/env python3
"""SP-126 · F0 · Máy kiểm khuôn aiva.flow.v1 (chín luật ở aiva-flow-v1.md §7). Chỉ thư viện chuẩn.

Dùng cho plugin trước khi lõi F1 có (kiem_goi của «Tuyển 1 Nhân sự AI · Full» gọi được), và là bản tham chiếu
để F1 chép sang src/core/flow/khuon.ts + aiva_private.flow_validate (mỗi luật một ca đạt + một ca hỏng).

  python3 -I docs/ke-hoach/sp126/kiem-flow.py <flow.json> [<flow.json> …]   # thoát 1 nếu có lỗi
  python3 -I docs/ke-hoach/sp126/kiem-flow.py --tu-kiem                   # 9 luật × ca đạt / ca hỏng
Có `jsonschema` thì kiểm thêm hình dạng theo aiva-flow-v1.schema.json; không có thì bỏ qua phần đó.
"""
from __future__ import annotations

import copy
import json
import re
import sys
from pathlib import Path

BT = re.compile(r"^\$(flow\.([a-z][a-z0-9_]*)|item(\.[a-z][a-z0-9_]*)?|([a-z][a-z0-9_]*)\.([a-z][a-z0-9_]*)(\[\])?)$")
CHEN = re.compile(r"\$flow\.([a-z][a-z0-9_]*)")
KHOA_SAN = {"ngay", "dong", "ket_qua", "tep"}
KICH_HOAT = {"tay": [], "lich": ["cron", "tz"], "trang_thai": ["bang", "cot", "gia_tri"], "ket_qua": ["agent", "trang_thai"], "tep": ["duoi"]}
BAN_GIAO = {"bang": ["bang"], "trang": [], "tep": [], "ket_qua": []}
TRAN = {"buoc_toi_da": 12, "lap_toi_da": 5, "phut_toi_da": 180}


def kiem(f: dict) -> list[str]:
    loi: list[str] = []
    buoc = f.get("buoc") or []
    gh = {**TRAN, **(f.get("gioi_han") or {})}
    phu = list(f.get("phu_thuoc") or [])
    khai = {d.get("khoa") for d in f.get("dau_vao") or []}

    # Luật 8 · trần
    for k, v in TRAN.items():
        if gh[k] > v:
            loi.append(f"L8 · gioi_han.{k} = {gh[k]} vượt trần {v}")
    if not 2 <= len(buoc) <= min(12, gh["buoc_toi_da"]):
        loi.append(f"L8 · có {len(buoc)} bước, cần 2–{min(12, gh['buoc_toi_da'])}")

    # Luật 1 · mã duy nhất, `sau` chỉ trỏ bước phía trên
    vi_tri: dict[str, int] = {}
    for i, b in enumerate(buoc):
        ma = b.get("ma")
        if ma in vi_tri:
            loi.append(f"L1 · mã bước «{ma}» trùng")
        vi_tri.setdefault(ma, i)
    cha: dict[str, list[str]] = {}
    for i, b in enumerate(buoc):
        ma = b.get("ma")
        sau = b.get("sau")
        if sau is None:
            sau = [buoc[i - 1]["ma"]] if i > 0 else []
        for s in sau:
            if s not in vi_tri:
                loi.append(f"L1 · {ma}.sau trỏ «{s}» không có")
            elif vi_tri[s] >= i:
                loi.append(f"L1 · {ma}.sau trỏ «{s}» khai phía dưới hoặc chính nó (vòng lặp)")
        cha[ma] = [s for s in sau if s in vi_tri and vi_tri[s] < i]

    def to_tien(ma: str) -> set[str]:
        thay, ngan = set(), list(cha.get(ma, []))
        while ngan:
            x = ngan.pop()
            if x not in thay:
                thay.add(x)
                ngan.extend(cha.get(x, []))
        return thay

    theo_ma = {b.get("ma"): b for b in buoc}

    def tra_cua(ma: str) -> set[str]:
        b = theo_ma[ma]
        if b.get("loai") == "duyet":
            return {"chon[]"} if b.get("chon_tu") else {"dong_y"}
        return set(b.get("tra") or [])

    def kiem_bt(bt, noi: str, ma_dung: str | None, co_lap: bool, cho: str | None) -> None:
        if not isinstance(bt, str) or not bt.startswith("$"):
            return
        m = BT.match(bt)
        if not m:
            loi.append(f"L3 · {noi}: biểu thức lạ «{bt}»")
            return
        if m.group(2):
            if m.group(2) not in khai | KHOA_SAN:
                loi.append(f"L3 · {noi}: «{bt}» chưa khai trong dau_vao")
            return
        if bt.startswith("$item"):
            if not co_lap:
                loi.append(f"L3 · {noi}: «$item» chỉ dùng trong bước có lap_theo")
            return
        nguon, truong, ds = m.group(4), m.group(5), bool(m.group(6))
        if nguon not in theo_ma:
            loi.append(f"L3 · {noi}: «{bt}» trỏ bước «{nguon}» không có")
            return
        if ma_dung is not None and nguon not in to_tien(ma_dung):
            loi.append(f"L4 · {noi}: «{bt}» đọc bước «{nguon}» không đứng trước trong chuỗi sau")
        tra = tra_cua(nguon)
        lap_nguon = bool(theo_ma[nguon].get("lap_theo"))
        if ds:
            ok = f"{truong}[]" in tra or (truong in tra and lap_nguon)
        else:
            if truong in tra and lap_nguon and cho != "tung_cai":
                loi.append(f"L4 · {noi}: bước «{nguon}» lặp, đọc «${nguon}.{truong}[]» (hoặc cho = tung_cai)")
                return
            ok = truong in tra
        if not ok:
            loi.append(f"L4 · {noi}: «{bt}» không có trong tra của «{nguon}» ({', '.join(sorted(tra)) or 'rỗng'})")

    dung: set[str] = set()
    for b in buoc:
        ma, loai = b.get("ma"), b.get("loai", "agent")
        co_lap = bool(b.get("lap_theo"))
        # Luật 2 · loại bước, agent trong phu_thuoc
        if loai not in ("agent", "duyet"):
            loi.append(f"L2 · {ma}: loai «{loai}» không nhận (agent · duyet)")
            continue
        if loai == "agent":
            ag = b.get("agent")
            if not ag:
                loi.append(f"L2 · {ma}: bước agent thiếu «agent»")
            elif ag not in phu:
                loi.append(f"L2 · {ma}: Agent «{ag}» không có trong phu_thuoc")
            dung.add(ag)
            if ag == f.get("slug"):
                loi.append(f"L2 · {ma}: Flow gọi chính nó")
            if not b.get("tra"):
                loi.append(f"L4 · {ma}: bước agent thiếu «tra»")
            for k, v in (b.get("nhan") or {}).items():
                kiem_bt(v, f"{ma}.nhan.{k}", ma, co_lap, b.get("cho"))
            # Luật 7 · bàn giao
            bg = b.get("ban_giao")
            if bg is not None:
                noi = bg.get("noi")
                if noi not in BAN_GIAO:
                    loi.append(f"L7 · {ma}: ban_giao.noi «{noi}» không nhận (bang · trang · tep · ket_qua)")
                else:
                    for t in BAN_GIAO[noi]:
                        if not bg.get(t):
                            loi.append(f"L7 · {ma}: ban_giao «{noi}» thiếu «{t}»")
            # Luật 5 · gửi ra ngoài cần cổng duyệt «dung» phía trên
            if b.get("gui_ra_ngoai"):
                cong = [x for x in to_tien(ma) if theo_ma[x].get("loai") == "duyet"]
                if not cong:
                    loi.append(f"L5 · {ma}: gửi ra ngoài mà không có bước duyệt đứng trước")
                elif not any(theo_ma[x].get("khi_het_han") == "dung" for x in cong):
                    loi.append(f"L5 · {ma}: cổng trước bước gửi ra ngoài phải khi_het_han = «dung»")
        else:
            if not b.get("hoi"):
                loi.append(f"L2 · {ma}: bước duyệt thiếu «hoi»")
            if b.get("chon_tu"):
                kiem_bt(b["chon_tu"], f"{ma}.chon_tu", ma, False, None)
                if not str(b["chon_tu"]).endswith("[]"):
                    loi.append(f"L3 · {ma}.chon_tu phải là danh sách (kết thúc bằng [])")
            if b.get("toi_da", 1) > gh["lap_toi_da"]:
                loi.append(f"L8 · {ma}.toi_da {b['toi_da']} > lap_toi_da {gh['lap_toi_da']}")
        if co_lap:
            kiem_bt(b["lap_theo"], f"{ma}.lap_theo", ma, False, None)
            if not str(b["lap_theo"]).endswith("[]"):
                loi.append(f"L3 · {ma}.lap_theo phải là danh sách (kết thúc bằng [])")
    for p in phu:
        if p not in dung:
            loi.append(f"L2 · phu_thuoc «{p}» không bước nào dùng")

    # Luật 6 · kích hoạt
    che_do = f.get("che_do") or []
    for k in f.get("kich_hoat") or []:
        l = k.get("loai")
        if l not in KICH_HOAT:
            loi.append(f"L6 · kích hoạt «{l}» không nhận ({' · '.join(KICH_HOAT)})")
            continue
        for t in KICH_HOAT[l]:
            if not k.get(t):
                loi.append(f"L6 · kích hoạt «{l}» thiếu «{t}»")
        if l == "lich" and k.get("cron") and len(str(k["cron"]).split()) != 5:
            loi.append("L6 · cron cần đúng 5 trường")
        if l != "tay" and "bang_chuyen" not in che_do:
            loi.append(f"L6 · Flow chỉ chạy liền mạch thì chỉ kích hoạt «tay» (đang có «{l}»)")
    if not f.get("kich_hoat"):
        loi.append("L6 · cần ít nhất một kích hoạt")

    # Luật 9 · đầu ra gom, chế độ
    if not che_do:
        loi.append("L9 · che_do rỗng")
    for g in (f.get("dau_ra") or {}).get("gom") or []:
        kiem_bt(g, "dau_ra.gom", None, False, None)
        mm = BT.match(g) if isinstance(g, str) else None
        if mm and mm.group(4) in theo_ma:
            nguon, truong = mm.group(4), mm.group(5)
            if f"{truong}[]" not in tra_cua(nguon) and truong not in tra_cua(nguon):
                loi.append(f"L9 · dau_ra.gom «{g}» không có trong tra")
    for k in CHEN.findall((f.get("dau_ra") or {}).get("tieu_de", "")):
        if k not in khai | KHOA_SAN:
            loi.append(f"L3 · dau_ra.tieu_de chèn «$flow.{k}» chưa khai")
    return sorted(set(loi))


def kiem_hinh(f: dict) -> list[str]:
    try:
        import jsonschema  # type: ignore
    except ImportError:
        return []
    goc = Path(__file__).parent
    tep = next((p for p in (goc / "aiva-flow-v1.schema.json", goc.parent / "references" / "aiva-flow-v1.schema.json") if p.exists()), None)
    if tep is None:  # gói đọc từ Aiva có thể thiếu tệp schema: bỏ qua kiểm hình dạng, 9 luật vẫn chạy
        return []
    sch = json.loads(tep.read_text(encoding="utf-8"))
    return [f"KHUÔN · {'/'.join(map(str, e.path)) or '(gốc)'}: {e.message}" for e in jsonschema.Draft202012Validator(sch).iter_errors(f)]


def tu_kiem() -> int:
    goc = json.loads((Path(__file__).parent / "vi-du" / "nsv-tuan-video.flow.json").read_text(encoding="utf-8"))

    def sua(fn):
        f = copy.deepcopy(goc)
        fn(f)
        return f

    def gui_ngoai(f, het="dung"):
        f["buoc"][1]["khi_het_han"] = het
        f["buoc"][2]["gui_ra_ngoai"] = True

    ca = [
        ("L1", "mã trùng", lambda f: f["buoc"][2].update(ma="b1")),
        ("L1", "sau trỏ bước phía dưới (vòng)", lambda f: f["buoc"][0].update(sau=["b3"])),
        ("L2", "Agent ngoài phu_thuoc", lambda f: f["buoc"][3].update(agent="nsv-la")),
        ("L3", "biểu thức lạ", lambda f: f["buoc"][0]["nhan"].update(chu_de="$flow.chu_de + 1")),
        ("L3", "$item ngoài bước lặp", lambda f: f["buoc"][3]["nhan"].update(x="$item")),
        ("L4", "trường lệch hợp đồng", lambda f: f["buoc"][3]["nhan"].update({"kich_ban[]": "$b2.kich_bang[]"})),
        ("L4", "đọc bước lặp không có []", lambda f: f["buoc"][3]["nhan"].update({"kich_ban[]": "$b2.kich_ban"})),
        ("L5", "gửi ngoài thiếu cổng", lambda f: f["buoc"][0].update(gui_ra_ngoai=True)),
        ("L5", "cổng trước gửi ngoài tự chọn khi hết hạn", lambda f: gui_ngoai(f, "chon_diem_cao_nhat")),
        ("L6", "kích hoạt lạ", lambda f: f["kich_hoat"].append({"loai": "hen"})),
        ("L6", "liền mạch mà có lịch", lambda f: f.update(che_do=["lien_mach"])),
        ("L7", "bàn giao bằng chữ", lambda f: f["buoc"][0].update(ban_giao={"noi": "chu"})),
        ("L8", "cổng chọn quá trần lặp", lambda f: f["buoc"][1].update(toi_da=9)),
        ("L9", "đầu ra gom trường không có", lambda f: f["dau_ra"]["gom"].append("$b3.video")),
    ]
    dat = [
        ("L5", "gửi ngoài sau cổng «dung»", lambda f: gui_ngoai(f, "dung")),
    ]
    hong = 0
    for p in sorted((Path(__file__).parent / "vi-du").glob("*.flow.json")):
        l = kiem(json.loads(p.read_text(encoding="utf-8")))
        print(f"{'ĐẠT ' if not l else 'HỎNG'} · ví dụ {p.name}" + ("" if not l else " → " + "; ".join(l)))
        hong += bool(l)
    for luat, ten, fn in dat:
        l = kiem(sua(fn))
        print(f"{'ĐẠT ' if not l else 'HỎNG'} · {luat} ca đạt: {ten}" + ("" if not l else " → " + "; ".join(l)))
        hong += bool(l)
    for luat, ten, fn in ca:
        l = kiem(sua(fn))
        trung = [x for x in l if x.startswith(luat)]
        print(f"{'ĐẠT ' if trung else 'HỎNG'} · {luat} ca hỏng: {ten}" + (f" → {trung[0]}" if trung else f" → máy không bắt ({l})"))
        hong += not trung
    print(f"\n{'ĐẠT' if not hong else 'TRƯỢT'} · tự kiểm aiva.flow.v1: {hong} ca sai")
    return 1 if hong else 0


def main(argv: list[str]) -> int:
    if "--tu-kiem" in argv:
        return tu_kiem()
    if not argv:
        print(__doc__)
        return 2
    xau = 0
    for p in argv:
        try:
            f = json.loads(Path(p).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as e:
            print(f"HỎNG · {p}: không đọc được JSON ({e})")
            xau += 1
            continue
        l = kiem_hinh(f) + kiem(f)
        if l:
            xau += 1
            print(f"HỎNG · {p}")
            print("\n".join(f"  - {x}" for x in l))
        else:
            print(f"ĐẠT · {p} · {f.get('slug')} · {len(f.get('buoc', []))} bước · {' + '.join(f.get('che_do', []))}")
    return 1 if xau else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
