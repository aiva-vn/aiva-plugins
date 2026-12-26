#!/usr/bin/env python3
"""L33 S0-4 · ADR-056 §2 · Máy kiểm bậc đóng gói G0–G4, bản Python chung cho plugin hệ thống (chỉ thư viện chuẩn).

Ba bản chạy, một bộ ca, không bản thứ tư:
  TS  src/features/goi/bac.ts (S0-2)  =  SQL aiva_private.goi_bac (S0-3)  =  Python tệp này (S0-4)
  bộ ca chung docs/ke-hoach/luong/L33/ca-bac/*.json (bài kiểm scripts/test_kiem_bac.py chạy cả thư mục).
Tệp này CHÉP luật của bac.ts và các luật bac.ts gọi lại: lopThieu/congCuDuocNhac/dauRaTuCongCu/useBatBuoc + CAU_LOI (cau-loi.ts),
validateToolCoreUses (src/core/cong-cu/khai-loi.ts), checkOutputDecl + OUTPUT_FILE_TYPES (output-templates/contract.ts),
docKhuonKhai (khuon-khai.ts), docFrontmatter (phong-bi-nhap.ts). Sửa luật ở TS thì sửa tệp này trong cùng PR;
scripts/test_kiem_bac.py so các hằng với mã TS để chặn lệch.
Mã G3/G4 cần dữ liệu L27 (kết quả mẫu, phép thử, giá, Publisher…) chỉ bản SQL kiểm được: bản này dừng ở G2, `can_may_chu: true`.
Không gọi mạng, không đọc tệp nhị phân, không chạy mã trong gói.

Cách chạy (host nào cũng chạy được: Claude, ChatGPT, Codex, máy CEO):
  python3 -I kiem_bac.py <thu_muc|tep.zip|ca.json> [--dich G0..G4] [--json] [--manifest tep.json]
Mã thoát: 0 = đạt đích · 1 = còn thiếu · 2 = đầu vào hỏng.
"""
from __future__ import annotations

import json
import os
import re
import sys
import zipfile
import zlib

BAC = ("G0", "G1", "G2", "G3", "G4")


def so(b: str) -> int:
    return BAC.index(b)


# ───────────── Bảng mã thiếu (ADR-056 §2.3) · chép đúng MA_THIEU_BAC của bac.ts ─────────────
MA_THIEU_BAC = {
    "SKILL_MD_HONG": "G0",
    "TEP_RAC": "G0",
    "BI_MAT": "G0",
    "OUTPUTS_THIEU": "G1",
    "LOAI_TEP_LA": "G1",
    "THAM_CHIEU_NGOAI_GOI": "G1",
    "LOP_PHONG_BI_THIEU": "G2",
    "REQUIRES_THIEU": "G2",
    "PHU_THUOC_CHUA_KHAI": "G2",
    "CORE_USES_SAI": "G2",
    "DU_LIEU_RIENG": "G3",
    "GAN_CUNG_HOST": "G3",
    "MO_TA_KHONG_VI": "G3",
}
MA_TU_SUA = ("TEP_RAC",)

# Giới hạn đầu vào (ADR-056 §2.4): ≤ 25 MB, ≤ 200 tệp.
TOI_DA_BYTE = 25 * 1024 * 1024
TOI_DA_TEP = 200

# ───────────── Regex theo nghĩa JS ─────────────
# JS: \w, \b, \d chỉ ASCII; \s gồm khoảng trắng Unicode; `.` không khớp \n \r \u2028 \u2029. Python mặc định khác, nên viết rõ.
S = "[\\t\\n\\v\\f\\r \\u00a0\\u1680\\u2000-\\u200a\\u2028\\u2029\\u202f\\u205f\\u3000\\ufeff]"
CHAM = "[^\\n\\r\\u2028\\u2029]"
JS_KHOANG_TRANG = ("\t\n\v\f\r \u00a0\u1680\u2000\u2001\u2002\u2003\u2004\u2005\u2006\u2007\u2008\u2009\u200a"
                   "\u2028\u2029\u202f\u205f\u3000\ufeff")
A = re.ASCII  # \w \b \d theo ASCII như JS (không cờ u)
# \b kiểu ASCII mà vẫn để cờ IGNORECASE so được chữ có dấu (JS /i không cờ u vẫn so hoa thường chữ Việt).
B = "(?:(?<![A-Za-z0-9_])(?=[A-Za-z0-9_])|(?<=[A-Za-z0-9_])(?![A-Za-z0-9_]))"


def js_trim(s: str) -> str:
    return s.strip(JS_KHOANG_TRANG)


def dai_utf16(s: str) -> int:
    """`String.length` của JS (đơn vị UTF-16)."""
    return len(s.encode("utf-16-le")) // 2


# ───────────── Mẫu phát hiện (ADR-056 §2.3) · chép đúng các hằng MAU_* của bac.ts ─────────────
MAU_TEP_RAC = {"thu_muc": ("__pycache__", ".git", "node_modules"), "ten": (".DS_Store",), "duoi": (".pyc",)}
MAU_BI_MAT_TEN = re.compile(r"(^|/)\.env(\.[^/]*)?$")
MAU_BI_MAT = (
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    re.compile(r"\bsk-[A-Za-z0-9_-]{20,}", A),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}", A),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b", A),
    re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b", A),
    re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}", A),
    re.compile(r"\bpassword" + S + r"*=" + S + r"*['\"]?[^" + S[1:-1] + r"'\"]{4,}", A | re.IGNORECASE),
)
MAU_GAN_CUNG_HOST = (
    re.compile(r"[A-Za-z]:\\Users\\"),
    re.compile(r"/Users/[^/" + S[1:-1] + r"]+/"),
    re.compile(r"Codex Browser"),
    re.compile(r"PowerShell"),
    re.compile(r"in-app"),
)
MAU_DU_LIEU_RIENG = (
    re.compile(r"notion\.so"),
    re.compile(r"app\.notion\.com"),
    re.compile(r"docs\.google\.com/" + CHAM + r"+/d/"),
    re.compile(r"drive\.google\.com/" + CHAM + r"+(id=|/d/)"),
    re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}"),
)
# Cờ /giu của JS: không phân biệt hoa thường theo Unicode (không dùng re.ASCII ở đây).
MAU_CHU_VI = re.compile("[àáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđ]", re.IGNORECASE)
MO_TA_VI_TOI_THIEU = 3
MAU_THAM_CHIEU_LEN = re.compile(r"(?<![\w/.:-])(?:\.\./)+[\w.\-/]*\w", A)
MAU_THAM_CHIEU_TRONG = re.compile(r"(?<![\w/.:-])(?:references|scripts|assets|agents)/[\w.\-/]*\w\.\w+", A)
MAU_PY_IMPORT = re.compile(r"^(?:import|from)" + S + r"+([A-Za-z_]\w*)", A | re.MULTILINE)
PY_CHUAN = frozenset("""
__future__
abc aifc annotationlib antigravity argparse array ast asynchat asyncio asyncore atexit audioop
base64 bdb binascii bisect builtins bz2 cProfile calendar cgi cgitb chunk cmath cmd code
codecs codeop collections colorsys compileall compression concurrent configparser contextlib
contextvars copy copyreg crypt csv ctypes curses dataclasses datetime dbm decimal difflib
dis distutils doctest email encodings ensurepip enum errno faulthandler fcntl filecmp
fileinput fnmatch fractions ftplib functools gc genericpath getopt getpass gettext glob
graphlib grp gzip hashlib heapq hmac html http idlelib imaplib imghdr imp importlib
inspect io ipaddress itertools json keyword lib2to3 linecache locale logging lzma mailbox
mailcap marshal math mimetypes mmap modulefinder msilib msvcrt multiprocessing netrc nis
nntplib nt ntpath nturl2path numbers opcode operator optparse os ossaudiodev pathlib pdb
pickle pickletools pipes pkgutil platform plistlib poplib posix posixpath pprint profile
pstats pty pwd py_compile pyclbr pydoc pydoc_data pyexpat queue quopri random re
readline reprlib resource rlcompleter runpy sched secrets select selectors shelve shlex
shutil signal site smtpd smtplib sndhdr socket socketserver spwd sqlite3 sre_compile
sre_constants sre_parse ssl stat statistics string stringprep struct subprocess sunau
symtable sys sysconfig syslog tabnanny tarfile telnetlib tempfile termios textwrap this
threading time timeit tkinter token tokenize tomllib trace traceback tracemalloc tty
turtle turtledemo types typing unicodedata unittest urllib uu uuid venv warnings wave
weakref webbrowser winreg winsound wsgiref xdrlib xml xmlrpc zipapp zipfile zipimport zlib
zoneinfo
""".split())
PY_TEN_GOI = {"PIL": "pillow", "pptx": "python-pptx", "docx": "python-docx", "yaml": "pyyaml", "cv2": "opencv-python",
              "bs4": "beautifulsoup4", "sklearn": "scikit-learn"}
# Sổ kết nối (ADR-056 §5.4): (khoá requires máy gợi ý, khoá khác vẫn nhận, cách nhận ra thân gói có nhắc dịch vụ).
# Drive: khoá chính `drive` (ADR-056 bản 2 · L33 S0-6), `google_drive` vẫn nhận.
SO_KET_NOI = (
    ("gmail", (), re.compile(r"\bGmail\b", A | re.IGNORECASE)),
    ("calendar", (), re.compile(B + "Google Calendar" + B + "|" + B + "Lịch Google" + B, re.IGNORECASE)),
    ("drive", ("google_drive",), re.compile(r"\bGoogle Drive\b", A | re.IGNORECASE)),
    ("google_slides", (), re.compile(r"\bGoogle Slides\b", A | re.IGNORECASE)),
    ("google_docs", (), re.compile(r"\bGoogle Docs?\b", A | re.IGNORECASE)),
    ("google_sheets", (), re.compile(r"\bGoogle Sheets?\b", A | re.IGNORECASE)),
    ("notebooklm", (), re.compile(r"\bNotebookLM\b", A | re.IGNORECASE)),
    ("browser", (), None),
    ("python", (), None),
)
TEN_KEBAB = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
TEP_CHU = re.compile(r"\.(md|txt|ya?ml|json|py|sh|js|ts|html|css|csv|xml)$", re.IGNORECASE)
# Tệp gửi dạng chữ ở trạm đóng gói (DUOI_CHU của phong-bi-nhap.ts); còn lại coi là nhị phân, không đọc.
DUOI_CHU = (".md", ".txt", ".json", ".yaml", ".yml", ".csv", ".py", ".sh", ".js", ".ts", ".html", ".css", ".xml", ".svg")

# ───────────── Cầu ↔ lõi (cau-loi.ts CAU_LOI, ADR-038) · chỉ các dòng có lớp phải khai ─────────────
# Dòng `khai: null` không đòi khai gì nên không cần ở đây (congCuDuocNhac chỉ ảnh hưởng qua lớp khai).
CAU_LOI_KHAI = {
    "finish_work": ("outputs_bat_ky", None),
    "submit_result": ("outputs_bat_ky", None),
    "save_result": ("outputs_bat_ky", None),
    "request_upload": ("files", None),
    "create_team": ("outputs", "team"),
    "bind_skill": ("outputs", "team"),
    "get_workspace_info": ("context", "reads"),
    "get_context": ("context", "reads"),
    "read_context": ("context", "reads"),
    "save_context": ("context", "writes"),
    "create_page": ("outputs", "doc"),
    "update_page": ("outputs", "doc"),
    "move_page": ("outputs", "doc"),
    "archive_page": ("outputs", "doc"),
    "add_database_row": ("outputs", "sheet"),
    "upsert_database_row": ("outputs", "sheet"),
    "set_page_properties": ("outputs", "sheet"),
    "set_database_schema": ("outputs", "sheet"),
    "save_work_items": ("context", "writes"),
    "read_work_items": ("context", "reads"),
    "blog_publish": ("outputs", "link"),
    "create_form": ("outputs", "form"),
    "create_form_set": ("outputs", "form"),
    "update_form": ("outputs", "form"),
    "save_site": ("outputs", "site"),
    "update_site": ("outputs", "site"),
    "save_tool": ("outputs", "tool"),
    "register_schedule": ("schedule", None),
    "update_schedule": ("schedule", None),
    "read_gmail": ("requires", "gmail"),
    "read_calendar": ("requires", "calendar"),
}
# `use` bắt buộc của công cụ Cầu (cau-loi.ts trường `use?`, ADR-056 §3.1 · L33 S0-5) → useBatBuoc · S0-6.
CAU_LOI_USE = {
    "create_task": "tasks",
    "set_row_reminder": "reminders",
    "search_customers": "crm.read",
    "read_customer": "crm.read",
    "summarize_customer_pipeline": "crm.read",
}
MAU_TEN_CONG_CU = re.compile(r"\b([a-z][a-z_]{3,})\b", A)

# ───────────── L23 · khuôn đầu ra (output-templates/contract.ts) ─────────────
OUTPUT_KINDS = ("page", "sheet", "app", "site", "form", "team", "file", "tool")
CORE_TEMPLATES = ("page.report", "page.analysis", "page.plan", "page.content", "page.brief", "sheet.table", "app.html", "site.landing")
KINDS_NEED_TEMPLATE = ("page", "sheet", "app", "site")
# SP-146 S5a (#3370): thêm Google Docs · Sheets · Slides, cùng thứ tự contract.ts (test_kiem_bac.py 3g).
OUTPUT_FILE_TYPES = ("docx", "pdf", "png", "jpg", "xlsx", "csv", "md", "html", "pptx", "mp4", "m4a", "srt", "gdoc", "gsheet", "gslides")
MAU_MAC_DINH_RE = re.compile(r"^([A-Za-z0-9_-]+/){0,3}[A-Za-z0-9_-]+\.(md|docx)$")
LOAI_MAU_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*\Z")
KHUON_KET_QUA = ("ban-tu-van", "ban-do-khach-hang", "goi-noi-dung", "kich-ban-video", "ban-dung-landing", "ban-tin-thi-truong")
OUTPUT_KHOA = ("kind", "template", "files", "khuon", "khuon_khai", "mau_mac_dinh", "loai_mau")

# khuon-khai.ts
KIEU_MUC = ("doan", "danh_sach", "o_tich", "bang", "truong")
MAU_TRANG_KHAI = ("page.report", "page.analysis", "page.plan", "page.content", "page.brief")
KHOA_KHUNG_CHUNG = ("ket_luan", "viec_tiep", "gia_dinh", "lien_ket", "che_do", "can_them")
MUC_TOI_DA, COT_TOI_DA, TRUONG_TOI_DA, KHAI_MAX = 12, 8, 12, 6000
KHOA_RE = re.compile(r"^[a-z][a-z0-9_]{0,39}$")
ICON_CAM = re.compile(r"[" + S[1:-1] + r"<>\[\]()`*_|\\#A-Za-z0-9]")

# ADR-055 · khai-loi.ts
TOOL_CORE_USES = ("tasks", "calendar", "reminders", "notifications", "crm.read", "today_card", "agent")
KHOA_USES = ("use", "why", "link", "label", "optional")


# ───────────── Tiện ích theo nghĩa JS ─────────────
def la_doi_tuong(v) -> bool:
    return isinstance(v, dict)


def la_so_nguyen(v) -> bool:
    """`typeof v === "number" && Number.isInteger(v)` (bool của Python không phải số trong JS)."""
    if isinstance(v, bool):
        return False
    if isinstance(v, int):
        return True
    return isinstance(v, float) and v.is_integer()


def chuoi_mang(v) -> list:
    return [x for x in v if isinstance(x, str)] if isinstance(v, list) else []


def js_len(v) -> int:
    """`v?.length ?? 0` của JS cho giá trị JSON."""
    if isinstance(v, str):
        return dai_utf16(v)
    if isinstance(v, list):
        return len(v)
    return 0


def js_set(v) -> set:
    """`new Set(v ?? [])` của JS (chuỗi → tập ký tự)."""
    if isinstance(v, str):
        return set(v)
    if isinstance(v, list):
        return {x for x in v if isinstance(x, (str, int, float, bool)) or x is None}
    return set()


def json_js(v) -> str:
    """`JSON.stringify` (không khoảng trắng, giữ chữ Unicode)."""
    return json.dumps(v, ensure_ascii=False, separators=(",", ":"))


def dong_cua(noi: str, i: int) -> int:
    return noi[:i].count("\n") + 1


# ───────────── Frontmatter (docFrontmatter của phong-bi-nhap.ts) ─────────────
_KHOA_MAU_JS = {"constructor", "__defineGetter__", "__defineSetter__", "hasOwnProperty", "__lookupGetter__", "__lookupSetter__",
                "isPrototypeOf", "propertyIsEnumerable", "toString", "valueOf", "__proto__", "toLocaleString"}
_DONG_KV = re.compile(r"^(" + S + r"*)([A-Za-z_][\w-]*)" + S + r"*:" + S + r"*(" + CHAM + r"*)$", A)


def _tu_choi_hang(c: str):
    """JSON.parse của JS không nhận NaN/Infinity."""
    raise ValueError(f"hằng JSON không hợp lệ: {c}")


def _scalar(raw: str):
    v = js_trim(raw)
    if v.startswith("["):
        try:
            a = json.loads(re.sub(r"'([^']*)'", lambda m: json.dumps(m.group(1), ensure_ascii=False), v),
                           parse_constant=_tu_choi_hang)
            if isinstance(a, list):
                return [x for x in a if isinstance(x, str)]
        except ValueError:
            pass
        return v
    if v in ("true", "false"):
        return v == "true"
    if re.fullmatch('"' + CHAM + '*"', v):
        try:
            x = json.loads(v)
            if isinstance(x, str):
                return x
        except ValueError:
            pass
        return v[1:-1]
    m = re.fullmatch("'(" + CHAM + "*)'", v)
    return m.group(1) if m else v


def doc_frontmatter(text: str) -> dict:
    root: dict = {}
    stack = [(-1, root)]
    for line in text.split("\n"):
        if not js_trim(line) or re.match(S + r"*#", line):
            continue
        kv = _DONG_KV.match(line)
        if not kv:
            continue
        indent = len(kv.group(1).replace("\t", "  "))
        key, value = kv.group(2), kv.group(3)
        while len(stack) > 1 and indent <= stack[-1][0]:
            stack.pop()
        parent = stack[-1][1]
        if key in parent or key in _KHOA_MAU_JS:
            continue
        if js_trim(value) == "":
            child: dict = {}
            parent[key] = child
            stack.append((indent, child))
        else:
            parent[key] = _scalar(value)
    return root


_FM = re.compile("﻿?---\r?\n([\\s\\S]*?)\r?\n---\r?\n?")


def tach_frontmatter(md: str):
    m = _FM.match(md)
    if not m:
        return None, md
    return doc_frontmatter(m.group(1).replace("\r\n", "\n")), md[m.end():]


def doc_aiva(fm, manifest):
    """`metadata.aiva` gộp từ frontmatter và manifest (manifest thắng)."""
    tu_fm = fm["metadata"].get("aiva") if fm is not None and la_doi_tuong(fm.get("metadata")) else None
    if manifest is not None and la_doi_tuong(manifest) and la_doi_tuong(manifest.get("metadata")):
        m_meta = manifest["metadata"].get("aiva")
    else:
        m_meta = manifest.get("aiva") if la_doi_tuong(manifest) else None
    a = tu_fm if la_doi_tuong(tu_fm) else None
    b = m_meta if la_doi_tuong(m_meta) else None
    if a is None and b is None:
        return None
    gop = dict(a or {})
    for k, v in (b or {}).items():
        gop[k] = {**gop[k], **v} if la_doi_tuong(v) and la_doi_tuong(gop.get(k)) else v
    return gop


def doc_requires(aiva):
    r = aiva.get("requires") if aiva is not None else None
    ket_noi: list = []  # giữ thứ tự chèn như Set của JS
    python: set = set()

    def them_kn(x):
        if x not in ket_noi:
            ket_noi.append(x)

    def them(x: str):
        m = re.match(r"^python:(" + CHAM + r"+)$", js_trim(x), re.IGNORECASE)
        if m:
            python.add(js_trim(m.group(1)).lower())
        else:
            them_kn(js_trim(x))

    if isinstance(r, list):
        for x in chuoi_mang(r):
            them(x)
    elif la_doi_tuong(r):
        for k, v in r.items():
            if k == "python":
                for x in chuoi_mang(v):
                    python.add(x.lower())
            else:
                for x in chuoi_mang(v):
                    them(x)
        if "python" in r:
            them_kn("python")
    return ket_noi, python


# ───────────── Cầu ↔ lõi ─────────────
def cong_cu_duoc_nhac(body: str) -> list:
    return sorted({m.group(1) for m in MAU_TEN_CONG_CU.finditer(body) if m.group(1) in CAU_LOI_KHAI})


def cong_cu_co_use(body: str) -> list:
    """Công cụ Cầu có `use` được thân nhắc (phần của congCuDuocNhac mà useBatBuoc cần)."""
    return sorted({m.group(1) for m in MAU_TEN_CONG_CU.finditer(body) if m.group(1) in CAU_LOI_USE})


def use_bat_buoc(cong_cu: list) -> list:
    """= useBatBuoc của cau-loi.ts: tập `use` của các công cụ, xếp tăng."""
    return sorted({CAU_LOI_USE[t] for t in cong_cu if t in CAU_LOI_USE})


def dau_ra_tu_cong_cu(body: str) -> list:
    return sorted({CAU_LOI_KHAI[t][1] for t in cong_cu_duoc_nhac(body) if CAU_LOI_KHAI[t][0] == "outputs"})


def lop_thieu(aiva: dict, body: str) -> list:
    core = aiva.get("core")
    outs = js_set(core.get("outputs") if la_doi_tuong(core) else None)
    output = aiva.get("output")
    thieu = []
    for t in cong_cu_duoc_nhac(body):
        lop, gia_tri = CAU_LOI_KHAI[t]
        if lop == "outputs":
            ok = gia_tri in outs
        elif lop == "outputs_bat_ky":
            ok = len(outs) > 0
        elif lop == "files":
            ok = js_len(output.get("files") if la_doi_tuong(output) else None) > 0
        elif lop == "context":
            ctx = core.get("context") if la_doi_tuong(core) else None
            ok = js_len(ctx.get(gia_tri) if la_doi_tuong(ctx) else None) > 0
        elif lop == "requires":
            ok = gia_tri in (aiva.get("requires") or [])
        else:  # schedule · flow
            ok = aiva.get(lop) is not None
        if not ok:
            thieu.append(f"{t} → {lop}" + (f":{gia_tri}" if gia_tri is not None else ""))
    return thieu


# ───────────── ADR-055 · core.uses ─────────────
def validate_tool_core_uses(uses, route):
    if not isinstance(uses, list):
        return [("$", "KHONG_PHAI_MANG")]
    errors = []
    if len(uses) > 12:
        errors.append(("$", "QUA_NHIEU"))
    seen = set()
    for i, e in enumerate(uses):
        p = f"$[{i}]"
        if not la_doi_tuong(e):
            errors.append((p, "KHONG_PHAI_DOI_TUONG"))
            continue
        for k in e:
            if k not in KHOA_USES:
                errors.append((f"{p}.{k}", "KHOA_LA"))
        u = e.get("use") if isinstance(e.get("use"), str) else None
        if u is None or u not in TOOL_CORE_USES:
            errors.append((f"{p}.use", "USE_LA"))
        elif u in seen:
            errors.append((f"{p}.use", "USE_TRUNG"))
        else:
            seen.add(u)
        why = e.get("why")
        if not isinstance(why, str) or not 1 <= len(js_trim(why)) <= 80:
            errors.append((f"{p}.why", "WHY_SAI"))
        if "link" in e:
            l = e["link"] if isinstance(e["link"], str) else None
            hop = (l is not None and route is not None and len(l) <= 200 and not l.startswith("//")
                   and (l == route or l.startswith(route + "?") or l.startswith(route + "/")))
            if not hop:
                errors.append((f"{p}.link", "LINK_SAI"))
        if "label" in e:
            lb = e["label"]
            if not isinstance(lb, str) or not 1 <= len(js_trim(lb)) <= 60:
                errors.append((f"{p}.label", "LABEL_SAI"))
        if "optional" in e and not isinstance(e["optional"], bool):
            errors.append((f"{p}.optional", "OPTIONAL_SAI"))
    return errors


# ───────────── L23 · checkOutputDecl + docKhuonKhai ─────────────
class _KhuonLoi(Exception):
    pass


def _dt(v, path):
    if not la_doi_tuong(v):
        raise _KhuonLoi(f"{path} phải là đối tượng")
    return v


def _chu_khai(o, k, path, toi_da, tuy_chon=False):
    v = o.get(k)
    if v is None or (isinstance(v, str) and not js_trim(v)):
        if tuy_chon:
            return ""
        raise _KhuonLoi(f"{path}.{k} cần có (chữ)")
    if not isinstance(v, str):
        raise _KhuonLoi(f"{path}.{k} là chữ")
    s = re.sub(r"^#+" + S + "*", "", js_trim(re.sub(r"\r?\n+", " ", v)))
    if dai_utf16(s) > toi_da:
        raise _KhuonLoi(f"{path}.{k} quá {toi_da} ký tự")
    return s


def _so_nguyen(o, k, path, mac, nho, lon):
    v = o.get(k)
    if v is None:
        return mac
    if not la_so_nguyen(v) or v < nho or v > lon:
        raise _KhuonLoi(f"{path}.{k} là số nguyên {nho}–{lon}")
    return int(v)


def _cot_khai(o, path, nho, lon):
    raw = o.get("cot")
    if not isinstance(raw, list) or not nho <= len(raw) <= lon:
        raise _KhuonLoi(f"{path}.cot là danh sách {nho}–{lon} mục")
    seen = set()
    for i, x in enumerate(raw):
        p = f"{path}.cot[{i}]"
        c = _dt(x, p)
        khoa = _chu_khai(c, "khoa", p, 40)
        if not KHOA_RE.match(khoa) or khoa in seen:
            raise _KhuonLoi(f"{p}.khoa sai hoặc trùng")
        seen.add(khoa)
        _chu_khai(c, "tieu_de", p, 60)
    return raw


def doc_khuon_khai(raw) -> None:
    """Ném _KhuonLoi khi khối khuon_khai sai luật (khuon-khai.ts docKhuonKhai)."""
    P = "khuon_khai"
    o = _dt(raw, P)
    if dai_utf16(json_js(o)) > KHAI_MAX:
        raise _KhuonLoi(f"{P} quá {KHAI_MAX} ký tự JSON")
    for k in o:
        if k not in ("ten", "agent", "icon", "mau", "muc"):
            raise _KhuonLoi(f"{P}.{k} không thuộc khối khai")
    _chu_khai(o, "ten", P, 60)
    _chu_khai(o, "agent", P, 80, True)
    icon = _chu_khai(o, "icon", P, 8, True)
    if icon and ICON_CAM.search(icon):
        raise _KhuonLoi(f"{P}.icon là một biểu tượng (emoji), không chữ")
    mau = o.get("mau")
    if mau is not None and mau not in MAU_TRANG_KHAI:
        raise _KhuonLoi(f"{P}.mau sai")
    muc = o.get("muc")
    if not isinstance(muc, list) or not 1 <= len(muc) <= MUC_TOI_DA:
        raise _KhuonLoi(f"{P}.muc là danh sách 1–{MUC_TOI_DA} mục")
    seen = set()
    for i, x in enumerate(muc):
        p = f"{P}.muc[{i}]"
        m = _dt(x, p)
        for k in m:
            if k not in ("khoa", "tieu_de", "kieu", "bat_buoc", "toi_thieu", "toi_da", "cot"):
                raise _KhuonLoi(f"{p}.{k} không thuộc mục khai")
        khoa = _chu_khai(m, "khoa", p, 40)
        if not KHOA_RE.match(khoa) or khoa in KHOA_KHUNG_CHUNG or khoa in seen:
            raise _KhuonLoi(f"{p}.khoa sai, trùng hoặc là khoá khung chung")
        seen.add(khoa)
        kieu = m.get("kieu")
        if not isinstance(kieu, str) or kieu not in KIEU_MUC:
            raise _KhuonLoi(f"{p}.kieu sai")
        bb = m.get("bat_buoc")
        if bb is not None and not isinstance(bb, bool):
            raise _KhuonLoi(f"{p}.bat_buoc là true/false")
        bat_buoc = bb is not False
        la_ds = kieu in ("danh_sach", "o_tich", "bang")
        toi_da = _so_nguyen(m, "toi_da", p, 30, 1, 60) if la_ds else 1
        toi_thieu = _so_nguyen(m, "toi_thieu", p, 1 if bat_buoc else 0, 0, toi_da) if la_ds else (1 if bat_buoc else 0)
        if la_ds and bat_buoc and toi_thieu < 1:
            raise _KhuonLoi(f"{p}: mục bắt buộc cần toi_thieu ≥ 1")
        cot = _cot_khai(m, p, 1, COT_TOI_DA) if kieu == "bang" else _cot_khai(m, p, 1, TRUONG_TOI_DA) if kieu == "truong" else []
        if len(cot) == 0 and "cot" in m:
            raise _KhuonLoi(f"{p}.cot chỉ dùng với kieu bang hoặc truong")
        _chu_khai(m, "tieu_de", p, 80)


def check_output_decl(out) -> str | None:
    """None khi `metadata.aiva.output` hợp lệ (OutputDeclSchema của contract.ts), không thì một câu lỗi."""
    if out is None:
        return "thiếu metadata.aiva.output"
    if not la_doi_tuong(out):
        return "output: phải là đối tượng"
    la = [k for k in out if k not in OUTPUT_KHOA]
    if la:
        return f"output: khoá lạ {', '.join(la)}"
    kind = out.get("kind")
    if not isinstance(kind, str) or kind not in OUTPUT_KINDS:
        return "kind: sai"
    if "template" in out and (not isinstance(out["template"], str) or out["template"] not in CORE_TEMPLATES):
        return "template: sai"
    if "files" in out:
        f = out["files"]
        if not isinstance(f, list) or len(f) > 10 or any(not isinstance(x, str) or x not in OUTPUT_FILE_TYPES for x in f):
            return "files: sai"
    if "khuon" in out and (not isinstance(out["khuon"], str) or out["khuon"] not in KHUON_KET_QUA):
        return "khuon: sai"
    if "mau_mac_dinh" in out and (not isinstance(out["mau_mac_dinh"], str) or not MAU_MAC_DINH_RE.match(out["mau_mac_dinh"])):
        return "mau_mac_dinh phải là đường dẫn .md/.docx tương đối trong gói"
    if "loai_mau" in out and (not isinstance(out["loai_mau"], str) or len(out["loai_mau"]) > 40 or not LOAI_MAU_RE.match(out["loai_mau"])):
        return "loai_mau phải là khoá loại giấy tờ dạng chữ thường-gạch-ngang, tối đa 40 ký tự"
    template = out.get("template")
    if kind in KINDS_NEED_TEMPLATE and not template:
        return f"template: kind {kind} cần template"
    if template and not template.startswith(kind + "."):
        return f"template: template {template} không thuộc kind {kind}"
    if kind not in KINDS_NEED_TEMPLATE and template:
        return f"template: kind {kind} không dùng template"
    if out.get("khuon") and kind != "page":
        return "khuon: khuon chỉ dùng với kind page"
    if "khuon_khai" in out:
        if kind != "page":
            return "khuon_khai: khuon_khai chỉ dùng với kind page"
        if out.get("khuon"):
            return "khuon_khai: khai khuon HOẶC khuon_khai, không cả hai"
        try:
            doc_khuon_khai(out["khuon_khai"])
        except _KhuonLoi as e:
            return f"khuon_khai: {e}"
    return None


# ───────────── Máy kiểm (tinhBac của bac.ts) ─────────────
def _khoa_locale(s: str):
    """Gần đúng `localeCompare` (ICU gốc): dấu câu < số < chữ, chữ không phân biệt hoa thường; hoà thì chữ thường trước."""
    return ([(0 if not c.isalnum() else 1 if c.isdigit() else 2, c.lower()) for c in s], s.swapcase())


def tinh_bac(goi: dict, dich: str = "G2") -> dict:
    """Tính bậc một bản gói `{entry_md, manifest?, tep: [{duong, noi_dung|None, kich_thuoc}]}`. Chỉ báo mã có bậc chặn ≤ đích."""
    thieu: list = []
    tu_sua: list = []

    def bao(ma, goi_y, tep=None, dong=None, sua="nguoi"):
        if so(MA_THIEU_BAC[ma]) > so(dich):
            return
        if any(t["ma"] == ma and t.get("tep") == tep for t in thieu):
            return
        t = {"ma": ma, "bac": MA_THIEU_BAC[ma]}
        if tep:
            t["tep"] = tep
        if dong:
            t["dong"] = dong
        t["sua"] = sua
        t["goi_y"] = goi_y
        thieu.append(t)

    entry_md = goi.get("entry_md") or ""
    goi_tep = [t for t in (goi.get("tep") or [])]
    tep = [{"duong": "SKILL.md", "noi_dung": entry_md}] + [t for t in goi_tep if t["duong"] != "SKILL.md"]
    co_trong_goi = {t["duong"] for t in tep}
    fm, body = tach_frontmatter(entry_md)
    aiva = doc_aiva(fm, goi.get("manifest"))

    def chu(t):
        return t.get("noi_dung") is not None and TEP_CHU.search(t["duong"]) is not None

    # G0 · SKILL.md hợp lệ
    ten = fm["name"] if fm is not None and isinstance(fm.get("name"), str) else ""
    mo_ta = fm["description"] if fm is not None and isinstance(fm.get("description"), str) else ""
    if fm is None:
        bao("SKILL_MD_HONG", "SKILL.md cần khối frontmatter `---` có name và description", "SKILL.md", 1)
    elif not TEN_KEBAB.match(ten) or dai_utf16(ten) > 64:
        bao("SKILL_MD_HONG", "name viết thường, gạch nối, ≤ 64 ký tự", "SKILL.md")
    elif not js_trim(mo_ta) or len(mo_ta) > 1024:
        bao("SKILL_MD_HONG", "description không rỗng, ≤ 1024 ký tự", "SKILL.md")

    # G0 · tệp rác (máy tự bỏ) và bí mật
    for t in goi_tep:
        phan = t["duong"].split("/")
        rac = (any(p in MAU_TEP_RAC["thu_muc"] for p in phan[:-1]) or phan[-1] in MAU_TEP_RAC["ten"]
               or any(t["duong"].endswith(d) for d in MAU_TEP_RAC["duoi"]))
        if rac:
            bao("TEP_RAC", "Tệp sinh tự động hoặc rác: máy bỏ khi nhập", t["duong"], None, "tu_dong")
            tu_sua.append({"ma": "TEP_RAC", "tep": t["duong"]})
            continue
        if MAU_BI_MAT_TEN.search(t["duong"]):
            bao("BI_MAT", "Bỏ tệp .env khỏi gói; khoá để ở kho khoá (ADR-014)", t["duong"])
    for t in tep:
        noi = t.get("noi_dung")
        if noi is None:
            continue
        for rx in MAU_BI_MAT:
            m = rx.search(noi)
            if m:
                bao("BI_MAT", "Có dấu hiệu khoá/mật khẩu: xoá khỏi gói, dùng kho khoá (ADR-014)", t["duong"], dong_cua(noi, m.start()))
                break

    # G1 · đầu ra
    core = aiva["core"] if aiva is not None and la_doi_tuong(aiva.get("core")) else None
    outputs = chuoi_mang(core.get("outputs") if core is not None else None)
    if not outputs:
        goi_y = dau_ra_tu_cong_cu(body)
        bao("OUTPUTS_THIEU", f"Khai metadata.aiva.core.outputs (gợi ý: {json_js(goi_y if goi_y else ['doc'])})", "SKILL.md")
    output = aiva["output"] if aiva is not None and la_doi_tuong(aiva.get("output")) else None
    if output is not None:
        la = [f for f in chuoi_mang(output.get("files")) if f not in OUTPUT_FILE_TYPES]
        if la:
            bao("LOAI_TEP_LA", f"Loại tệp {', '.join(la)} không có trong OUTPUT_FILE_TYPES ({', '.join(OUTPUT_FILE_TYPES)})", "SKILL.md")
        else:
            loi = check_output_decl(output)
            if loi:
                bao("OUTPUTS_THIEU", f"metadata.aiva.output chưa hợp lệ: {loi}", "SKILL.md")
    for t in tep:
        if not chu(t) or t["duong"].endswith(".py"):
            continue
        noi = t["noi_dung"]
        len_ = MAU_THAM_CHIEU_LEN.search(noi)
        if len_:
            bao("THAM_CHIEU_NGOAI_GOI", f"«{len_.group(0)}» trỏ ra ngoài gói: đóng kèm thành Agent con hoặc khai trong requires",
                t["duong"], dong_cua(noi, len_.start()))
            continue
        goc = t["duong"][: t["duong"].rfind("/") + 1] if "/" in t["duong"] else ""
        for m in MAU_THAM_CHIEU_TRONG.finditer(noi):
            if m.group(0) not in co_trong_goi and goc + m.group(0) not in co_trong_goi:
                bao("THAM_CHIEU_NGOAI_GOI", f"«{m.group(0)}» không có trong gói", t["duong"], dong_cua(noi, m.start()))
                break

    # G2 · nối lõi
    ket_noi, python = doc_requires(aiva)
    lop = lop_thieu({**(aiva or {}), "requires": list(ket_noi)}, body)
    if lop:
        bao("LOP_PHONG_BI_THIEU", f"Khai lớp phong bì cho công cụ Cầu đã gọi: {' · '.join(lop)}", "SKILL.md")
    van_ban = f"{mo_ta}\n{body}"
    thieu_kn = [k for k, khac, nhac in SO_KET_NOI if nhac is not None and nhac.search(van_ban)
                and not any(x in ket_noi for x in (k,) + khac)]
    if thieu_kn:
        bao("REQUIRES_THIEU", f"Khai metadata.aiva.requires: {', '.join(thieu_kn)}", "SKILL.md")
    co_san = {x["duong"].split("/")[-1][:-3] for x in goi_tep if x["duong"].endswith(".py")}
    for t in tep:
        noi = t.get("noi_dung")
        if noi is None or not t["duong"].endswith(".py"):
            continue
        for m in MAU_PY_IMPORT.finditer(noi):
            mod = m.group(1)
            if mod in PY_CHUAN or mod in co_san:
                continue
            pip = PY_TEN_GOI.get(mod, mod).lower()
            if pip in python or mod.lower() in python:
                continue
            bao("PHU_THUOC_CHUA_KHAI", f"Script dùng «{mod}» (pip: {pip}): khai trong metadata.aiva.requires.python",
                t["duong"], dong_cua(noi, m.start()))
            break
    # CORE_USES_SAI (ADR-056 §2.3 · §3.1): core.uses không qua máy kiểm, hoặc thiếu `use` công cụ Cầu bắt buộc (S0-6).
    loi_uses = []
    uses_khai = core["uses"] if core is not None and "uses" in core else None
    if core is not None and "uses" in core:
        loi = validate_tool_core_uses(uses_khai, f"/team/agents/{ten}")
        if loi:
            loi_uses.append(f"core.uses sai: {', '.join(f'{p} {c}' for p, c in loi)}")
    da_khai = {e["use"] for e in (uses_khai if isinstance(uses_khai, list) else [])
               if la_doi_tuong(e) and isinstance(e.get("use"), str)}
    cong_cu = cong_cu_co_use(body)
    thieu_use = [u for u in use_bat_buoc(cong_cu) if u not in da_khai]
    if thieu_use:
        vi = [f"{u} ({', '.join(t for t in cong_cu if CAU_LOI_USE[t] == u)})" for u in thieu_use]
        loi_uses.append(f"Khai metadata.aiva.core.uses cho lõi bắt buộc: {' · '.join(vi)}")
    if loi_uses:
        bao("CORE_USES_SAI", " · ".join(loi_uses), "SKILL.md")

    # G3 · phần đọc được từ tệp
    for t in tep:
        if not chu(t):
            continue
        noi = t["noi_dung"]
        for ma, ds, goi_y in (
            ("DU_LIEU_RIENG", MAU_DU_LIEU_RIENG, "Bỏ link không gian riêng/thư điện tử; chuyển thành ô cấu hình hoặc Kiến thức của khách"),
            ("GAN_CUNG_HOST", MAU_GAN_CUNG_HOST, "Bỏ đường dẫn máy/tên host riêng; viết theo bảng «chạy ở đâu» cho mọi host"),
        ):
            for rx in ds:
                m = rx.search(noi)
                if m:
                    bao(ma, goi_y, t["duong"], dong_cua(noi, m.start()))
                    break
    if fm is not None and mo_ta and len(MAU_CHU_VI.findall(mo_ta)) < MO_TA_VI_TOI_THIEU:
        bao("MO_TA_KHONG_VI", "Viết description (mô tả Chợ, câu «Dùng khi») bằng tiếng Việt", "SKILL.md")

    # Bậc = ngay dưới bậc chặn thấp nhất (mã tự sửa không chặn); trần = đích, và G2 với bản này.
    chan = [so(t["bac"]) for t in thieu if t["ma"] not in MA_TU_SUA]
    tran = min(so(dich), so("G2"))
    cao = min(min(chan) - 1, tran) if chan else tran
    thieu.sort(key=lambda t: (so(t["bac"]), t["ma"], _khoa_locale(t.get("tep") or "")))
    kq = {"bac": BAC[cao] if cao >= 0 else None, "dich": dich, "thieu": thieu, "tu_sua": tu_sua}
    if so(dich) > so("G2"):
        kq["can_may_chu"] = True
    return kq


# ───────────── Đọc gói từ thư mục / zip / ca.json ─────────────
class DauVaoHong(Exception):
    pass


def _them_tep(ds: list, duong: str, du_lieu: bytes, tong: list):
    tong[0] += len(du_lieu)
    if tong[0] > TOI_DA_BYTE:
        raise DauVaoHong(f"gói quá {TOI_DA_BYTE // (1024 * 1024)} MB")
    noi = None
    if duong.lower().endswith(DUOI_CHU):
        try:
            noi = du_lieu.decode("utf-8")
        except UnicodeDecodeError:
            noi = None
    ds.append({"duong": duong, "noi_dung": noi, "kich_thuoc": len(du_lieu)})


def _tach_goc(cac_duong: list) -> str:
    """Tiền tố gốc gói: '' nếu có SKILL.md ở gốc, '<thư mục>/' nếu mọi tệp nằm trong một thư mục có SKILL.md."""
    if "SKILL.md" in cac_duong:
        return ""
    dau = {d.split("/", 1)[0] for d in cac_duong if "/" in d}
    if len(dau) == 1 and all("/" in d for d in cac_duong):
        g = next(iter(dau)) + "/"
        if g + "SKILL.md" in cac_duong:
            return g
    raise DauVaoHong("không thấy SKILL.md ở gốc gói")


def _gom(cac: list, entry: bytes | None, manifest) -> dict:
    if entry is None:
        raise DauVaoHong("không thấy SKILL.md ở gốc gói")
    try:
        entry_md = entry.decode("utf-8")
    except UnicodeDecodeError as e:
        raise DauVaoHong(f"SKILL.md không phải UTF-8: {e}")
    if len(cac) + 1 > TOI_DA_TEP:
        raise DauVaoHong(f"gói quá {TOI_DA_TEP} tệp")
    return {"entry_md": entry_md, "manifest": manifest, "tep": cac}


def doc_thu_muc(goc: str, manifest=None) -> dict:
    """Thư mục gói → GoiDauVao. Thư mục rác (__pycache__, .git, node_modules) ghi một dòng «<đường>/» và không đi vào."""
    cac: list = []
    tong = [0]
    entry = None
    for thu_muc, con, tep in os.walk(goc):
        con.sort()
        rel = os.path.relpath(thu_muc, goc).replace(os.sep, "/")
        rel = "" if rel == "." else rel + "/"
        for c in [c for c in con if c in MAU_TEP_RAC["thu_muc"]]:
            con.remove(c)
            cac.append({"duong": f"{rel}{c}/", "noi_dung": None, "kich_thuoc": 0})
        for t in sorted(tep):
            p = os.path.join(thu_muc, t)
            if os.path.islink(p):
                continue
            with open(p, "rb") as fh:
                du_lieu = fh.read(TOI_DA_BYTE + 1)
            if rel + t == "SKILL.md":
                entry = du_lieu
                tong[0] += len(du_lieu)
                continue
            _them_tep(cac, rel + t, du_lieu, tong)
            if len(cac) > TOI_DA_TEP:
                raise DauVaoHong(f"gói quá {TOI_DA_TEP} tệp")
    return _gom(cac, entry, manifest)


def doc_zip(duong_zip: str, manifest=None) -> dict:
    try:
        z = zipfile.ZipFile(duong_zip)
    except (zipfile.BadZipFile, OSError) as e:
        raise DauVaoHong(f"không mở được zip: {e}")
    with z:
        ten = [i.filename for i in z.infolist() if not i.is_dir()]
        if any(n.startswith("/") or ".." in n.split("/") for n in ten):
            raise DauVaoHong("zip có đường dẫn ra ngoài thư mục gói")
        goc = _tach_goc(ten)
        cac: list = []
        tong = [0]
        entry = None
        rac_da_ghi = set()
        for info in z.infolist():
            if info.is_dir() or not info.filename.startswith(goc):
                continue
            rel = info.filename[len(goc):]
            phan = rel.split("/")
            thu_muc_rac = next((i for i, p in enumerate(phan[:-1]) if p in MAU_TEP_RAC["thu_muc"]), None)
            if thu_muc_rac is not None:
                d = "/".join(phan[: thu_muc_rac + 1]) + "/"
                if d not in rac_da_ghi:
                    rac_da_ghi.add(d)
                    cac.append({"duong": d, "noi_dung": None, "kich_thuoc": 0})
                continue
            if info.file_size > TOI_DA_BYTE:
                raise DauVaoHong(f"tệp {rel} quá {TOI_DA_BYTE // (1024 * 1024)} MB")
            try:
                du_lieu = z.read(info)
            except (zipfile.BadZipFile, RuntimeError, NotImplementedError, EOFError, zlib.error, OSError) as e:
                # Sai CRC/độ dài, mục mã hoá cần mật khẩu, kiểu nén lạ: đầu vào hỏng (mã 2), không phải «thiếu».
                raise DauVaoHong(f"không đọc được {rel} trong zip: {e}")
            if rel == "SKILL.md":
                entry = du_lieu
                tong[0] += len(du_lieu)
                continue
            _them_tep(cac, rel, du_lieu, tong)
            if len(cac) > TOI_DA_TEP:
                raise DauVaoHong(f"gói quá {TOI_DA_TEP} tệp")
    return _gom(cac, entry, manifest)


def doc_ca(duong: str) -> tuple:
    """Một ca của bộ ca chung (`{ma_ca, goi, dich, mong_doi}`) → (goi, dich)."""
    with open(duong, encoding="utf-8") as fh:
        ca = json.load(fh)
    if not la_doi_tuong(ca) or not la_doi_tuong(ca.get("goi")) or not isinstance(ca["goi"].get("entry_md"), str):
        raise DauVaoHong("tệp JSON không đúng khuôn ca {ma_ca, goi: {entry_md, tep}, dich}")
    return ca["goi"], ca.get("dich") or "G2"


def doc_dau_vao(duong: str, manifest=None) -> tuple:
    if os.path.isdir(duong):
        return doc_thu_muc(duong, manifest), None
    if duong.lower().endswith(".zip"):
        return doc_zip(duong, manifest), None
    if duong.lower().endswith(".json"):
        goi, dich = doc_ca(duong)
        if manifest is not None:
            goi = {**goi, "manifest": manifest}
        return goi, dich
    raise DauVaoHong("đầu vào là thư mục gói, tệp .zip hoặc ca .json")


def main(argv: list) -> int:
    import argparse

    ap = argparse.ArgumentParser(prog="kiem_bac.py", description="Máy kiểm bậc đóng gói G0–G4 (ADR-056), bản Python chung.")
    ap.add_argument("dau_vao", help="thư mục gói, tệp .zip hoặc ca .json của bộ ca chung")
    ap.add_argument("--dich", choices=BAC, default=None, help="bậc đích (mặc định G2, hoặc `dich` của ca .json)")
    ap.add_argument("--json", action="store_true", help="in JSON khuôn ADR-056 §2.2")
    ap.add_argument("--manifest", help="tệp JSON khai metadata.aiva (thắng frontmatter)")
    try:
        a = ap.parse_args(argv)
    except SystemExit as e:
        return 2 if e.code else 0
    try:
        manifest = None
        if a.manifest:
            with open(a.manifest, encoding="utf-8") as fh:
                manifest = json.load(fh)
        goi, dich_ca = doc_dau_vao(a.dau_vao, manifest)
    except (DauVaoHong, OSError, ValueError) as e:
        print(f"ĐẦU VÀO HỎNG · {e}", file=sys.stderr)
        return 2
    dich = a.dich or dich_ca or "G2"
    kq = tinh_bac(goi, dich)
    # Đạt = mọi phần bản này kiểm được (mã có bậc ≤ đích) đều qua. Đích G3/G4 còn phần L27 chỉ máy chủ kiểm (can_may_chu).
    dat = kq["bac"] is not None and not [t for t in kq["thieu"] if t["ma"] not in MA_TU_SUA]
    if a.json:
        print(json.dumps(kq, ensure_ascii=False, indent=2))
    else:
        print(f"{'ĐẠT' if dat else 'CHƯA ĐẠT'} · bậc {kq['bac'] or '—'} · đích {dich}"
              + (" · G3/G4 cần máy chủ (aiva_private.goi_bac)" if kq.get("can_may_chu") else ""))
        for t in kq["thieu"]:
            cho = t.get("tep", "") + (f":{t['dong']}" if t.get("dong") else "")
            print(f"- {t['ma']} ({t['bac']}{', máy tự sửa' if t['sua'] == 'tu_dong' else ''}) {cho} · {t['goi_y']}")
    return 0 if dat else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
