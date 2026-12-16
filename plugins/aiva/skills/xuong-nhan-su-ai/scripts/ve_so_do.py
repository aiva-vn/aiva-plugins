# -*- coding: utf-8 -*-
"""
K5 – Vẽ SƠ ĐỒ ĐỘI NHÂN SỰ AI kiểu org chart (PNG 3840px + PDF).
Chạy được ở mọi nền tảng có Python + matplotlib + Pillow (ChatGPT, Claude, plugin).

Hai nguồn chân dung, tự chọn theo từng Nhân sự:
  A. "anh": đường dẫn ảnh chân dung (do công cụ tạo ảnh vẽ, hoặc người dùng tải lên) → cắt tròn, ghép vào.
  B. Không có "anh" (hoặc file lỗi) → tự vẽ chân dung minh hoạ bằng code theo "gioi", "toc", "phu_kien", "da".

Cách dùng:
    exec(open('<đường dẫn>/K5-ve_so_do.py', encoding='utf-8').read())
    png, pdf = ve_so_do(DATA, '<thư mục ra>/So-do-Nhan-su-AI_<Ten>_<ngay>')
DATA theo đúng mẫu DATA_MAU ở cuối file. Không sửa phần vẽ, chỉ đổ dữ liệu.
"""
import os, sys, textwrap
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyBboxPatch, Circle, Ellipse, Polygon, PathPatch
from matplotlib.path import Path

MAU_NHAN_SU = ["#4F46E5", "#7C3AED", "#C026D3", "#0284C7", "#D97706"]  # chàm, tím, hồng tím, xanh trời, hổ phách
NEN, CHU, CHU_PHU, DUONG = "#F6F7FB", "#0F172A", "#475569", "#A3AEC2"
NHAN = {"LAM_NGAY": ("LÀM NGAY", "#FACC15", "#422006"),
        "TUAN_SAU": ("TUẦN SAU", "#E2E8F0", "#1E293B"),
        "DE_SAU": ("ĐỂ SAU", "#F1F5F9", "#64748B")}
DA = ["#F6D5BD", "#EDC3A2", "#DDA987", "#C98E68"]
TOC_MAU = "#2A2320"
DPI, W = 200, 3840
PX = DPI / 72.0


# ---------------------------------------------------------------- tiện ích
def _chon_font():
    for ten in ["DejaVu Sans", "Noto Sans", "Arial", "Liberation Sans"]:
        try:
            font_manager.findfont(ten, fallback_to_default=False)
            return ten
        except Exception:
            continue
    return "DejaVu Sans"


def _pha(hex_mau, ty_le=0.88, den=False):
    h = hex_mau.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    if den:
        r, g, b = (int(c * (1 - ty_le)) for c in (r, g, b))
    else:
        r, g, b = (int(c + (255 - c) * ty_le) for c in (r, g, b))
    return "#{:02X}{:02X}{:02X}".format(r, g, b)


def _ngat(text, rong_px, co_chu, so_dong=2):
    """Ngắt dòng cân: các dòng dài gần bằng nhau, tránh chữ mồ côi."""
    max_kt = max(8, int(rong_px / (co_chu * PX * 0.55)))
    text = str(text)
    dong = textwrap.wrap(text, max_kt, break_on_hyphens=False) or [""]
    if 1 < len(dong) <= so_dong:
        n = len(dong)
        w = -(-len(text) // n)
        while w <= max_kt:
            thu = textwrap.wrap(text, w, break_on_hyphens=False)
            if len(thu) <= n:
                dong = thu
                break
            w += 1
    if len(dong) > so_dong:
        dong = dong[:so_dong]
        dong[-1] = dong[-1][: max_kt - 1].rstrip() + "…"
    return "\n".join(dong)


def _lh(co):
    return co * PX * 1.38


def _the(ax, x, y, w, h, nen, vien=None, lw=0, bo=28, z=2):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size={}".format(bo),
                                fc=nen, ec=vien or nen, lw=lw, zorder=z))


def _bong(ax, x, y, w, h, bo=28):
    for i, a in enumerate((0.05, 0.035, 0.02)):
        d = 6 + i * 8
        ax.add_patch(FancyBboxPatch((x - d / 2 + 4, y + d / 2 + 10), w + d, h + d,
                                    boxstyle="round,pad=0,rounding_size={}".format(bo + d / 2),
                                    fc="#0F172A", ec="none", alpha=a, zorder=1))


def _pill(ax, x_trai, y_giua, chu, nen, mau_chu, co):
    w = len(chu) * co * PX * 0.64 + 40
    h = co * PX * 1.85
    _the(ax, x_trai, y_giua - h / 2, w, h, nen, bo=h / 2, z=3)
    ax.text(x_trai + w / 2, y_giua, chu, ha="center", va="center", fontsize=co,
            fontweight="bold", color=mau_chu, zorder=4)
    return w


# ---------------------------------------------------------------- chân dung
def _avatar_anh(ax, cx, cy, r, duong_dan):
    """Ghép ảnh chân dung: cắt vuông giữa, thu nhỏ, cắt tròn bằng clip."""
    from PIL import Image
    im = Image.open(duong_dan).convert("RGB")
    w, h = im.size
    c = min(w, h)
    im = im.crop(((w - c) // 2, max(0, (h - c) // 2 - c // 12), (w - c) // 2 + c, max(0, (h - c) // 2 - c // 12) + c))
    im = im.resize((800, 800))
    art = ax.imshow(np.asarray(im), extent=(cx - r, cx + r, cy + r, cy - r), zorder=6, interpolation="lanczos")
    clip = Circle((cx, cy), r, transform=ax.transData)
    art.set_clip_path(clip)


def _avatar_ve(ax, cx, cy, r, mau, spec):
    """Chân dung minh hoạ phẳng vẽ bằng code. spec: gioi, toc, phu_kien, da (0–3)."""
    gioi = spec.get("gioi", "nu")
    toc = spec.get("toc") or ("bob" if gioi == "nu" else "ngan")
    pk = spec.get("phu_kien", "khong")
    da = DA[int(spec.get("da", 1)) % len(DA)]
    da_toi = _pha(da, 0.12, den=True)
    clip = Circle((cx, cy), r, transform=ax.transData)
    Z = [6]

    K, DY = 1.17, 0.1  # phóng nhân vật cho đầy khung, hạ xuống một chút

    def T(x, y):
        return (cx + K * x * r, cy - (K * y - DY) * r)

    def add(p, z_add=0):
        Z[0] += 0.01
        p.set_zorder(Z[0] + z_add)
        p.set_clip_path(clip)
        ax.add_patch(p)

    def poly(pts, fc, ec="none", lw=0):
        add(Polygon([T(*p) for p in pts], closed=True, fc=fc, ec=ec, lw=lw))

    def bez(cmds, fc, ec="none", lw=0):
        verts, codes = [], []
        for c in cmds:
            if c[0] == "M":
                verts.append(T(*c[1])); codes.append(Path.MOVETO)
            elif c[0] == "L":
                verts.append(T(*c[1])); codes.append(Path.LINETO)
            elif c[0] == "C":
                for p in c[1:]:
                    verts.append(T(*p))
                codes += [Path.CURVE4] * 3
        verts.append(verts[0]); codes.append(Path.CLOSEPOLY)
        add(PathPatch(Path(verts, codes), fc=fc, ec=ec, lw=lw))

    def ell(x, y, w, h, fc, ec="none", lw=0):
        add(Ellipse(T(x, y), w * r * K, h * r * K, fc=fc, ec=ec, lw=lw))

    def line(pts, color, lw):
        xs, ys = zip(*[T(*p) for p in pts])
        ln, = ax.plot(xs, ys, color=color, lw=lw, solid_capstyle="round", solid_joinstyle="round")
        Z[0] += 0.01
        ln.set_zorder(Z[0]); ln.set_clip_path(clip)

    lw_net = max(2.0, r / 40)
    # nền
    add(Circle((cx, cy), r, fc=_pha(mau, 0.82)))
    add(Circle((cx, cy + 0.04 * r), r * 0.84, fc=_pha(mau, 0.72)))
    # tóc phía sau (tóc dài, bob)
    if toc in ("dai", "bob", "buoi"):
        day = {"dai": -0.62, "bob": -0.22, "buoi": -0.05}[toc]
        bez([("M", (-0.43, day)), ("C", (-0.56, 0.74), (0.56, 0.74), (0.43, day))], TOC_MAU)
    # thân, áo
    bez([("M", (-0.95, -1.2)), ("C", (-0.9, -0.55), (-0.45, -0.45), (0.0, -0.45)),
         ("C", (0.45, -0.45), (0.9, -0.55), (0.95, -1.2))], mau)
    # cổ
    poly([(-0.13, -0.5), (-0.12, -0.22), (0.12, -0.22), (0.13, -0.5)], da_toi)
    # cổ áo
    if gioi == "nam":
        poly([(-0.2, -0.46), (0.0, -0.62), (0.2, -0.46), (0.13, -0.42), (0.0, -0.52), (-0.13, -0.42)], "#FFFFFF")
    else:
        poly([(-0.16, -0.44), (0.0, -0.6), (0.16, -0.44), (0.1, -0.42), (0.0, -0.5), (-0.1, -0.42)], _pha(mau, 0.7))
    if pk == "ca_vat":
        poly([(-0.05, -0.53), (0.05, -0.53), (0.08, -0.85), (0.0, -0.95), (-0.08, -0.85)], _pha(mau, 0.45, den=True))
    # tai
    ell(-0.31, 0.02, 0.11, 0.17, da_toi)
    ell(0.31, 0.02, 0.11, 0.17, da_toi)
    # đầu
    ell(0.0, 0.04, 0.62, 0.76, da)
    # tóc phía trước
    if toc == "ngan":
        bez([("M", (-0.34, 0.0)), ("C", (-0.44, 0.7), (0.44, 0.7), (0.34, 0.0)),
             ("L", (0.31, 0.18)), ("C", (0.2, 0.3), (-0.05, 0.28), (-0.31, 0.2))], TOC_MAU)
    elif toc == "re_ngoi":
        bez([("M", (-0.34, 0.0)), ("C", (-0.44, 0.72), (0.44, 0.72), (0.34, 0.0)),
             ("L", (0.31, 0.2)), ("C", (0.2, 0.33), (0.05, 0.37), (-0.06, 0.3)),
             ("C", (-0.15, 0.26), (-0.26, 0.24), (-0.31, 0.16))], TOC_MAU)
    else:  # bob, dai, buoi: mái che trán lệch
        bez([("M", (-0.35, 0.0)), ("C", (-0.44, 0.72), (0.44, 0.72), (0.35, 0.0)),
             ("L", (0.31, 0.18)), ("C", (0.12, 0.33), (-0.12, 0.24), (-0.3, 0.12))], TOC_MAU)
        if toc == "buoi":
            add(Circle(T(0.0, 0.56), r * 0.16 * K, fc=TOC_MAU))
    # lông mày
    for s in (-1, 1):
        line([(s * 0.18, 0.17), (s * 0.12, 0.19), (s * 0.06, 0.17)], TOC_MAU, lw_net * 1.1)
    # mắt
    for s in (-1, 1):
        ell(s * 0.12, 0.06, 0.075, 0.095, "#1F2937")
        add(Circle(T(s * 0.12 + 0.015, 0.075), r * 0.016 * K, fc="#FFFFFF"))
    # má hồng
    for s in (-1, 1):
        e = Ellipse(T(s * 0.19, -0.07), 0.12 * r * K, 0.07 * r * K, fc="#F28B82", alpha=0.35)
        add(e)
    # mũi
    line([(0.0, 0.0), (-0.02, -0.06), (0.015, -0.07)], da_toi, lw_net)
    # miệng cười
    t = np.linspace(np.pi * 1.15, np.pi * 1.85, 20)
    line([(0.1 * np.cos(a), -0.12 + 0.07 * np.sin(a) + 0.03) for a in t], "#9F3A3A", lw_net * 1.2)
    # phụ kiện
    if pk == "kinh":
        for s in (-1, 1):
            add(Circle(T(s * 0.12, 0.06), r * 0.088 * K, fc="#FFFFFF", alpha=0.18))
            add(Circle(T(s * 0.12, 0.06), r * 0.088 * K, fc="none", ec="#334155", lw=lw_net * 0.8))
        line([(-0.033, 0.07), (0.033, 0.07)], "#334155", lw_net * 0.8)
    elif pk == "tai_nghe":
        t = np.linspace(0, np.pi, 30)
        line([(0.36 * np.cos(a), 0.06 + 0.46 * np.sin(a)) for a in t], "#1F2937", lw_net * 2.2)
        for s in (-1, 1):
            add(FancyBboxPatch(T(s * 0.36 - 0.06, 0.12), 0.12 * r * K, 0.2 * r * K,
                               boxstyle="round,pad=0,rounding_size={}".format(0.05 * r), fc="#1F2937"))
        line([(-0.36, -0.05), (-0.3, -0.2), (-0.12, -0.2)], "#1F2937", lw_net * 1.2)
        add(Circle(T(-0.1, -0.2), r * 0.03 * K, fc="#1F2937"))


def _avatar(ax, cx, cy, r, mau, spec, vien="#FFFFFF"):
    ax.add_patch(Circle((cx + 6, cy + 14), r * 1.08, fc="#0F172A", alpha=0.10, zorder=5))
    ax.add_patch(Circle((cx, cy), r * 1.08, fc=vien, zorder=5.5))
    anh = spec.get("anh")
    if anh and os.path.exists(str(anh)):
        try:
            _avatar_anh(ax, cx, cy, r, anh)
            return "anh"
        except Exception:
            pass
    _avatar_ve(ax, cx, cy, r, mau, spec)
    return "ve"


def _chu_cai(ten):
    w = [x for x in str(ten).split() if x]
    return (w[-1][0] if w else "?").upper()


# ---------------------------------------------------------------- bố cục
def _ve(data, s):
    ns_list = data["nhan_su"]
    n = len(ns_list)
    LE, KHE = 120, 64
    col_w = (W - 2 * LE - (n - 1) * KHE) / n
    PAD = 40
    F_TEN, F_CD, F_TC, F_NSF = 34 * s, 16 * s, 15 * s, 13 * s
    F_MA, F_BD, F_CN, F_NH = 14 * s, 21 * s, 14 * s, 13 * s
    R_AV = min(150 * s, col_w * 0.2)
    xa_off = 96
    wa = col_w - xa_off
    rong_ag = wa - 2 * PAD

    # chuẩn bị chữ nhân sự, tính chiều cao thẻ
    ns_txt, h_ns = [], 0
    for ns in ns_list:
        cd = _ngat(ns["chuc_danh"], col_w - 2 * PAD, F_CD, 2)
        tc = _ngat("“{}”".format(ns.get("tinh_cach", "")), col_w - 2 * PAD, F_TC, 2)
        h = (R_AV * 0.9 + R_AV + 30 + _lh(F_TEN) + _lh(F_CD) * (cd.count("\n") + 1) + 18
             + _lh(F_TC) * (tc.count("\n") + 1) + 30 + F_NSF * PX * 2.0 + PAD)
        ns_txt.append((cd, tc))
        h_ns = max(h_ns, h)
    ag_txt, h_ag = {}, 0
    for ns in ns_list:
        for a in ns["agents"]:
            bd = _ngat(a["biet_danh"], rong_ag, F_BD, 1)
            cn = _ngat(a["chuc_nang"], rong_ag, F_CN, 2)
            nh = _ngat("Nhịp: {}".format(a.get("nhip", "")), rong_ag, F_NH, 1)
            h_hang = F_MA * PX * 2.1
            h = PAD + h_hang + 14 + _lh(F_BD) + _lh(F_CN) * (cn.count("\n") + 1) + 12 + _lh(F_NH) * 2 + PAD - 10
            ag_txt[id(a)] = (bd, cn, nh, h_hang)
            h_ag = max(h_ag, h)
    KHE_AG = 40
    max_ag = max(len(ns["agents"]) for ns in ns_list)
    Y_CHU, H_CHU = 330, 270 * max(1.0, s)
    Y_NS = Y_CHU + H_CHU + 210
    Y_AG0 = Y_NS + h_ns + 80
    chi_dau = bool(data.get("chi_phan_dau"))  # True: chỉ vẽ Sếp + thẻ Nhân sự (ảnh gọn để chèn slide)
    H = int(Y_NS + h_ns + 200) if chi_dau else int(Y_AG0 + max_ag * (h_ag + KHE_AG) + 190)

    fig = plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.axis("off")
    fig.patch.set_facecolor(NEN)
    kiem, nguon_anh = [], []

    tong_gio = sum(a.get("tiet_kiem", 0) for ns in ns_list for a in ns["agents"])
    so_ag = sum(len(ns["agents"]) for ns in ns_list)
    ax.text(LE, 118, "SƠ ĐỒ ĐỘI NHÂN SỰ AI", fontsize=34, fontweight="bold", color=CHU, va="center")
    ax.text(LE, 200, "{} Nhân sự · {} Agent · tiết kiệm {} giờ mỗi tháng".format(n, so_ag, tong_gio),
            fontsize=17, color=CHU_PHU, va="center")
    x_r = W - LE
    for k in ("DE_SAU", "TUAN_SAU", "LAM_NGAY"):
        nh = NHAN[k]
        w_n = len(nh[0]) * 13 * PX * 0.64 + 40
        x_r -= w_n
        _pill(ax, x_r, 160, nh[0], nh[1], nh[2], 13)
        x_r -= 16

    # thẻ sếp
    chu = data["chu"]
    dx = chu.get("danh_xung", "Sếp")
    ten_sep = "{} {}".format(dx, chu["ten"]).strip()
    w_chu = 1500 * max(1.0, s)
    x_chu = (W - w_chu) / 2
    _bong(ax, x_chu, Y_CHU, w_chu, H_CHU, 44)
    _the(ax, x_chu, Y_CHU, w_chu, H_CHU, "#111827", bo=44)
    sb = max(1.0, s)
    r_s = 88 * sb
    cxs, cys = x_chu + 60 + r_s, Y_CHU + H_CHU / 2
    if chu.get("anh") and os.path.exists(str(chu["anh"])):
        _avatar(ax, cxs, cys, r_s, "#334155", {"anh": chu["anh"]}, vien="#FACC15")
    else:
        ax.add_patch(Circle((cxs, cys), r_s * 1.08, fc="#FACC15", zorder=5))
        ax.add_patch(Circle((cxs, cys), r_s, fc="#1F2937", zorder=6))
        ax.text(cxs, cys, _chu_cai(chu["ten"]), ha="center", va="center", fontsize=40 * sb, fontweight="bold",
                color="#FACC15", zorder=7)
    tx = cxs + r_s + 50
    ax.text(tx, Y_CHU + H_CHU / 2 - 78 * sb, "NGƯỜI GIAO VIỆC", fontsize=12 * sb, fontweight="bold", color="#FACC15", va="center", zorder=4)
    t1 = ax.text(tx, Y_CHU + H_CHU / 2 - 6 * sb, ten_sep, fontsize=28 * sb, fontweight="bold", color="white", va="center", zorder=4)
    t2 = ax.text(tx, Y_CHU + H_CHU / 2 + 66 * sb, " · ".join(x for x in (chu.get("vi_tri", ""), chu.get("cong_ty", "")) if x),
                 fontsize=15 * sb, color="#CBD5E1", va="center", zorder=4)
    kiem += [(t1, (x_chu, Y_CHU, x_chu + w_chu, Y_CHU + H_CHU)), (t2, (x_chu, Y_CHU, x_chu + w_chu, Y_CHU + H_CHU))]

    # đường nối sếp → nhân sự
    y_bus = Y_CHU + H_CHU + 100
    tam = [LE + i * (col_w + KHE) + col_w / 2 for i in range(n)]
    ax.plot([W / 2, W / 2], [Y_CHU + H_CHU, y_bus], color=DUONG, lw=6, solid_capstyle="round", zorder=1)
    if n > 1:
        ax.plot([tam[0], tam[-1]], [y_bus, y_bus], color=DUONG, lw=6, solid_capstyle="round", zorder=1)
    for c in tam:
        ax.plot([c, c], [y_bus, Y_NS + 10], color=DUONG, lw=6, solid_capstyle="round", zorder=1)

    for i, ns in enumerate(ns_list):
        mau = ns.get("mau") or MAU_NHAN_SU[i % len(MAU_NHAN_SU)]
        nhat = _pha(mau, 0.9)
        x0 = LE + i * (col_w + KHE)
        cxc = x0 + col_w / 2
        cd, tc = ns_txt[i]
        khung = (x0, Y_NS, x0 + col_w, Y_NS + h_ns)
        _bong(ax, x0, Y_NS, col_w, h_ns, 40)
        _the(ax, x0, Y_NS, col_w, h_ns, "#FFFFFF", bo=40)
        # dải màu đầu thẻ
        band = R_AV * 0.9 + 20
        ax.add_patch(FancyBboxPatch((x0, Y_NS), col_w, band + 40, boxstyle="round,pad=0,rounding_size=40",
                                    fc=mau, ec="none", zorder=2.1))
        ax.add_patch(plt.Rectangle((x0, Y_NS + band), col_w, 40, fc="#FFFFFF", ec="none", zorder=2.2))
        cy_av = Y_NS + band
        nguon_anh.append(_avatar(ax, cxc, cy_av, R_AV, mau, ns))
        y = cy_av + R_AV + 30
        t1 = ax.text(cxc, y, ns["ten"], fontsize=F_TEN, fontweight="bold", color=CHU, ha="center", va="top", zorder=4)
        y += _lh(F_TEN)
        t2 = ax.text(cxc, y, cd, fontsize=F_CD, fontweight="bold", color=mau, ha="center", va="top", zorder=4,
                     linespacing=1.2)
        y += _lh(F_CD) * (cd.count("\n") + 1) + 18
        t3 = ax.text(cxc, y, tc, fontsize=F_TC, style="italic", color=CHU_PHU, ha="center", va="top", zorder=4,
                     linespacing=1.2)
        gio_ns = sum(a.get("tiet_kiem", 0) for a in ns["agents"])
        st = "{} Agent · tiết kiệm {} giờ/tháng".format(len(ns["agents"]), gio_ns)
        w_st = len(st) * F_NSF * PX * 0.6 + 56
        h_st = F_NSF * PX * 2.0
        y_st = Y_NS + h_ns - PAD - h_st
        _the(ax, cxc - w_st / 2, y_st, w_st, h_st, nhat, bo=h_st / 2, z=3)
        t4 = ax.text(cxc, y_st + h_st / 2, st, fontsize=F_NSF, fontweight="bold", color=_pha(mau, 0.25, den=True),
                     ha="center", va="center", zorder=4)
        kiem += [(t, khung) for t in (t1, t2, t3, t4)]

        # agent
        x_truc = x0 + 48
        agents = [] if chi_dau else sorted(ns["agents"], key=lambda a: a.get("hang", 99))
        if agents:
            y_cuoi = Y_AG0 + (len(agents) - 1) * (h_ag + KHE_AG) + h_ag / 2
            ax.plot([x_truc, x_truc], [Y_NS + h_ns, y_cuoi], color=mau, lw=6, solid_capstyle="round", zorder=1)
        for j, a in enumerate(agents):
            bd, cn, nh, h_hang = ag_txt[id(a)]
            ya = Y_AG0 + j * (h_ag + KHE_AG)
            xa = x0 + xa_off
            ax.plot([x_truc, xa], [ya + h_ag / 2, ya + h_ag / 2], color=mau, lw=6, solid_capstyle="round", zorder=1)
            lam_ngay = a.get("xep_loai") == "LAM_NGAY"
            _bong(ax, xa, ya, wa, h_ag, 28)
            _the(ax, xa, ya, wa, h_ag, "#FFFFFF", vien=mau, lw=7 if lam_ngay else 2.5, bo=28)
            khung_a = (xa, ya, xa + wa, ya + h_ag)
            y_hang = ya + PAD + h_hang / 2
            w_hg = _pill(ax, xa + PAD, y_hang, "#{}".format(a.get("hang", "")), mau, "white", F_MA)
            tma = ax.text(xa + PAD + w_hg + 18, y_hang, a.get("ma", ""), fontsize=F_MA, color=mau,
                          fontweight="bold", va="center", zorder=4)
            nhn = NHAN.get(a.get("xep_loai", "DE_SAU"), NHAN["DE_SAU"])
            co_n = F_NH * 0.92
            w_n = len(nhn[0]) * co_n * PX * 0.64 + 40
            w_c = len("ĐÃ CÀI") * co_n * PX * 0.64 + 40
            cho = wa - 2 * PAD - w_hg - 18 - len(a.get("ma", "")) * F_MA * PX * 0.7 - 24
            nhan_ve = [nhn]
            if a.get("da_cai"):
                nhan_ve = [nhn, ("ĐÃ CÀI", "#16A34A", "white")] if w_n + 14 + w_c <= cho else [("ĐÃ CÀI", "#16A34A", "white")]
            x_phai = xa + wa - PAD
            for nh_ in nhan_ve:
                w_ = len(nh_[0]) * co_n * PX * 0.64 + 40
                x_phai -= w_
                _pill(ax, x_phai, y_hang, nh_[0], nh_[1], nh_[2], co_n)
                x_phai -= 14
            y = ya + PAD + h_hang + 14
            ta = ax.text(xa + PAD, y, bd, fontsize=F_BD, fontweight="bold", color=CHU, va="top", zorder=4)
            y += _lh(F_BD)
            tb = ax.text(xa + PAD, y, cn, fontsize=F_CN, color=CHU_PHU, va="top", zorder=4, linespacing=1.2)
            tc_ = ax.text(xa + PAD, ya + h_ag - PAD + 10 - _lh(F_NH), nh, fontsize=F_NH, color=mau,
                          fontweight="bold", va="bottom", zorder=4)
            td = ax.text(xa + PAD, ya + h_ag - PAD + 10, "Tiết kiệm {} giờ/tháng".format(a.get("tiet_kiem", 0)),
                         fontsize=F_NH, color=CHU, fontweight="bold", va="bottom", zorder=4)
            kiem += [(t, khung_a) for t in (tma, ta, tb, tc_, td)]

    ax.text(LE, H - 85, "Sơ đồ Nhân sự AI · {} · {}".format(ten_sep, data.get("ngay", "")),
            fontsize=13, color=CHU_PHU, va="center")
    ax.text(W - LE, H - 85, "#Hạng xếp theo điểm hiệu quả: tiết kiệm thời gian · tác động mục tiêu · dễ triển khai · an toàn",
            fontsize=12, color=CHU_PHU, va="center", ha="right")
    fig._bo_cuc = {"Y_CHU": Y_CHU, "Y_NS": Y_NS, "h_ns": h_ns, "Y_AG0": Y_AG0, "h_ag": h_ag, "H": H}
    return fig, ax, kiem, nguon_anh


def _tran(fig, ax, kiem):
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    inv = ax.transData.inverted()
    loi = 0
    for t, (x0, y0, x1, y1) in kiem:
        bb = t.get_window_extent(renderer=r)
        (ax0, ay1), (ax1, ay0) = inv.transform((bb.x0, bb.y0)), inv.transform((bb.x1, bb.y1))
        if ax0 < x0 - 2 or ax1 > x1 + 2 or ay0 < y0 - 2 or ay1 > y1 + 2:
            loi += 1
    return loi


def ve_so_do(data, ten_file="So-do-Nhan-su-AI"):
    font = _chon_font()
    plt.rcParams["font.family"] = font
    s0 = {1: 1.0, 2: 1.0, 3: 1.0, 4: 0.9}.get(len(data["nhan_su"]), 0.8)
    for s in (s0, s0 * 0.92, s0 * 0.85, s0 * 0.78):
        fig, ax, kiem, nguon = _ve(data, s)
        loi = _tran(fig, ax, kiem)
        if loi == 0:
            break
        plt.close(fig)
    png, pdf = ten_file + ".png", ten_file + ".pdf"
    fig.savefig(png, dpi=DPI, facecolor=NEN)
    fig.savefig(pdf, facecolor=NEN)
    plt.close(fig)
    print("Font: {} | Tỷ lệ chữ: {} | Ô chữ tràn: {} | Chân dung: {}".format(
        font, round(s, 2), loi, ", ".join("{}={}".format(ns["ten"], g) for ns, g in zip(data["nhan_su"], nguon))))
    print("Đã xuất:", png, "và", pdf)
    return png, pdf


DATA_MAU = {
    "chu": {"danh_xung": "Sếp", "ten": "Nguyễn Thu Hà", "vi_tri": "Trưởng phòng Kinh doanh", "cong_ty": "Công ty Hưng Thịnh"},
    "ngay": "22/11/2026",
    "nhan_su": [
        {"ten": "Lê Minh", "chuc_danh": "Trợ lý Số liệu", "tinh_cach": "Con số luôn đúng, luôn đúng giờ",
         "gioi": "nam", "toc": "re_ngoi", "phu_kien": "kinh", "da": 1, "anh": None,
         "agents": [
             {"hang": 1, "ma": "A01", "biet_danh": "Lê Doanh Số", "chuc_nang": "Tổng hợp báo cáo doanh số tuần",
              "nhip": "Thứ Hai 7:30", "tiet_kiem": 8, "xep_loai": "LAM_NGAY", "da_cai": False},
             {"hang": 5, "ma": "A05", "biet_danh": "Lê Công Nợ", "chuc_nang": "Rà công nợ quá hạn, soạn tin nhắc",
              "nhip": "Thứ Sáu 15:00", "tiet_kiem": 4, "xep_loai": "TUAN_SAU"},
             {"hang": 8, "ma": "A08", "biet_danh": "Lê Báo Cáo", "chuc_nang": "Báo cáo tháng gửi Giám đốc",
              "nhip": "Ngày 28 hằng tháng", "tiet_kiem": 3, "xep_loai": "DE_SAU"}]},
        {"ten": "Phạm Tâm", "chuc_danh": "Trưởng ca Chăm sóc Khách", "tinh_cach": "Không để khách nào bị quên",
         "gioi": "nu", "toc": "bob", "phu_kien": "tai_nghe", "da": 0, "anh": None,
         "agents": [
             {"hang": 2, "ma": "A02", "biet_danh": "Phạm Nhắc Hẹn", "chuc_nang": "Soạn sẵn tin follow-up khách mỗi sáng",
              "nhip": "Hằng ngày 8:00", "tiet_kiem": 10, "xep_loai": "LAM_NGAY"},
             {"hang": 4, "ma": "A04", "biet_danh": "Phạm Hồ Sơ", "chuc_nang": "Cập nhật hồ sơ khách sau mỗi buổi gặp",
              "nhip": "Khi phát sinh", "tiet_kiem": 5, "xep_loai": "TUAN_SAU"},
             {"hang": 7, "ma": "A07", "biet_danh": "Phạm Phản Hồi", "chuc_nang": "Tổng hợp phản hồi khách trong tuần",
              "nhip": "Thứ Năm 16:00", "tiet_kiem": 2, "xep_loai": "DE_SAU"}]},
        {"ten": "Trần Lộc", "chuc_danh": "Thư ký Bán hàng", "tinh_cach": "Báo giá đi trước đối thủ một bước",
         "gioi": "nam", "toc": "ngan", "phu_kien": "ca_vat", "da": 2, "anh": None,
         "agents": [
             {"hang": 3, "ma": "A03", "biet_danh": "Trần Báo Giá", "chuc_nang": "Soạn báo giá theo mẫu công ty",
              "nhip": "Khi có yêu cầu", "tiet_kiem": 9, "xep_loai": "LAM_NGAY"},
             {"hang": 6, "ma": "A06", "biet_danh": "Trần Đối Thủ", "chuc_nang": "Bản tin giá và khuyến mãi đối thủ",
              "nhip": "Thứ Tư 9:00", "tiet_kiem": 3, "xep_loai": "TUAN_SAU"}]},
    ],
}

if __name__ == "__main__" and sys.argv and str(sys.argv[0]).endswith("ve_so_do.py"):
    ve_so_do(DATA_MAU, "So-do-Nhan-su-AI_MAU")  # chỉ chạy mẫu khi gọi trực tiếp file, không chạy khi exec()
