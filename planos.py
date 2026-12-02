# -*- coding: utf-8 -*-
"""Juego de planos A3 de la PiConsole 6 (matplotlib -> PDF)."""
import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Circle, FancyArrowPatch
from matplotlib.backends.backend_pdf import PdfPages

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import parametros as P

OUT = os.path.join(HERE, "salida")
os.makedirs(OUT, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 7,
    "pdf.fonttype": 42,
    "axes.linewidth": 0.4,
})

PW, PH = 420.0, 297.0
INK = "#111111"
GREY = "#666666"
WOOD = "#efe7d6"
HATCH_C = "#8a7a5a"
TOTAL = 8


# ------------------------------------------------------------------ hoja
class Sheet:
    def __init__(self, titulo, subtitulo, hoja, escala="—", material="MDF 18 mm"):
        self.fig = plt.figure(figsize=(PW / 25.4, PH / 25.4))
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        self.ax.set_xlim(0, PW)
        self.ax.set_ylim(0, PH)
        self.ax.set_aspect("equal")
        self.ax.axis("off")
        self.ax.add_patch(Rectangle((8, 8), PW - 16, PH - 16, fill=False, lw=0.9, ec=INK))
        self.ax.add_patch(Rectangle((11, 11), PW - 22, PH - 22, fill=False, lw=0.4, ec=INK))
        self.ax.text(16, PH - 18, "PiConsole 6", fontsize=11, weight="bold", color=INK)
        self.ax.text(16, PH - 24,
                     "Reproductor de sobremesa  ·  Raspberry Pi 5 + DigiAMP+ + Touch Display 2",
                     fontsize=6.5, color=GREY)
        self.ax.plot([16, PW - 16], [PH - 27, PH - 27], lw=0.5, color=INK)
        self.ax.text(16, PH - 34, titulo, fontsize=9, weight="bold", color=INK)
        if subtitulo:
            self.ax.text(16, PH - 39, subtitulo, fontsize=6.5, color=GREY)
        self.cajetin(hoja, escala, material)

    def cajetin(self, hoja, escala, material):
        ax = self.ax
        x0, y0, w, h = PW - 190, 11, 179, 40
        ax.add_patch(Rectangle((x0, y0), w, h, fill=False, lw=0.6, ec=INK))
        for yy in (y0 + 10, y0 + 20, y0 + 30):
            ax.plot([x0, x0 + w], [yy, yy], lw=0.3, color=INK)
        ax.plot([x0 + 100, x0 + 100], [y0, y0 + 40], lw=0.3, color=INK)
        ax.plot([x0 + 140, x0 + 140], [y0 + 20, y0 + 40], lw=0.3, color=INK)
        ax.text(x0 + 2, y0 + 32, "PROYECTO", fontsize=4.5, color=GREY)
        ax.text(x0 + 2, y0 + 23, "PiConsole 6", fontsize=7, weight="bold")
        ax.text(x0 + 2, y0 + 12, "Mueble acústico 560 × 340 × 210 mm", fontsize=5.2)
        ax.text(x0 + 102, y0 + 32, "ESCALA", fontsize=4.5, color=GREY)
        ax.text(x0 + 102, y0 + 23, escala, fontsize=7)
        ax.text(x0 + 142, y0 + 32, "MATERIAL", fontsize=4.5, color=GREY)
        ax.text(x0 + 142, y0 + 23, material, fontsize=6)
        ax.text(x0 + 102, y0 + 12, "Fecha: 02/12/2026", fontsize=5.2)
        ax.text(x0 + 142, y0 + 12, f"Hoja {hoja} / {TOTAL}", fontsize=6, weight="bold")
        ax.text(x0 + 2, y0 + 3, "Cotas en mm · Tolerancia ±0,5 mm · No escala", fontsize=4.8, color=GREY)

    def save(self, pdf):
        pdf.savefig(self.fig)
        plt.close(self.fig)


# ------------------------------------------------------------------ vista
class View:
    def __init__(self, sheet, ox, oy, s=1.0):
        self.ax = sheet.ax
        self.ox, self.oy, self.s = ox, oy, s

    @classmethod
    def centered(cls, sheet, left, bottom, s, w):
        return cls(sheet, left + w * s / 2, bottom, s)

    def P(self, x, y):
        return (self.ox + x * self.s, self.oy + y * self.s)

    def line(self, x1, y1, x2, y2, **kw):
        kw.setdefault("lw", 0.5)
        kw.setdefault("color", INK)
        a = self.P(x1, y1); b = self.P(x2, y2)
        self.ax.plot([a[0], b[0]], [a[1], b[1]], **kw)

    def poly(self, pts, **kw):
        kw.setdefault("lw", 0.5)
        kw.setdefault("color", INK)
        self.ax.add_patch(Polygon([self.P(*p) for p in pts], closed=True, fill=False, **kw))

    def rect(self, x, y, w, h, **kw):
        self.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], **kw)

    def fillrect(self, x, y, w, h, fc=WOOD, ec=INK, hatch=None, lw=0.5):
        self.ax.add_patch(Rectangle(self.P(x, y), w * self.s, h * self.s, facecolor=fc,
                                    edgecolor=ec, lw=lw, hatch=hatch, zorder=0.5))

    def circle(self, x, y, r, **kw):
        kw.setdefault("lw", 0.5)
        kw.setdefault("color", INK)
        self.ax.add_patch(Circle(self.P(x, y), r * self.s, fill=False, **kw))

    def cross(self, x, y, r=6):
        self.line(x - r, y, x + r, y, lw=0.35, color=GREY, ls="-.")
        self.line(x, y - r, x, y + r, lw=0.35, color=GREY, ls="-.")

    def text(self, x, y, s, fs=5.2, **kw):
        self.ax.text(*self.P(x, y), s, fontsize=fs, ha=kw.pop("ha", "center"),
                     va=kw.pop("va", "center"), **kw)

    # --- cotas ---
    def dim_h(self, x1, x2, y, text=None, yref=None, side=1, fs=6.0):
        a = self.P(x1, y); b = self.P(x2, y)
        if yref is not None:
            d = 1 if y >= yref else -1
            for xx in (x1, x2):
                p = self.P(xx, yref); q = self.P(xx, y + 3 * d)
                self.ax.plot([p[0], q[0]], [p[1], q[1]], lw=0.3, color=INK)
        ar = FancyArrowPatch(a, b, arrowstyle="<|-|>", mutation_scale=5,
                             lw=0.4, color=INK, shrinkA=0, shrinkB=0)
        self.ax.add_patch(ar)
        t = text if text is not None else fmt(abs(x2 - x1))
        self.ax.text((a[0] + b[0]) / 2, a[1] + 1.3 * side, t, ha="center",
                     va="bottom" if side > 0 else "top", fontsize=fs,
                     bbox=dict(fc="white", ec="none", pad=0.3))

    def dim_v(self, x, y1, y2, text=None, xref=None, side=1, fs=6.0):
        a = self.P(x, y1); b = self.P(x, y2)
        if xref is not None:
            d = 1 if x >= xref else -1
            for yy in (y1, y2):
                p = self.P(xref, yy); q = self.P(x + 3 * d, yy)
                self.ax.plot([p[0], q[0]], [p[1], q[1]], lw=0.3, color=INK)
        ar = FancyArrowPatch(a, b, arrowstyle="<|-|>", mutation_scale=5,
                             lw=0.4, color=INK, shrinkA=0, shrinkB=0)
        self.ax.add_patch(ar)
        t = text if text is not None else fmt(abs(y2 - y1))
        self.ax.text(a[0] + 1.3 * side, (a[1] + b[1]) / 2, t, ha="left" if side > 0 else "right",
                     va="center", rotation=90, fontsize=fs,
                     bbox=dict(fc="white", ec="none", pad=0.3))

    def leader(self, x, y, tx, ty, text, fs=5.6, ha=None):
        a = self.P(x, y); b = self.P(tx, ty)
        self.ax.annotate("", xy=a, xytext=b,
                         arrowprops=dict(arrowstyle="-|>", lw=0.4, color=INK,
                                         mutation_scale=5, shrinkA=0, shrinkB=0))
        if ha is None:
            ha = "left" if tx >= x else "right"
        self.ax.text(b[0] + (1.2 if ha == "left" else -1.2), b[1], text, fontsize=fs,
                     ha=ha, va="center")


def fmt(v):
    if abs(v - round(v)) < 0.05:
        return f"{v:.0f}"
    return f"{v:.1f}".replace(".", ",")


def nota(ax, x, y, lines, title=None, fs=5.8):
    if title:
        ax.text(x, y, title, fontsize=6.8, weight="bold", color=INK)
        y -= 5.5
    for ln in lines:
        ax.text(x, y, ln, fontsize=fs, color=INK, va="top")
        y -= fs * 0.60


def tabla(ax, x, y, cols, rows, widths, fs=5.5, rh=6.0):
    tot = sum(widths)
    ax.add_patch(Rectangle((x, y - rh * (len(rows) + 1)), tot, rh * (len(rows) + 1),
                           fill=False, lw=0.5, ec=INK))
    yy = y
    xx = x
    for c, w in zip(cols, widths):
        ax.add_patch(Rectangle((xx, yy - rh), w, rh, facecolor="#ececec", ec=INK, lw=0.4))
        ax.text(xx + 1.2, yy - rh / 2, c, fontsize=fs, va="center", weight="bold")
        xx += w
    yy -= rh
    for r in rows:
        xx = x
        for v, w in zip(r, widths):
            ax.add_patch(Rectangle((xx, yy - rh), w, rh, fill=False, ec=INK, lw=0.3))
            ax.text(xx + 1.2, yy - rh / 2, str(v), fontsize=fs, va="center")
            xx += w
        yy -= rh
    return yy


# ------------------------------------------------------------------ isométrico
def iso_basis(az=34.0, el=24.0):
    a, e = np.radians(az), np.radians(el)
    d = np.array([np.cos(e) * np.sin(a), np.sin(e), -np.cos(e) * np.cos(a)])
    vd = -d
    r = np.cross([0, 1, 0], vd); r = r / np.linalg.norm(r)
    u = np.cross(vd, r)
    return d, r, u


def draw_iso(ax, cx, cy, scale, boxes, holes, screen_rect):
    d, r, u = iso_basis()

    def proj(p):
        p = np.asarray(p, float)
        return np.array([p @ r, p @ u])

    faces = []
    for (x, y, z, dx, dy, dz, col) in boxes:
        v = np.array([[x, y, z], [x + dx, y, z], [x + dx, y + dy, z], [x, y + dy, z],
                      [x, y, z + dz], [x + dx, y, z + dz],
                      [x + dx, y + dy, z + dz], [x, y + dy, z + dz]], float)
        for q in [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4),
                  (3, 7, 6, 2), (0, 4, 7, 3), (1, 2, 6, 5)]:
            pts = v[list(q)]
            n = np.cross(pts[1] - pts[0], pts[2] - pts[0])
            ln = np.linalg.norm(n)
            if ln < 1e-9:
                continue
            n = n / ln
            if n @ d <= 0.02:
                continue
            faces.append((float(np.mean(pts, axis=0) @ d), [proj(p) for p in pts], col,
                          0.50 + 0.50 * max(0.0, float(n @ d))))
    faces.sort(key=lambda t: t[0])

    allpts = [p for f in faces for p in f[1]]
    allpts += [proj([x, y, 0]) for (x, y, rr) in holes]
    allpts += [proj([screen_rect[0], screen_rect[1], 0]),
               proj([screen_rect[0] + screen_rect[2], screen_rect[1] + screen_rect[3], 0])]
    arr = np.array(allpts)
    mx, my = arr[:, 0].mean(), arr[:, 1].mean()

    def T(p):
        return (cx + (p[0] - mx) * scale, cy + (p[1] - my) * scale)

    for _, pts, col, sh in faces:
        rgb = tuple(min(1, c * sh) for c in col)
        ax.add_patch(Polygon([T(p) for p in pts], closed=True, facecolor=rgb,
                             edgecolor="#2b2b2b", lw=0.35))

    def disc(x, y, rr, col="#202020", n=44):
        pts = []
        for t in np.linspace(0, 2 * np.pi, n, endpoint=False):
            pts.append(T(proj([x + rr * np.cos(t), y + rr * np.sin(t), 0.6])))
        ax.add_patch(Polygon(pts, closed=True, facecolor=col, edgecolor="none"))

    def rectf(x, y, w, h, col="#141414", zz=0.6):
        ax.add_patch(Polygon([T(proj([x, y, zz])), T(proj([x + w, y, zz])),
                              T(proj([x + w, y + h, zz])), T(proj([x, y + h, zz]))],
                             closed=True, facecolor=col, edgecolor="none"))

    rectf(*screen_rect, zz=-P.BEZ_T - 0.4)
    for (x, y, rr) in holes:
        disc(x, y, rr)


# ================================================================== PÁGINAS
def p1(pdf):
    s = Sheet("Perspectiva general y datos de diseño", "Vista isométrica del conjunto montado", 1, "1:4")
    boxes = [
        (-P.W / 2, 0, 0, P.W, P.H, P.T, (0.85, 0.77, 0.62)),
        (-P.W / 2, 0, P.D - P.T, P.W, P.H, P.T, (0.82, 0.74, 0.60)),
        (-P.W / 2, 0, P.T, P.T, P.H, P.D - 2 * P.T, (0.86, 0.79, 0.65)),
        (P.W / 2 - P.T, 0, P.T, P.T, P.H, P.D - 2 * P.T, (0.86, 0.79, 0.65)),
        (-P.IW / 2, P.H - P.T, P.T, P.IW, P.T, P.D - 2 * P.T, (0.90, 0.83, 0.69)),
        (-P.IW / 2, 0, P.T, P.IW, P.T, P.D - 2 * P.T, (0.80, 0.72, 0.58)),
        (-P.BEZ_OW / 2, P.SCR_CY - P.BEZ_OH / 2, -P.BEZ_T, P.BEZ_OW, P.BEZ_OH, P.BEZ_T,
         (0.88, 0.80, 0.64)),
    ]
    holes = []
    for sg in (1, -1):
        holes.append((sg * (P.X_L + P.WOOF.get("dx", 0)), P.WOOF["y"], P.WOOF["cut"] / 2))
        holes.append((sg * (P.X_L + P.MID["dx"]), P.MID["y"], P.MID["cut"] / 2))
        holes.append((sg * (P.X_L + P.TWE["dx"]), P.TWE["y"], P.TWE["cut"] / 2))
    draw_iso(s.ax, 140, 148, 0.30, boxes, holes,
             (-P.BEZ_IW / 2, P.SCR_CY - P.BEZ_IH / 2, P.BEZ_IW, P.BEZ_IH))

    ax = s.ax
    ax.text(292, 252, "FICHA TÉCNICA", fontsize=8, weight="bold")
    ax.plot([292, 404], [249, 249], lw=0.5, color=INK)
    datos = [
        ("Dimensiones exteriores", "560 × 340 × 210 mm"),
        ("Volumen exterior", "40,0 L"),
        ("Material", "MDF 18 mm (12 mm refuerzos)"),
        ("Peso estimado", "≈ 10,2 kg vacío"),
        ("Cámaras acústicas", "2 × 7,6 L netos, separadas"),
        ("Afinación bass-reflex", f"{P.FB:.0f} Hz · puerto Ø{P.PORT_D:.0f} × {P.PORT_L:.0f}"),
        ("Altavoces", "3 vías: 12 + 8 + 5 cm"),
        ("Amplificación", "DigiAMP+ 2 × 35 W"),
        ("Procesado", "Raspberry Pi 5 8 GB + CamillaDSP"),
        ("Pantalla", "Touch Display 2, 7\""),
    ]
    yy = 242
    for k, v in datos:
        ax.text(292, yy, k, fontsize=6.0, color=GREY)
        ax.text(292, yy - 4.4, v, fontsize=6.6, weight="bold")
        yy -= 11.0

    nota(ax, 292, 122, [
        "• Cámaras selladas con puerto trasero sintonizado.",
        "• Trasero desmontable con 16 tornillos M4.",
        "• Electrónica en compartimento central ventilado.",
        "• Todos los mecanizados están en los DXF.",
        "• Filtro pasivo de 3 vías incluido (hoja 8).",
    ], title="CONCEPTO", fs=5.8)
    s.save(pdf)


def p2(pdf):
    s = Sheet("Alzado frontal", "Cara anterior con el bisel montado", 2, "1:2,5")
    v = View.centered(s, 25, 80, 0.45, P.W)
    v.fillrect(-P.W / 2, 0, P.W, P.H, fc="#f4eee2")
    v.rect(-P.W / 2, 0, P.W, P.H, lw=0.7)
    v.rect(-P.BEZ_OW / 2, P.SCR_CY - P.BEZ_OH / 2, P.BEZ_OW, P.BEZ_OH, lw=0.5, ls="--")
    v.rect(-P.OPEN_W / 2, P.SCR_CY - P.OPEN_H / 2, P.OPEN_W, P.OPEN_H, lw=0.4, ls=":")
    v.rect(-P.BEZ_IW / 2, P.SCR_CY - P.BEZ_IH / 2, P.BEZ_IW, P.BEZ_IH, lw=0.7)
    for sg in (1, -1):
        for d, key in ((P.WOOF, "woof"), (P.MID, "mid"), (P.TWE, "twe")):
            x = sg * (P.X_L + d.get("dx", 0))
            v.circle(x, d["y"], d["cut"] / 2, lw=0.7)
            v.circle(x, d["y"], d["od"] / 2, lw=0.3, ls=":")
            v.cross(x, d["y"], 11)
            v.text(x, d["y"] - d["cut"] / 2 - 8, f"Ø{d['cut']:.0f}", fs=4.8)
    v.line(0, -10, 0, P.H + 8, lw=0.3, color=GREY, ls="-.")
    v.line(-P.W / 2 - 8, P.SCR_CY, P.W / 2 + 8, P.SCR_CY, lw=0.3, color=GREY, ls="-.")

    v.dim_h(-P.W / 2, P.W / 2, -20, yref=0)
    v.dim_v(-P.W / 2 - 16, 0, P.H, xref=-P.W / 2)
    v.dim_h(-P.OPEN_W / 2, P.OPEN_W / 2, 292, yref=P.SCR_CY + P.OPEN_H / 2)
    v.dim_v(P.OPEN_W / 2 + 24, P.SCR_CY - P.OPEN_H / 2, P.SCR_CY + P.OPEN_H / 2,
            xref=P.OPEN_W / 2, text="190,5")
    v.dim_h(-abs(P.X_L), abs(P.X_L), 20, yref=0, text="345")
    
    ax = s.ax
    ax.text(285, 254, "MECANIZADOS · FRONTAL F01", fontsize=7, weight="bold")
    rows = [
        ("Grave izq.", "−172,5", "111", "105", "122"),
        ("Grave der.", "+172,5", "111", "105", "122"),
        ("Medio izq.", "−202,0", "245", "72", "88"),
        ("Medio der.", "+202,0", "245", "72", "88"),
        ("Agudo izq.", "−122,0", "245", "46", "58"),
        ("Agudo der.", "+122,0", "245", "46", "58"),
        ("Ventana", "0", "170", "122×190,5", "—"),
    ]
    tabla(ax, 285, 246, ["Elemento", "X", "Y", "Ø corte", "Ø ext."],
          rows, [30, 18, 14, 24, 18], fs=5.0, rh=5.8)
    nota(ax, 285, 190, [
        "X: desde el eje vertical de la caja.",
        "Y: desde la cara inferior.",
        "",
        "Bisel Z01 fijado con 6 tornillos M4 a",
        "insertos ciegos Ø6 × 9 mm. Taladros:",
        "  (±70, 65) y (±70, 275)",
        "  (0, 65) y (0, 275)",
        "",
        "La pantalla se centra en la ventana y",
        "se calza con espuma de 10 mm por detrás",
        "para que el bisel la presione.",
        "",
        "Los Ø exteriores son de referencia:",
        "verificar con los altavoces reales",
        "antes de mecanizar.",
    ], title="NOTAS", fs=5.4)
    s.save(pdf)


def p3(pdf):
    s = Sheet("Alzado trasero", "Vista desde el interior · puertos, conexiones y ventilación", 3, "1:2,5")
    v = View.centered(s, 25, 80, 0.45, P.W)
    v.fillrect(-P.W / 2, 0, P.W, P.H, fc="#f4eee2")
    v.rect(-P.W / 2, 0, P.W, P.H, lw=0.7)
    for sg in (1, -1):
        v.circle(sg * abs(P.X_L), P.PORT_Y, P.PORT_D / 2, lw=0.8)
        v.cross(sg * abs(P.X_L), P.PORT_Y, 10)
        v.text(sg * abs(P.X_L), P.PORT_Y - 20, f"Ø{P.PORT_D:.0f}", fs=4.8)
    v.rect(-41, 33, 82, 18, lw=0.8)
    v.text(0, 24, "82 × 18", fs=4.6)
    v.circle(P.JACK_X, P.JACK_Y, P.JACK_D / 2, lw=0.8)
    v.text(P.JACK_X + 14, P.JACK_Y, "DC", fs=4.6, ha="left")
    v.rect(P.SW_X - P.SW_W / 2, P.SW_Y, P.SW_W, P.SW_H, lw=0.8)
    v.text(P.SW_X + 14, P.SW_Y + P.SW_H / 2, "ON/OFF", fs=4.6, ha="left")
    v.circle(0, 285, 19, lw=0.8)
    v.text(30, 285, "40 mm", fs=4.6, ha="left")
    for (fx, fy) in [(-16, 269), (16, 269), (-16, 301), (16, 301)]:
        v.circle(fx, fy, 2.25, lw=0.6)
    for yy in (215, 225, 235, 245, 255):
        v.rect(-22.5, yy, 45, 5, lw=0.6)
    v.text(40, 235, "salida de aire", fs=4.6, ha="left")
    for (sx, sy) in [(-230, 331), (-115, 331), (0, 331), (115, 331), (230, 331),
                     (-230, 9), (-115, 9), (0, 9), (115, 9), (230, 9),
                     (-271, 80), (-271, 170), (-271, 260),
                     (271, 80), (271, 170), (271, 260)]:
        v.circle(sx, sy, 2.25, lw=0.5)
    v.text(-230, 320, "16 × Ø4,5", fs=4.4, ha="left")

    v.dim_h(-P.W / 2, P.W / 2, -20, yref=0)
    v.dim_v(-P.W / 2 - 16, 0, P.H, xref=-P.W / 2)

    ax = s.ax
    ax.text(285, 254, "CONEXIONES EXTERIORES · F02", fontsize=7, weight="bold")
    rows = [
        ("2 × bass-reflex", "Ø40", "Y = 48"),
        ("Boca I/O Raspberry Pi", "82 × 18", "Y = 33"),
        ("Jack de alimentación", "Ø12", "X 55 · Y 40"),
        ("Interruptor general", "19 × 13", "X 55 · Y 65,5"),
        ("Ventilador", "Ø38", "X 0 · Y 285"),
        ("Ranuras de salida", "5 × 45×5", "Y 215…255"),
        ("Tornillos trasero", "16 × Ø4,5", "M4 inserto"),
    ]
    tabla(ax, 285, 246, ["Elemento", "Medida", "Posición"], rows, [42, 28, 34], fs=5.0, rh=5.8)
    nota(ax, 285, 186, [
        "Vista desde el INTERIOR: mecanizar la",
        "pieza F02 con esta cara hacia arriba.",
        "",
        "La tapa trasera es desmontable: 16",
        "tornillos M4 sobre insertos roscados",
        "en los cantos de laterales, base y tapa.",
        "",
        "Junta de espuma autoadhesiva de",
        "3 × 10 mm en todo el perímetro para",
        "garantizar el sellado de las cámaras.",
        "",
        "El ventilador se alimenta a 5 V desde",
        "el header pass-through del DigiAMP+.",
    ], title="MONTAJE", fs=5.4)
    s.save(pdf)


def p4(pdf):
    s = Sheet("Perfil y sección A-A", "Sección vertical por el eje de un altavoz de graves", 4, "1:2")
    v = View(s, 45, 78, 0.5)
    v.fillrect(0, 0, P.D, P.H, fc="#f4eee2")
    v.rect(0, 0, P.D, P.H, lw=0.7)
    v.line(P.T, 0, P.T, P.H, lw=0.3, ls="--", color=GREY)
    v.line(P.D - P.T, 0, P.D - P.T, P.H, lw=0.3, ls="--", color=GREY)
    v.line(P.D - P.T - P.PORT_L, P.PORT_Y - P.PORT_D / 2, P.D, P.PORT_Y - P.PORT_D / 2,
           lw=0.4, ls=":")
    v.line(P.D - P.T - P.PORT_L, P.PORT_Y + P.PORT_D / 2, P.D, P.PORT_Y + P.PORT_D / 2,
           lw=0.4, ls=":")
    v.line(P.D - P.T - P.PORT_L, P.PORT_Y - P.PORT_D / 2, P.D - P.T - P.PORT_L,
           P.PORT_Y + P.PORT_D / 2, lw=0.4, ls=":")
    for fx in (P.FOOT_INSET, P.D - P.FOOT_INSET):
        v.fillrect(fx - P.FOOT_D / 2, -P.FOOT_H, P.FOOT_D, P.FOOT_H, fc="#333333")
    v.dim_h(0, P.D, -20, yref=0)
    v.dim_v(-16, 0, P.H, xref=0)
    s.ax.text(*v.P(P.D / 2, -33), "PERFIL DERECHO", fontsize=6.0, ha="center", color=GREY)

    w = View(s, 200, 78, 0.5)
    hatch = "////"
    w.fillrect(0, 0, P.T, P.H, hatch=hatch)
    w.fillrect(P.D - P.T, 0, P.T, P.H, hatch=hatch)
    w.fillrect(P.T, P.H - P.T, P.D - 2 * P.T, P.T, hatch=hatch)
    w.fillrect(P.T, 0, P.D - 2 * P.T, P.T, hatch=hatch)
    w.fillrect(P.T, 174, P.D - 2 * P.T, P.T_BRACE, hatch=hatch)
    w.rect(P.D - P.T - P.PORT_L, P.PORT_Y - P.PORT_D / 2, P.PORT_L, P.PORT_D, lw=0.7)
    w.rect(P.T, P.MID["y"] - P.MID_CUP_D / 2, P.MID_CUP_L, P.MID_CUP_D, lw=0.7)
    w.rect(P.T, P.MID["y"] - P.MID_CUP_D / 2 + 3.2, P.MID_CUP_L - 3, P.MID_CUP_D - 6.4,
           lw=0.35, ls=":")
    w.rect(P.T, P.WOOF["y"] - P.WOOF["od"] / 2, P.WOOF["depth"], P.WOOF["od"], lw=0.4, ls=":")
    w.rect(P.T, P.WOOF["y"] - P.WOOF["cut"] / 2, 5, P.WOOF["cut"], lw=0.5)

    w.dim_h(0, P.D, -20, yref=0)
    w.dim_h(P.T, P.D - P.T, -8, yref=0, text="174")
    w.dim_v(-16, 0, P.H, xref=0)
    w.dim_h(P.D - P.T - P.PORT_L, P.D - P.T, 24, yref=0, text=f"{P.PORT_L:.0f}")
    w.dim_h(P.T, P.T + P.MID_CUP_L, 314, yref=P.MID["y"] + P.MID_CUP_D / 2, text=f"{P.MID_CUP_L:.0f}")
    w.text(155, 96, f"Puerto Ø{P.PORT_D:.0f} × {P.PORT_L:.0f}", fs=4.8, ha="center")
    w.line(150, 68, 150, 88, lw=0.3)
    w.text(140, 255, "Tubo PVC Ø110 × 100", fs=4.8, ha="center")
    w.line(100, 255, 122, 255, lw=0.3)
    s.ax.text(*w.P(P.D / 2, -33), "SECCIÓN A-A", fontsize=6.0, ha="center", color=GREY)

    nota(s.ax, 320, 246, [
        "Refuerzo R01/R02 de 12 mm con ventana",
        "de Ø120, encolado a los cuatro lados",
        "de la cámara a 174 mm de la base.",
        "",
        "El tubo de PVC de la caja de medios se",
        "encola al frontal por detrás del altavoz",
        "de 8 cm y queda cerrado en su extremo",
        "posterior (caja sellada para el medio).",
        "",
        "El puerto se monta desde el exterior,",
        "con su brida sobre la tapa trasera.",
        "",
        "El altavoz de graves se representa en",
        "línea de trazos: comprobar la profun-",
        "didad real del imán antes de montar.",
    ], title="SECCIÓN A-A", fs=5.2)
    s.save(pdf)


def p5(pdf):
    s = Sheet("Planta y sección B-B", "Sección horizontal a la altura de los altavoces de graves (Y = 111)", 5, "1:2,5")
    v = View.centered(s, 25, 110, 0.45, P.W)
    v.fillrect(-P.W / 2, 0, P.W, P.D, fc="#f4eee2")
    v.fillrect(-P.W / 2, 0, P.W, P.T, hatch="////")
    v.fillrect(-P.W / 2, P.D - P.T, P.W, P.T, hatch="////")
    v.fillrect(-P.W / 2, P.T, P.T, P.D - 2 * P.T, hatch="////")
    v.fillrect(P.W / 2 - P.T, P.T, P.T, P.D - 2 * P.T, hatch="////")
    for x0 in (-P.IW / 2 + P.CH_W, P.IW / 2 - P.CH_W - P.T):
        v.fillrect(x0, P.T, P.T, P.D - 2 * P.T, hatch="////")
    for sg in (1, -1):
        v.rect(sg * abs(P.X_L) - P.WOOF["od"] / 2, P.T, P.WOOF["od"], P.WOOF["depth"],
               lw=0.4, ls=":")
    v.rect(-P.PI_W / 2, P.D - P.T - P.PI_L, P.PI_W, P.PI_L, lw=0.5, ls="--")
    v.rect(-P.HAT_W / 2, P.D - P.T - P.HAT_L, P.HAT_W, P.HAT_L, lw=0.4, ls=":")

    v.dim_h(-P.IW / 2, -P.IW / 2 + P.CH_W, P.D + 16, yref=P.D, text=f"{P.CH_W:.0f}")
    v.dim_h(-P.IW / 2 + P.CH_W, -P.IW / 2 + P.CH_W + P.T, P.D + 28, yref=P.D, text=f"{P.T:.0f}")
    v.dim_h(-P.CTR_W / 2, P.CTR_W / 2, P.D + 16, yref=P.D, text=f"{P.CTR_W:.0f}")
    v.dim_h(P.IW / 2 - P.CH_W, P.IW / 2, P.D + 16, yref=P.D, text=f"{P.CH_W:.0f}")
    v.dim_h(-P.W / 2, P.W / 2, -18, yref=0)
    v.dim_v(-P.W / 2 - 14, 0, P.D, xref=-P.W / 2)
    v.leader(0, 60, 20, -44, "Compartimento electrónica")
    v.leader(-P.X_L, 60, -150, -44, "Cámara acústica izquierda")
    v.leader(0, 150, 120, -44, "Raspberry Pi + HAT")

    ax = s.ax
    ax.text(290, 250, "REPARTO INTERIOR", fontsize=7, weight="bold")
    rows = [
        ("Cámara izquierda", "179", "7,6 L netos"),
        ("Divisorio", "18", "encolado + sellado"),
        ("Central electrónica", "130", "ventilada"),
        ("Divisorio", "18", "encolado + sellado"),
        ("Cámara derecha", "179", "7,6 L netos"),
        ("Fondo interior", "174", "—"),
    ]
    tabla(ax, 290, 242, ["Zona", "Ancho", "Notas"], rows, [40, 18, 40], fs=5.0, rh=5.8)
    nota(ax, 290, 190, [
        "Los divisorios se encolan a base, tapa,",
        "frontal y trasero, y se sellan con",
        "masilla de poliuretano en todas las juntas.",
        "",
        "El paso de cables a cada cámara se hace",
        "por un taladro de Ø14 con pasamuros y",
        "sellado posterior con masilla butílica.",
        "",
        "La electrónica va sobre una bandeja de",
        "6 mm separada 10 mm de la base, con",
        "entrada de aire inferior y salida trasera.",
    ], title="ESTANQUEIDAD", fs=5.2)
    s.save(pdf)


def p6(pdf):
    s = Sheet("Despiece y lista de corte", "Todas las piezas, con medidas de corte y mecanizados", 6, "—")
    rows = [
        ("F01", "Frontal", "1", "560", "340", "18", "MDF", "Ventana + 6 alojamientos + 6 taladros"),
        ("F02", "Trasero", "1", "560", "340", "18", "MDF", "Puertos, I/O, jack, interruptor, ventilación"),
        ("L01", "Lateral izq.", "1", "340", "174", "18", "MDF", "—"),
        ("L02", "Lateral der.", "1", "340", "174", "18", "MDF", "—"),
        ("T01", "Tapa", "1", "524", "174", "18", "MDF", "—"),
        ("B01", "Base", "1", "524", "174", "18", "MDF", "5 ranuras de ventilación"),
        ("D01", "Divisorio izq.", "1", "304", "174", "18", "MDF", "Ø14 pasacables"),
        ("D02", "Divisorio der.", "1", "304", "174", "18", "MDF", "Ø14 pasacables"),
        ("R01", "Refuerzo izq.", "1", "179", "174", "12", "MDF", "Ø120"),
        ("R02", "Refuerzo der.", "1", "179", "174", "12", "MDF", "Ø120"),
        ("Z01", "Bisel", "1", "160", "230", "18", "MDF", "Ventana 112 × 180 + 6 taladros"),
    ]
    tabla(s.ax, 16, 250, ["Cod.", "Pieza", "Cant.", "Largo", "Ancho", "Esp.", "Mat.", "Mecanizados"],
          rows, [15, 34, 12, 15, 15, 11, 13, 68], fs=5.2, rh=6.2)

    # despiece sobre plancha 2440 x 1220 a 1:20
    ax = s.ax
    ax.text(16, 160, "PROPUESTA DE DESPIECE · PLANCHA 2440 × 1220 × 18 mm  (1:20)", fontsize=6.5, weight="bold")
    ox, oy, sc = 20, 58, 1 / 20.0
    ax.add_patch(Rectangle((ox, oy), 2440 * sc, 1220 * sc, fill=False, lw=0.6, ec=INK))
    oxs, oys = 250, 210          # centrado de las piezas en la plancha
    piezas = [
        (10, 10, 560, 340, "F01"), (580, 10, 560, 340, "F02"),
        (1150, 10, 340, 174, "L01"), (1500, 10, 340, 174, "L02"),
        (10, 360, 524, 174, "T01"), (544, 360, 524, 174, "B01"),
        (1078, 360, 160, 230, "Z01"), (1250, 360, 304, 174, "D01"),
        (1564, 360, 304, 174, "D02"),
        (10, 550, 179, 174, "R01"), (199, 550, 179, 174, "R02"),
    ]
    for (x, y, w, h, cod) in piezas:
        X, Y = x + oxs, y + oys
        ax.add_patch(Rectangle((ox + X * sc, oy + Y * sc), w * sc, h * sc,
                               facecolor="#efe7d6", edgecolor=INK, lw=0.5))
        ax.text(ox + (X + w / 2) * sc, oy + (Y + h / 2) * sc, cod, fontsize=4.6,
                ha="center", va="center")
    ax.text(ox, oy - 5, "Los refuerzos R01/R02 son de 12 mm: cortar de un retal.", fontsize=5.0, color=GREY)

    area18 = 2 * 560 * 340 + 2 * 340 * 174 + 2 * 524 * 174 + 2 * 304 * 174 + 160 * 230
    nota(ax, 160, 148, [
        f"Superficie de piezas 18 mm ..... {area18/1e6:.2f} m²",
        f"Superficie de piezas 12 mm ..... {2*179*174/1e6:.2f} m²",
        "Plancha: 1 × 2440 × 1220 × 18 mm",
        "Retal de 12 mm para refuerzos.",
        "",
        "Peso vacío ..................... ≈ 10,2 kg",
        "Peso montado ................... ≈ 14,2 kg",
        "",
        "Las piezas van mecanizadas según los",
        "DXF de /dxf. El corte se puede encargar",
        "directamente a partir de ellos.",
        "",
        "F01: cara EXTERIOR hacia arriba.",
        "F02: cara INTERIOR hacia arriba.",
    ], title="MATERIAL Y PESO", fs=5.2)

    ax.text(285, 148, "COMPONENTES COMERCIALES", fontsize=6.5, weight="bold")
    rows2 = [
        ("2", "Tubo PVC Ø110 × 100 mm"), ("2", "Tubo bass-reflex Ø40 × 136 mm"),
        ("1", "Touch Display 2"), ("1", "Raspberry Pi 5 8 GB"),
        ("1", "DigiAMP+"), ("6", "Altavoces 2×12 + 2×8 + 2×5 cm"),
        ("16", "Inserto M4 + tornillo M4×25"), ("6", "Inserto M4 + tornillo M4×30"),
        ("4", "Pata goma Ø25 × 8"), ("1", "Junta espuma 3 × 10 mm"),
        ("1", "Espuma acústica 20 mm"), ("1", "Fuente 19 V 3,5 A"),
    ]
    tabla(ax, 285, 141, ["Cant.", "Componente"], rows2, [11, 70], fs=4.7, rh=5.1)
    s.save(pdf)


def p7(pdf):
    s = Sheet("Detalles constructivos", "Bisel, caja de medios, refuerzo y orden de montaje", 7, "1:2,5")

    # --- bisel Z01
    v = View(s, 30, 140, 0.42)
    v.rect(0, 0, P.BEZ_OW, P.BEZ_OH, lw=0.8)
    v.rect((P.BEZ_OW - P.BEZ_IW) / 2, (P.BEZ_OH - P.BEZ_IH) / 2, P.BEZ_IW, P.BEZ_IH, lw=0.8)
    for (bx, by) in [(-70, 65), (70, 65), (-70, 275), (70, 275), (0, 65), (0, 275)]:
        v.circle(P.BEZ_OW / 2 + bx, by - (P.SCR_CY - P.BEZ_OH / 2), 2.2, lw=0.6)
        v.cross(P.BEZ_OW / 2 + bx, by - (P.SCR_CY - P.BEZ_OH / 2), 4)
    v.dim_h(0, P.BEZ_OW, -7, yref=0)
    v.dim_v(P.BEZ_OW + 7, 0, P.BEZ_OH, xref=P.BEZ_OW)
    v.dim_h((P.BEZ_OW - P.BEZ_IW) / 2, (P.BEZ_OW + P.BEZ_IW) / 2, P.BEZ_OH + 7,
            yref=P.BEZ_OH, text=f"{P.BEZ_IW:.0f}")
    v.dim_v((P.BEZ_OW + P.BEZ_IW) / 2 + 7, (P.BEZ_OH - P.BEZ_IH) / 2,
            (P.BEZ_OH + P.BEZ_IH) / 2, xref=(P.BEZ_OW + P.BEZ_IW) / 2, text=f"{P.BEZ_IH:.0f}")
    s.ax.text(30, 128, "BISEL Z01 · chaflán 45° en la ventana", fontsize=5.6, color=GREY)

    # --- refuerzo R01/R02
    r = View(s, 125, 140, 0.42)
    r.rect(0, 0, P.CH_W, P.ID, lw=0.8)
    r.circle(P.CH_W / 2, P.ID / 2, 60, lw=0.8)
    r.dim_h(0, P.CH_W, -7, yref=0)
    r.dim_v(P.CH_W + 7, 0, P.ID, xref=P.CH_W)
    r.dim_v(-7, P.ID / 2 - 60, P.ID / 2 + 60, xref=0, text="120")
    s.ax.text(125, 128, "REFUERZO R01/R02 · 12 mm", fontsize=5.6, color=GREY)

    # --- caja de medios
    w = View(s, 230, 140, 0.42)
    w.rect(0, 0, P.MID_CUP_L, P.MID_CUP_D, lw=0.8)
    w.rect(0, 3.2, P.MID_CUP_L - 3, P.MID_CUP_D - 6.4, lw=0.35, ls="--")
    w.dim_h(0, P.MID_CUP_L, -7, yref=0)
    w.dim_v(P.MID_CUP_L + 7, 0, P.MID_CUP_D, xref=P.MID_CUP_L)
    s.ax.text(230, 128, "CAJA DE MEDIOS · PVC Ø110", fontsize=5.6, color=GREY)

    # --- orden de montaje
    nota(s.ax, 315, 250, [
        "1.  Cortar y mecanizar según los DXF.",
        "2.  Encolar laterales, base y tapa.",
        "3.  Encolar divisorios y refuerzos; sellar.",
        "4.  Encolar el frontal. Insertos del bisel.",
        "5.  Montar altavoces con junta y sellar.",
        "6.  Encolar tubos de medios y puerto.",
        "7.  Cablear y colocar espuma acústica.",
        "8.  Fijar pantalla con el bisel y junta.",
        "9.  Cerrar trasero con junta perimetral.",
        "10. Patas y prueba de estanqueidad.",
        "",
        "El bisel lleva un chaflán de 45° en el",
        "borde interior de la ventana para no",
        "reflejar luz sobre la pantalla.",
        "",
        "Antes de encolar, presentar todos los",
        "altavoces y comprobar los Ø de corte.",
    ], title="ORDEN DE MONTAJE", fs=5.3)
    s.save(pdf)


def p8(pdf):
    s = Sheet("Conexionado y filtro", "Esquema de bloques y red de cruce pasiva de 3 vías", 8, "—")
    ax = s.ax

    def blk(x, y, w, h, txt, fc="#eef2f7"):
        ax.add_patch(Rectangle((x, y), w, h, facecolor=fc, edgecolor=INK, lw=0.6))
        ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=6.0)

    def arrow(x1, y1, x2, y2):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="-|>", lw=0.6, color=INK, mutation_scale=7))

    blk(25, 228, 58, 24, "Fuente 19 V\n3,5 A")
    blk(25, 188, 58, 24, "Interruptor\ngeneral")
    blk(110, 188, 58, 24, "DigiAMP+\n2 × 35 W")
    blk(110, 228, 58, 24, "Raspberry Pi 5\n8 GB")
    blk(25, 148, 58, 24, "Touch Display 2\nDSI + 5 V")
    blk(200, 188, 64, 24, "Filtro 3 vías\nL / R")
    blk(295, 224, 60, 22, "Grave 12 cm × 2")
    blk(295, 189, 60, 22, "Medio 8 cm × 2")
    blk(295, 154, 60, 22, "Agudo 5 cm × 2")

    arrow(54, 240, 54, 212)
    arrow(83, 200, 110, 200)
    arrow(139, 212, 139, 228)
    arrow(168, 200, 200, 200)
    arrow(264, 200, 295, 235)
    arrow(264, 200, 295, 200)
    arrow(264, 200, 295, 165)

    # cable DSI Pi -> pantalla (recorrido en L)
    ax.plot([110, 95, 95], [236, 236, 160], lw=0.6, color=INK)
    arrow(95, 160, 83, 160)
    ax.text(96, 246, "DSI", fontsize=5.0, color=GREY)
    ax.text(140, 219, "5,1 V ↑ / I2S ↓", fontsize=4.8, color=GREY)

    ax.text(25, 132, "FILTRO PASIVO 3 VÍAS · 8 Ω nominales · 2.º orden Butterworth", fontsize=6.8, weight="bold")
    rows = [
        ("Grave", "Paso bajo 550 Hz", "L 3,3 mH serie · C 27 µF paralelo"),
        ("Medio", "Paso alto 550 Hz", "C 27 µF serie · L 3,3 mH paralelo"),
        ("Medio", "Paso bajo 4,5 kHz", "L 0,39 mH serie · C 3,3 µF paralelo"),
        ("Agudo", "Paso alto 4,5 kHz", "C 3,3 µF serie · L 0,39 mH paralelo"),
        ("Medio", "Atenuación −3 dB", "L-pad: 1,8 Ω serie / 22 Ω paralelo"),
        ("Agudo", "Atenuación −4 dB", "L-pad: 2,7 Ω serie / 18 Ω paralelo"),
    ]
    tabla(ax, 25, 124, ["Vía", "Función", "Componentes"], rows, [22, 46, 92], fs=5.4, rh=6.4)

    nota(ax, 25, 62, [
        "Bobinas de aire para medio y agudo; bobina con núcleo de ferrita de 3,3 mH para el grave.",
        "Condensadores de polipropileno de 250 V. Resistencias de 10 W separadas de la madera.",
        "Valores de partida para altavoces de 8 Ω: ajustar con medición (REW + micrófono).",
        "El DigiAMP+ entrega 5,1 V a la Pi por el header pass-through; no alimentar la Pi por USB-C.",
        "CamillaDSP en la Pi permite ecualizar sala y corregir el realce del bass-reflex.",
        "Sección de cables: 1,5 mm² para graves y alimentación; 0,75 mm² para medios y agudos.",
    ], title="NOTAS ELÉCTRICAS", fs=5.4)
    s.save(pdf)


def main():
    path = os.path.join(OUT, "PiConsole6-planos.pdf")
    with PdfPages(path) as pdf:
        for f in (p1, p2, p3, p4, p5, p6, p7, p8):
            f(pdf)
    print("Planos:", path)


if __name__ == "__main__":
    main()
