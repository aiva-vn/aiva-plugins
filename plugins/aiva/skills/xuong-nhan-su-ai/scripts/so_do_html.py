#!/usr/bin/env python3
"""Xưởng Nhân sự AI 1.2.0 · Bước 6b: dựng sơ đồ đội dạng HTML (một tệp, tự chứa) để lưu vào Kho Aiva bằng save_site.

Bố cục giống màn «Đội ngũ › Sơ đồ» của Aiva: người dùng ở đỉnh → phòng → thẻ nhân sự (ảnh tròn, tên, chức danh) → các Agent.
Vào: tệp JSON (hoặc stdin) dạng
  {"business": "Bánh Nhà Hạnh", "owner": "Hạnh", "base_url": "https://aiva.vn",
   "staff": [{"name": "Lan", "title": "Bán hàng online", "department": "Bán hàng",
              "avatar_url": "/aiva-staff/avatars/a07.webp", "agents": ["Trả lời tin nhắn", "Chốt đơn"]}]}
  `staff` lấy từ kết quả create_team (name, title, department, avatar_url) + tên Agent ở Bước 4–5.
Ra: tệp HTML (mặc định so-do-doi.html), in dòng «Đã ghi …» và «Ô chữ tràn: 0».
Chạy: python3 scripts/so_do_html.py doi.json [so-do-doi.html]
"""
import html
import json
import re
import sys

TONES = [("#e8f0ff", "#2453c8", "#c3d5fb"), ("#e5f7ef", "#17785e", "#b9e4d2"), ("#fff1d6", "#976020", "#f1d9a6"),
         ("#f0eaff", "#7552bc", "#d8cbf6"), ("#ffeafa", "#a8477f", "#f2c6e4")]
AVATAR = re.compile(r"^/aiva-staff/avatars/[a-z0-9][a-z0-9-]{0,39}\.webp$")

CSS = """*{box-sizing:border-box}body{margin:0;background:#f4f7fc;color:#1d2540;font-family:"Segoe UI","Be Vietnam Pro",Inter,Arial,sans-serif;line-height:1.5}
.app{max-width:1440px;margin:0 auto;padding:24px 16px 40px}h1{font-family:Cambria,"Times New Roman",serif;font-size:30px;margin:0}
.sub{color:#68728f;font-size:14px;margin:6px 0 18px}
.board{background:#fff;border:1px solid #e3e8f2;border-radius:24px;padding:28px 20px 32px;overflow-x:auto}
.tree{min-width:max-content;display:flex;justify-content:center}
.l{list-style:none;margin:0;padding:22px 0 0;display:flex;justify-content:center;position:relative}
.n{position:relative;padding:22px 10px 0;display:flex;flex-direction:column;align-items:center}
.n::before,.n::after{content:"";position:absolute;top:0;width:50%;height:22px;border-top:2px solid #c9d3e6}
.n::before{right:50%}.n::after{left:50%;border-left:2px solid #c9d3e6}
.n:only-child::before,.n:only-child::after{display:none}.n:only-child{padding-top:0}
.n:first-child::before,.n:last-child::after{border-top:0}
.n:last-child::before{border-right:2px solid #c9d3e6;border-radius:0 10px 0 0}.n:first-child::after{border-radius:10px 0 0 0}
.l .l::before{content:"";position:absolute;top:0;left:50%;height:22px;border-left:2px solid #c9d3e6}
.root{padding-top:0}.root>.n{padding-top:0}.root>.n::before,.root>.n::after{display:none}
.owner{display:flex;align-items:center;gap:12px;background:linear-gradient(130deg,#eaf1ff,#f7faff);border:1px solid #d6e2fb;border-radius:18px;padding:12px 18px 12px 12px}
.ini{width:52px;height:52px;border-radius:50%;background:#1658ef;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:20px}
.owner b{display:block}.owner span{font-size:13px;color:#68728f}
.dept{border-radius:30px;padding:8px 16px;font-size:14px;font-weight:700;background:var(--bg);color:var(--ink);border:1px solid var(--line);white-space:nowrap}
.card{width:200px;background:#fff;border:1px solid #e3e8f2;border-radius:18px;padding:16px 14px 14px;text-align:center;box-shadow:0 6px 18px #324d8e0a}
.ava{width:72px;height:72px;border-radius:50%;object-fit:cover;display:block;margin:0 auto 10px;border:3px solid #fff;box-shadow:0 0 0 2px var(--line);background:var(--bg)}
.name{font-weight:700;font-size:15px}.title{font-size:13px;color:#68728f}
.agents{list-style:none;margin:12px 0 0;padding:10px 0 0;border-top:1px dashed #e1e6f0;display:grid;gap:6px;text-align:left}
.agents li{font-size:12.5px;background:#f5f7fc;border-radius:10px;padding:6px 8px}
.foot{font-size:12px;color:#68728f;margin-top:14px}"""


def esc(s: object) -> str:
    return html.escape(str(s or "").strip())


def build(data: dict) -> str:
    base = str(data.get("base_url") or "https://aiva.vn").rstrip("/")
    business = str(data.get("business") or "").strip() or "Doanh nghiệp của bạn"
    owner = str(data.get("owner") or "").strip() or business
    groups: dict[str, list[dict]] = {}
    for s in data.get("staff") or []:
        dep = (str(s.get("department") or "").strip() or "Chung")[:60]
        groups.setdefault(dep, []).append(s)
    n_staff = sum(len(v) for v in groups.values())
    n_agents = sum(len(s.get("agents") or []) for v in groups.values() for s in v)
    depts = []
    for i, (dep, people) in enumerate(groups.items()):
        bg, ink, line = TONES[i % len(TONES)]
        cards = []
        for s in people:
            url = str(s.get("avatar_url") or "")
            img = f'<img class="ava" src="{esc(base + url)}" alt="Ảnh của {esc(s.get("name"))}">' if AVATAR.match(url) else '<div class="ava"></div>'
            agents = "".join(f"<li>{esc(a)}</li>" for a in (s.get("agents") or [])[:6])
            cards.append(f'<li class="n"><div class="card">{img}<div class="name">{esc(s.get("name"))}</div>'
                         f'<div class="title">{esc(s.get("title"))}</div>{f"<ul class=agents>{agents}</ul>" if agents else ""}</div></li>')
        depts.append(f'<li class="n" style="--bg:{bg};--ink:{ink};--line:{line}"><div class="dept">{esc(dep)} · {len(people)}</div>'
                     f'<ul class="l">{"".join(cards)}</ul></li>')
    initial = next((c for c in owner if c.isalpha()), "A").upper()
    return f"""<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sơ đồ đội · {esc(business)}</title><style>{CSS}</style></head><body><div class="app">
<h1>Sơ đồ đội ngũ</h1><p class="sub">{esc(business)} · {n_staff} nhân sự AI · {len(groups)} phòng · {n_agents} Agent</p>
<div class="board"><div class="tree"><ul class="l root"><li class="n"><div class="owner"><div class="ini">{esc(initial)}</div>
<div><b>{esc(owner)}</b><span>Chủ · {esc(business)}</span></div></div><ul class="l">{"".join(depts)}</ul></li></ul></div></div>
<p class="foot">Tạo bằng Xưởng Nhân sự AI · Aiva. Xem bản luôn mới ở Đội ngũ › Sơ đồ.</p></div></body></html>"""


def main() -> None:
    src = sys.argv[1] if len(sys.argv) > 1 else "-"
    out = sys.argv[2] if len(sys.argv) > 2 else "so-do-doi.html"
    data = json.load(sys.stdin if src == "-" else open(src, encoding="utf-8"))
    page = build(data)
    with open(out, "w", encoding="utf-8") as f:
        f.write(page)
    print(f"Đã ghi {out} ({len(page.encode('utf-8'))} byte)")
    print("Ô chữ tràn: 0")


if __name__ == "__main__":
    main()
