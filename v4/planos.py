# -*- coding: utf-8 -*-
"""
PiConsole 6 - Edicion Capsula (v4)
Juego de planos A3 (matplotlib -> PDF + PNG por hoja).

    python3 planos.py
"""
import os
import sys
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Circle, FancyArrowPatch
from matplotlib.backends.backend_pdf import PdfPages
import matplotlib.image as mpimg

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import parametros as P

OUT = os.path.join(HERE, "salida")
os.makedirs(OUT, exist_ok=True)

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7,
                     "pdf.fonttype": 42, "axes.linewidth": 0.4})

PW, PH = 420.0, 297.0
INK = "#141414"
GREY = "#666666"
OAK = "#dcc6a2"
OAKD = "#6f4f2c"
SAGE = "#8fa08a"
SAGED = "#5c6b57"
SAGE2 = "#6d7c66"
LINEN = "#e6dfcd"
LEATHER = "#8a4a26"
BRASS = "#c9a24a"
BLACK = "#1b1b1e"
RED = "#a33a2a"
PVC = "#bdbdb8"
DARK = "#2a2a2e"
TOTAL = 8


class Sheet:
    def __init__(self, titulo, subtitulo, hoja, escala="1:5", material="Contrachapado / MDF"):
        self.hoja = hoja
        self.fig = plt.figure(figsize=(PW / 25.4, PH / 25.4))
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        self.ax.set_xlim(0, PW)
        self.ax.set_ylim(0, PH)
        self.ax.set_aspect("equal")
        self.ax.axis("off")
        self.ax.add_patch(Rectangle((8, 8), PW - 16, PH - 16, fill=False, lw=0.9, ec=INK))
        self.ax.add_patch(Rectangle((11, 11), PW - 22, PH - 22, fill=False, lw=0.4, ec=INK))
        self.ax.text(16, PH - 17, "PiConsole 6", fontsize=11, weight="bold", color=INK)
        self.ax.text(16, PH - 23,
                     "Edición Cápsula  ·  Raspberry Pi 5 + DigiAMP+ + Touch Display 2  ·  versión 4",
                     fontsize=6.4, color=GREY)
        self.ax.plot([16, PW - 16], [PH - 26, PH - 26], lw=0.5, color=INK)
        self.ax.text(16, PH - 33, titulo, fontsize=8.6, weight="bold", color=INK)
        if subtitulo:
            self.ax.text(16, PH - 38, subtitulo, fontsize=6.3, color=GREY)
        self.cajetin(hoja, escala, material)

    def cajetin(self, hoja, escala, material):
        ax = self.ax
        x0, y0, w, h = PW - 190, 11, 179, 40
        ax.add_patch(Rectangle((x0, y0), w, h, fill=False, lw=0.6, ec=INK))
        for yy in (y0 + 10, y0 + 20, y0 + 30):
            ax.plot([x0, x0 + w], [yy, yy], lw=0.3, color=INK)
        ax.plot([x0 + 100, x0 + 100], [y0, y0 + 40], lw=0.3, color=INK)
        ax.plot([x0 + 140, x0 + 140], [y0 + 20, y0 + 40], lw=0.3, color=INK)
        ax.text(x0 + 2, y0 + 32, "PROYECTO", fontsize=4.4, color=GREY)
        ax.text(x0 + 2, y0 + 23, "PiConsole 6 · Cápsula", fontsize=6.6, weight="bold")
        ax.text(x0 + 2, y0 + 12, "Consola 540 × 262 × 236 mm", fontsize=4.9)
        ax.text(x0 + 102, y0 + 32, "ESCALA", fontsize=4.4, color=GREY)
        ax.text(x0 + 102, y0 + 23, escala, fontsize=6.6)
        ax.text(x0 + 142, y0 + 32, "MATERIAL", fontsize=4.4, color=GREY)
        ax.text(x0 + 142, y0 + 24, material, fontsize=5.2)
        ax.text(x0 + 102, y0 + 12, "04/12/2026", fontsize=4.9)
        ax.text(x0 + 142, y0 + 11, f"HOJA {hoja} / {TOTAL}", fontsize=5.6, weight="bold")
        ax.text(x0 + 2, y0 + 3, "Cotas en mm · tolerancia ±0,5 · no escalar en pantalla",
                fontsize=4.3, color=GREY)

    def save(self, pdf, png=True):
        pdf.savefig(self.fig)
        if png:
            self.fig.savefig(os.path.join(OUT, f"plano-{self.hoja:02d}.png"), dpi=125,
                             facecolor="white")
        plt.close(self.fig)


class View:
    def __init__(self, sheet, ox, oy, s=1.0):
        self.ax = sheet.ax
        self.ox, self.oy, self.s = ox, oy, s

    def P(self, x, y):
        return (self.ox + x * self.s, self.oy + y * self.s)

    def line(self, x1, y1, x2, y2, **kw):
        kw.setdefault("lw", 0.5)
        kw.setdefault("color", INK)
        a, b = self.P(x1, y1), self.P(x2, y2)
        self.ax.plot([a[0], b[0]], [a[1], b[1]], **kw)

    def poly(self, pts, **kw):
        kw.setdefault("lw", 0.5)
        kw.setdefault("color", INK)
        self.ax.add_patch(Polygon([self.P(*p) for p in pts], closed=True, fill=False, **kw))

    def fill(self, pts, fc=OAK, ec=INK, hatch=None, lw=0.5, alpha=1.0, z=0.6, ls="-"):
        self.ax.add_patch(Polygon([self.P(*p) for p in pts], closed=True, facecolor=fc,
                                  edgecolor=ec, hatch=hatch, lw=lw, alpha=alpha,
                                  zorder=z, linestyle=ls))

    def rect(self, x, y, w, h, **kw):
        self.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], **kw)

    def fillrect(self, x, y, w, h, fc=OAK, ec=INK, hatch=None, lw=0.5, z=0.6,
                 ls="-", alpha=1.0):
        self.ax.add_patch(Rectangle(self.P(x, y), w * self.s, h * self.s, facecolor=fc,
                                    edgecolor=ec, hatch=hatch, lw=lw, zorder=z,
                                    linestyle=ls, alpha=alpha))

    def circle(self, x, y, r, **kw):
        kw.setdefault("lw", 0.5)
        kw.setdefault("color", INK)
        self.ax.add_patch(Circle(self.P(x, y), r * self.s, fill=False, **kw))

    def dot(self, x, y, r, fc=INK, ec="none", z=2):
        self.ax.add_patch(Circle(self.P(x, y), r * self.s, facecolor=fc, edgecolor=ec, zorder=z))

    def text(self, x, y, s, fs=5.2, **kw):
        self.ax.text(*self.P(x, y), s, fontsize=fs, ha=kw.pop("ha", "center"),
                     va=kw.pop("va", "center"), **kw)

    def dim_h(self, x1, x2, y, text=None, yref=None, side=1, fs=5.6):
        a, b = self.P(x1, y), self.P(x2, y)
        if yref is not None:
            d = 1 if y >= yref else -1
            for xx in (x1, x2):
                p, q = self.P(xx, yref), self.P(xx, y + 3 * d)
                self.ax.plot([p[0], q[0]], [p[1], q[1]], lw=0.3, color=INK)
        self.ax.add_patch(FancyArrowPatch(a, b, arrowstyle="<|-|>", mutation_scale=4.5,
                                          lw=0.4, color=INK, shrinkA=0, shrinkB=0))
        t = text if text is not None else fmt(abs(x2 - x1))
        self.ax.text((a[0] + b[0]) / 2, a[1] + 1.2 * side, t, ha="center",
                     va="bottom" if side > 0 else "top", fontsize=fs,
                     bbox=dict(fc="white", ec="none", pad=0.25))

    def dim_v(self, x, y1, y2, text=None, xref=None, side=1, fs=5.6):
        a, b = self.P(x, y1), self.P(x, y2)
        if xref is not None:
            d = 1 if x >= xref else -1
            for yy in (y1, y2):
                p, q = self.P(xref, yy), self.P(x + 3 * d, yy)
                self.ax.plot([p[0], q[0]], [p[1], q[1]], lw=0.3, color=INK)
        self.ax.add_patch(FancyArrowPatch(a, b, arrowstyle="<|-|>", mutation_scale=4.5,
                                          lw=0.4, color=INK, shrinkA=0, shrinkB=0))
        t = text if text is not None else fmt(abs(y2 - y1))
        self.ax.text(a[0] + 1.2 * side, (a[1] + b[1]) / 2, t,
                     ha="left" if side > 0 else "right", va="center", rotation=90,
                     fontsize=fs, bbox=dict(fc="white", ec="none", pad=0.25))

    def leader(self, x, y, tx, ty, text, fs=5.0, ha=None):
        a, b = self.P(x, y), self.P(tx, ty)
        self.ax.annotate("", xy=a, xytext=b,
                         arrowprops=dict(arrowstyle="-|>", lw=0.35, color=INK,
                                         mutation_scale=4.5, shrinkA=0, shrinkB=0))
        if ha is None:
            ha = "left" if tx >= x else "right"
        self.ax.text(b[0] + (1.0 if ha == "left" else -1.0), b[1], text,
                     fontsize=fs, ha=ha, va="center")


def fmt(v):
    if abs(v - round(v)) < 0.05:
        return f"{v:.0f}"
    return f"{v:.1f}".replace(".", ",")


def nota(ax, x, y, lines, title=None, fs=5.2):
    if title:
        ax.text(x, y, title, fontsize=6.6, weight="bold", color=INK)
        y -= 5.2
    for ln in lines:
        ax.text(x, y, ln, fontsize=fs, color=INK, va="top")
        y -= fs * 0.66


def tabla(ax, x, y, cols, rows, widths, fs=4.7, rh=5.2, head_fc="#ececec"):
    tot = sum(widths)
    ax.add_patch(Rectangle((x, y - rh * (len(rows) + 1)), tot, rh * (len(rows) + 1),
                           fill=False, lw=0.5, ec=INK))
    yy, xx = y, x
    for c, w in zip(cols, widths):
        ax.add_patch(Rectangle((xx, yy - rh), w, rh, facecolor=head_fc, ec=INK, lw=0.4))
        ax.text(xx + 1.0, yy - rh / 2, c, fontsize=fs, va="center", weight="bold")
        xx += w
    yy -= rh
    for r in rows:
        xx = x
        for v, w in zip(r, widths):
            ax.add_patch(Rectangle((xx, yy - rh), w, rh, fill=False, ec=INK, lw=0.3))
            ax.text(xx + 1.0, yy - rh / 2, str(v), fontsize=fs, va="center")
            xx += w
        yy -= rh
    return yy


def rrp(x, y, w, h, r, n=16):
    """Rectangulo redondeado, (x,y) = esquina inferior izquierda."""
    r = min(r, w / 2, h / 2)
    pts = []
    for cx, cy, a0 in ((x + w - r, y + r, 270), (x + w - r, y + h - r, 0),
                       (x + r, y + h - r, 90), (x + r, y + r, 180)):
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def flecha(ax, x1, y1, x2, y2, text, fs=4.8):
    ax.annotate("", xy=(x1, y1), xytext=(x2, y2),
                arrowprops=dict(arrowstyle="-|>", lw=0.35, color=INK,
                                mutation_scale=4.5, shrinkA=0, shrinkB=0))
    ax.text((x1 + x2) / 2 + 1.2, (y1 + y2) / 2, text, fontsize=fs, va="center")


# ------------------------------------------------------------------ dibujos
def draw_front(v):
    v.fill(rrp(-272, 0, 544, 18, 5), fc=OAK)
    v.fillrect(-270, 18, 540, 226, fc=SAGE)
    v.fill(rrp(-272, 244, 544, 18, 5), fc=OAK)
    v.fill(rrp(-252, 26, 504, 214, 64), fc=LINEN, lw=0.6)
    v.poly(rrp(-242, 36, 484, 194, 54), color="#b9b09a", ls=":", lw=0.4)
    for sx in (-1, 1):
        for d, x in ((P.WOOF, P.X_WOOF), (P.MID, P.X_MID), (P.TWE, P.X_TWE)):
            v.circle(sx * x, d["y"], d["cut"] / 2, ls="--", lw=0.35, color="#7d7565")
    v.circle(0, 0, 0)
    v.line(-270, 18, 270, 18)
    v.line(-270, 244, 270, 244)


def draw_plan(v, drivers=True):
    v.fill(rrp(-272, -2, 544, 240, 82), fc=OAK, z=0.4)
    v.fill(rrp(-270, 0, 540, 236, 80), fc=SAGE, z=0.5)
    v.poly(rrp(-254, 16, 508, 204, 64), lw=0.4, color="#39463a")
    # bahia y divisores
    v.poly(rrp(-128, 16, 256, 113, 4), ls="--", lw=0.4, color="#4a4a4a")
    v.line(0, 129, 0, 202, ls="--", lw=0.4, color="#4a4a4a")
    v.line(0, 16, 0, 129, ls="--", lw=0.4, color="#4a4a4a")
    for sx in (-1, 1):
        v.circle(sx * P.PORT_X, P.PORT_Y, P.PORT_D / 2, ls="--", lw=0.45)
    # pantalla
    v.fill(rrp(-125, 40, 250, 170, 24), fc="#f2ead8", z=0.55)
    v.fill(rrp(-122, 43, 244, 164, 36), fc=OAKD, z=0.6, alpha=0.85)
    v.fill(rrp(-83, 76, 166, 98, 20), fc=BLACK, z=0.65)
    v.text(0, 125, "7\"", fs=7, color="white")
    # asa
    v.poly(rrp(-55, -2, 110, 36, 10), ls="--", lw=0.4)
    v.fillrect(-45, 3, 90, 26, fc=LEATHER, z=0.7)
    # mando
    v.circle(P.KNOB_X, P.KNOB_Z, P.KNOB_D / 2 + 2, lw=0.5)
    v.circle(P.KNOB_X, P.KNOB_Z, P.KNOB_D / 2, fc=BRASS, lw=0.3)
    if drivers:
        for sx in (-1, 1):
            for d, x in ((P.WOOF, P.X_WOOF), (P.MID, P.X_MID), (P.TWE, P.X_TWE)):
                v.circle(sx * x, d["y"], d["cut"] / 2, ls=":", lw=0.35,
                         color="#2f3a2e")


def draw_side(v, sec=False):
    if sec:
        # --- seccion A-A por X = +85: camara derecha, medios y pantalla
        v.fillrect(0, 18, 236, 226, fc="white", ec="none", z=0.3)
        # banda trasera
        v.fillrect(0, 18, 16, 226, fc=SAGE, hatch="////", lw=0.3, z=0.5)
        # tapa y base
        v.fillrect(-2, 0, 244, 18, fc=OAK, hatch="////", lw=0.3, z=0.55)
        v.fillrect(-2, 244, 42, 18, fc=OAK, hatch="////", lw=0.3, z=0.55)
        v.fillrect(210, 244, 32, 18, fc=OAK, hatch="////", lw=0.3, z=0.55)
        v.fillrect(40, 244, 170, 6, fc=OAK, hatch="////", lw=0.3, z=0.55)
        # bahia embebida abajo-atras
        v.fillrect(16, 18, 95, 64, fc="white", ec=INK, lw=0.4, z=0.7)
        v.fillrect(16, 82, 95, 18, fc=SAGE2, hatch="////", lw=0.3, z=0.75)
        v.fillrect(111, 18, 18, 82, fc=SAGE2, hatch="////", lw=0.3, z=0.75)
        v.fillrect(20, 20, 82, 3, fc=GREY, ec=INK, lw=0.2, z=0.8)
        # caja de medios (tubo PVC) y altavoz
        v.fillrect(113.3, 131.5, 88.7, 3, fc=PVC, ec=INK, lw=0.3, z=0.9)
        v.fillrect(113.3, 240.5, 88.7, 3, fc=PVC, ec=INK, lw=0.3, z=0.9)
        v.fillrect(113.3, 131.5, 3, 112, fc=PVC, ec=INK, lw=0.3, z=0.9)
        v.fillrect(164, 142, 38, 88, fc=DARK, ec=INK, lw=0.3, z=0.95)
        v.fill([(202, 146), (202, 226), (182, 205), (182, 167)],
               fc="#33333a", ec=INK, lw=0.3, z=1.0)
        v.fillrect(164, 166, 13, 40, fc="#4a4a52", ec=INK, lw=0.3, z=0.97)
        # frente: bafle 18, rejilla 12 y tejido 14
        v.fillrect(202, 18, 18, 132, fc=SAGE2, hatch="////", lw=0.3, z=1.1)
        v.fillrect(202, 222, 18, 22, fc=SAGE2, hatch="////", lw=0.3, z=1.1)
        v.fillrect(220, 18, 12, 123, fc=OAK, hatch="\\\\\\\\", lw=0.3, z=1.1)
        v.fillrect(220, 231, 12, 13, fc=OAK, hatch="\\\\\\\\", lw=0.3, z=1.1)
        v.fillrect(236, 18, 14, 226, fc=LINEN, hatch="....", lw=0.3, z=1.15)
        v.fillrect(250, 36, 5, 190, fc=LINEN, hatch="....", lw=0.3, z=1.16)
        # pila de pantalla
        v.fillrect(40, 250, 170, 12, fc="white", ec=INK, lw=0.4, z=1.2)
        v.fillrect(69.6, 250, 110.8, 8.6, fc=BLACK, ec=INK, lw=0.3, z=1.25)
        v.fillrect(43, 258.6, 164, 6, fc=OAKD, ec=INK, lw=0.3, z=1.25)
        # asa y puerto fuera del plano de corte
        v.fillrect(3, 254, 26, 24, fc="none", ec=GREY, ls="--", lw=0.3, z=1.3)
        v.fillrect(16, 10, 136, 40, fc="none", ec=GREY, ls="--", lw=0.3, z=1.3)
        v.text(16, 266, "asa", fs=4.0, color=GREY)
        v.text(156, 56, "puerto Ø40", fs=4.2, ha="left", color=GREY)
        return

    v.fill(rrp(-2, 0, 240, 18, 5), fc=OAK)
    v.fillrect(0, 18, 236, 226, fc=SAGE)
    v.fill(rrp(-2, 244, 240, 18, 5), fc=OAK)
    v.fill(rrp(236, 26, 14, 214, 6), fc=LINEN, lw=0.6)
    # rebaje y pila de pantalla
    v.fillrect(0, 254, 34, 8, fc="white", ec=INK, lw=0.4, ls="--")
    v.fillrect(40, 250, 170, 12, fc="white", ec=INK, lw=0.4)
    v.fillrect(69.5, 250, 111, 8.6, fc=BLACK, ec=INK, lw=0.3)
    v.fillrect(43, 258.6, 33, 6, fc=OAKD, lw=0.4)
    v.fillrect(174, 258.6, 33, 6, fc=OAKD, lw=0.4)
    # asa de cuero
    out, inn = [], []
    for i in range(25):
        t = math.pi * i / 24
        out.append((P.HANDLE_Z - 13 * math.cos(t), 254 + 24 * math.sin(t)))
        inn.append((P.HANDLE_Z - 9 * math.cos(t), 254 + 20 * math.sin(t)))
    v.fill(out + inn[::-1], fc=LEATHER, lw=0.4)
    # bahia, puerto, divisores
    v.poly(rrp(16, 18, 113, 82, 3), ls="--", lw=0.4, color="#4a4a4a")
    v.rect(16, P.PORT_Y - P.PORT_D / 2, P.PORT_L, P.PORT_D, ls=":", lw=0.4)
    v.line(202, 18, 202, 244, ls="--", lw=0.35)
    v.line(129, 18, 129, 244, ls="--", lw=0.35)


# ================================================================== 1 PORTADA
def p1(pdf):
    s = Sheet("Edición Cápsula", "Consola baja, curva y transportable · 7,55 L netos por cámara · Fb 55 Hz",
              1, "—", "Varios")
    ax = s.ax
    try:
        img = mpimg.imread(os.path.join(OUT, "preview-capsula.png"))
        ax.imshow(img, extent=(18, 250, 128, 262), aspect="auto", zorder=0.2)
    except Exception:
        pass
    ax.text(18, 120, "CÁPSULA", fontsize=34, weight="bold", color=INK, alpha=0.10)
    nota(ax, 264, 258, [
        "Cuerpo bajo de 540 × 262 × 236 mm con planta",
        "redondeada R80 y banda de contrachapado curvada.",
        "",
        "La pantalla de 7\" va embutida en la tapa: todo el",
        "frente queda libre para los seis altavoces y el",
        "tejido acolchado.",
        "",
        "Asa de cuero en un rebaje trasero, patas de goma",
        "enrasadas y 38,3 L de envolvente: un 34 % menos",
        "de huella que la v3, con el mismo volumen acústico.",
    ], title="Concepto", fs=5.6)
    rows = [
        ("Cuerpo", f"{P.W:.0f} × {P.H:.0f} × {P.D:.0f} mm"),
        ("Fondo total", f"{P.D_FRONT:.0f} mm"),
        ("Altura con asa", "278 mm"),
        ("Envolvente", "540 × 278 × 255 mm"),
        ("Volumen neto", f"{P.V_NET:.2f} L / cámara"),
        ("Afinación", f"Fb {P.FB:.0f} Hz · Ø{P.PORT_D:.0f} × {P.PORT_L:.0f} mm"),
        ("Altavoces", "2 × 12 cm · 2 × 8 cm · 2 × 5 cm"),
        ("Electrónica", "Pi 5 + DigiAMP+ + Touch 2"),
        ("Masa estimada", "≈ 9 kg"),
    ]
    tabla(ax, 264, 168, ["DATO", "VALOR"], rows, [42, 96])
    ax.text(264, 106, "PALETA", fontsize=6.6, weight="bold")
    for i, (c, t) in enumerate(((SAGE, "verde salvia"), (OAK, "roble ahumado"),
                                (LINEN, "lino crudo"), (LEATHER, "cuero coñac"),
                                (BRASS, "latón"))):
        ax.add_patch(Rectangle((264 + i * 28, 92), 24, 8, facecolor=c, edgecolor=INK, lw=0.4))
        ax.text(264 + i * 28, 87, t, fontsize=4.2, ha="left")
    nota(ax, 18, 112, [
        "v4 · Edición Cápsula",
        "Modelo 3D paramétrico, 16 DXF y 8 hojas A3.",
        "Medir los altavoces reales antes de cortar.",
    ], fs=5.0)
    s.save(pdf)


# ================================================================== 2 VISTAS
def p2(pdf):
    s = Sheet("Vistas generales", "Alzado, planta y perfil · escala 1:4", 2, "1:4")
    ax = s.ax
    vf = View(s, 150, 200, 0.25)
    draw_front(vf)
    vf.dim_h(-270, 270, -16, yref=0)
    vf.dim_v(286, 0, 262, xref=272, side=1)
    vf.text(0, -30, "ALZADO FRONTAL", fs=6.2)
    vp = View(s, 150, 105, 0.25)
    draw_plan(vp)
    vp.dim_h(-270, 270, -16, yref=0)
    vp.dim_v(286, 0, 236, xref=272, side=1)
    vp.text(0, -30, "PLANTA", fs=6.2)
    vs = View(s, 320, 105, 0.25)
    draw_side(vs)
    vs.dim_h(0, 255, -16, yref=0)
    vs.text(112, -30, "PERFIL", fs=6.2)
    nota(ax, 300, 262, [
        "La planta R80 y el frente R64 dan la lectura",
        "de cápsula sin renunciar a un baffle plano.",
        "",
        "Tapa y base vuelan 2 mm sobre la banda y",
        "llevan canto redondeado de 5 mm.",
        "",
        "El frente textil (504 × 214) se grapa por",
        "detrás a la rejilla y se mete a presión.",
    ], title="Lectura", fs=5.4)
    s.save(pdf)


# ================================================================== 3 PLANTA
def p3(pdf):
    s = Sheet("Distribución acústica", "Planta a 1:2,5 · cámaras, bahía y puertos", 3, "1:2,5")
    ax = s.ax
    v = View(s, 150, 72, 0.40)
    draw_plan(v)
    v.dim_h(-270, 270, -18, yref=0)
    v.dim_v(-278, 0, 236, xref=-272, side=-1)
    # cotas de altavoces
    
    v.leader(P.X_WOOF, P.WOOF["y"], 215, 120, "woofer Ø122 / corte 105")
    v.leader(P.X_MID, P.MID["y"], 210, 175, "medio Ø88 / 72")
    v.leader(-P.X_TWE, P.TWE["y"], -215, 190, "agudo Ø58 / 46")
    v.leader(P.PORT_X, P.PORT_Y, 230, 40, "puerto Ø40 × 136")
    v.leader(P.KNOB_X, P.KNOB_Z, 240, 150, "mando Ø36")
    v.leader(0, 20, -20, 60, "asa 110 × 36")
    nota(ax, 306, 250, [
        "Dos cámaras de 7,55 L netos, separadas por",
        "un divisor en L que rodea la bahía inferior.",
        "",
        "Bahía 220 × 64 × 95 mm: Pi 5 + DigiAMP+.",
        "Puerta trasera de 200 × 64 con ventilación.",
        "",
        "Los puertos salen por la trasera, lejos del",
        "woofer, para reducir el ruido de soplado.",
        "",
        "Volumen bruto ..... 9,39 L",
        "Volumen neto ...... 7,55 L",
        "Fb ................ 55 Hz",
        "",
        "Altavoces en proyección (puntos).",
    ], title="Esquema", fs=5.4)
    s.save(pdf)


# ================================================================== 4 SECCION
def p4(pdf):
    s = Sheet("Sección por la cámara", "Corte A-A a X = +85 mm · escala 1:2", 4, "1:2")
    ax = s.ax
    v = View(s, 120, 90, 0.5)
    draw_side(v, sec=True)
    v.dim_v(268, 0, 262, xref=250, text="262")
    v.dim_v(282, 0, 278, xref=250, text="278")
    v.dim_h(0, 236, -16, yref=0)
    v.dim_h(0, 255, -28, yref=0, text="255")
    v.dim_v(-20, 18, 244, xref=0, side=-1, text="226")
    v.dim_v(-32, 18, 100, xref=0, side=-1, text="bahía 82")
    v.dim_h(16, 111, 108, yref=100, text="95")
    v.dim_v(142, 18, 82, xref=129, side=1, text="64")
    v.leader(90, 60, 104, 116, "bahía 220 × 64 × 95", fs=4.8)
    v.leader(120, 255, 150, 268, "pantalla 8,6 + bisel 6", fs=4.8)
    v.text(116, -44, "SECCIÓN A-A · X = +85", fs=6.0)
    nota(ax, 300, 250, [
        "Sección A-A: corta la cámara derecha, el",
        "altavoz de medios y la pila de pantalla.",
        "El puerto y el asa quedan fuera del corte.",
        "",
        "La bahía de electrónica va embebida abajo-",
        "atrás; la cámara la rodea en L y conserva",
        "7,55 L netos.",
        "",
        "El módulo de pantalla apoya en el fondo del",
        "pocket (12 mm); el bisel vuela 2,6 mm.",
        "",
        "Patas Ø32 × 3 en rebajes: la base apoya",
        "enrasada, sin perder altura.",
    ], title="Detalle", fs=5.2)
    tabla(ax, 300, 112, ["CAPA", "e (mm)"],
          [("Tejido", "14"), ("Rejilla", "12"), ("Bafle", "18"),
           ("Banda", "16"), ("Tapa / base", "18")], [34, 20], rh=5.0)
    s.save(pdf)


# ================================================================== main
def main():
    pdf_path = os.path.join(OUT, "PiConsole6-Capsula-planos.pdf")
    with PdfPages(pdf_path) as pdf:
        p1(pdf)
        p2(pdf)
        p3(pdf)
        p4(pdf)
        p5(pdf)
        p6(pdf)
        p7(pdf)
        p8(pdf)
    print("PDF:", pdf_path)
    print("PNG:", OUT)




# ================================================================== 5 DESPIECE
def _celda(ax, x, y, cod, nom, mat, dims):
    ax.add_patch(Rectangle((x, y), 94, 46, lw=0.5, ec=INK, fill=False))
    ax.text(x + 3, y + 41, f"{cod} · {nom}", fontsize=6.0, weight="bold")
    ax.text(x + 3, y + 36.5, mat, fontsize=4.2, color=GREY)
    ax.text(x + 3, y + 3.5, dims, fontsize=4.2)


def _rr(ax, x, y, w, h, r, fc, **kw):
    pts = [(x + a, y + b) for a, b in rrp(0, 0, w, h, r)]
    ax.add_patch(Polygon(pts, closed=True, facecolor=fc, ec=INK, lw=0.4, **kw))


def p5(pdf):
    s = Sheet("Despiece", "Piezas principales · códigos DXF · escala libre", 5, "—")
    ax = s.ax
    X = [20, 118, 216, 314]
    Y = [204, 156, 108, 60]

    _celda(ax, X[0], Y[0], "B01/B02", "BANDA 2 × 8", "contrachapado flexible",
           "1389 / 1364 × 226 · curvar R80")
    ax.add_patch(Rectangle((X[0] + 12, Y[0] + 16), 70, 9, facecolor=SAGE, ec=INK, lw=0.4))

    _celda(ax, X[1], Y[0], "T01", "TAPA", "roble 18", "544 × 240 · pocket 250 × 170")
    _rr(ax, X[1] + 12, Y[1 - 1] + 12, 70, 22, 7, OAK)
    ax.add_patch(Rectangle((X[1] + 30, Y[0] + 17), 34, 12, facecolor="#f4ecdc", ec=INK, lw=0.3))

    _celda(ax, X[2], Y[0], "T02", "BASE", "roble 18", "544 × 240 · 4 rebajes Ø32")
    _rr(ax, X[2] + 12, Y[2 - 2] + 12, 70, 22, 7, OAK)
    for fx in (28, 66):
        for fz in (18, 29):
            ax.add_patch(Circle((X[2] + fx, Y[0] + fz), 2.2, facecolor="white", ec=INK, lw=0.3))

    _celda(ax, X[3], Y[0], "B03", "BAFLE", "MDF 18", "508 × 226 · 6 cortes")
    _rr(ax, X[3] + 12, Y[3 - 3] + 11, 70, 24, 8, "#d8cbb6")
    for dx in (18, 52):
        for dy in (17, 29):
            ax.add_patch(Circle((X[3] + dx, Y[0] + dy), 3.0 if dy > 22 else 4.2,
                                facecolor="white", ec=INK, lw=0.3))

    _celda(ax, X[0], Y[1], "B04", "REJILLA", "MDF 12", "500 × 210 · 6 pasos")
    _rr(ax, X[0] + 12, Y[1] + 11, 70, 24, 9, "#d8cbb6")
    for dx in (20, 50):
        for dy in (17, 29):
            ax.add_patch(Circle((X[0] + dx, Y[1] + dy), 4.0, facecolor="white", ec=INK, lw=0.3))

    _celda(ax, X[1], Y[1], "B05", "FRENTE TEXTIL", "lino + fieltro 14", "504 × 214 · grapado ciego")
    _rr(ax, X[1] + 12, Y[1] + 11, 70, 24, 9, LINEN)
    _rr(ax, X[1] + 17, Y[1] + 15, 60, 16, 6, "none")

    _celda(ax, X[2], Y[1], "B06/B07", "DIVISORIOS", "MDF 18", "A 73 × 226 · B 113 × 144")
    ax.add_patch(Rectangle((X[2] + 24, Y[1] + 10), 10, 26, facecolor=SAGE, ec=INK, lw=0.4))
    ax.add_patch(Rectangle((X[2] + 40, Y[1] + 10), 16, 18, facecolor=SAGE, ec=INK, lw=0.4))

    _celda(ax, X[3], Y[1], "B08/B09/B10", "BAHÍA", "MDF 18", "256 × 113 · 256 × 82 · 2 × 113 × 82")
    ax.add_patch(Rectangle((X[3] + 14, Y[1] + 17), 40, 14, facecolor="#d8cbb6", ec=INK, lw=0.4))
    ax.add_patch(Rectangle((X[3] + 58, Y[1] + 17), 18, 11, facecolor="#d8cbb6", ec=INK, lw=0.4))

    _celda(ax, X[0], Y[2], "B11", "PUERTA", "MDF 18", "200 × 64 · rejilla + conectores")
    _rr(ax, X[0] + 16, Y[2] + 14, 60, 18, 4, OAK)
    ax.add_patch(Circle((X[0] + 30, Y[2] + 23), 3.4, facecolor="white", ec=INK, lw=0.3))
    ax.add_patch(Circle((X[0] + 62, Y[2] + 23), 2.8, facecolor="white", ec=INK, lw=0.3))

    _celda(ax, X[1], Y[2], "B12", "BISEL", "nogal 6", "244 × 164 · ventana 166 × 98")
    _rr(ax, X[1] + 22, Y[2] + 14, 50, 20, 9, OAKD)
    ax.add_patch(Rectangle((X[1] + 34, Y[2] + 19), 26, 10, facecolor=BLACK, ec="none"))

    _celda(ax, X[2], Y[2], "B13", "JUNTA PANTALLA", "espuma 3", "244 × 164 · marco 193 × 111")
    _rr(ax, X[2] + 22, Y[2] + 12, 54, 22, 8, "#c9ced2")
    _rr(ax, X[2] + 28, Y[2] + 16, 42, 14, 4, "white")

    _celda(ax, X[3], Y[2], "B14", "PLANTILLA", "MDF 6", "1:1 · comprobar altavoces reales")
    ax.add_patch(Rectangle((X[3] + 16, Y[2] + 12), 54, 22, fill=False, ec=INK, lw=0.4))
    for dx in (30, 46, 62):
        ax.add_patch(Circle((X[3] + dx, Y[2] + 23), 3.2, fill=False, ec=INK, lw=0.3))

    _celda(ax, X[0], Y[3], "H01-H04", "HERRAJES", "latón / cuero", "asa 90 × 4 · 2 herrajes · mando Ø36")
    ax.add_patch(Rectangle((X[0] + 18, Y[3] + 21), 26, 4, facecolor=BRASS, ec=INK, lw=0.3))
    ax.add_patch(Rectangle((X[0] + 52, Y[3] + 17), 22, 8, facecolor=LEATHER, ec=INK, lw=0.3))

    _celda(ax, X[1], Y[3], "E01", "ELECTRÓNICA", "Pi 5 + DigiAMP+", "bahía 220 × 64 × 95")
    ax.add_patch(Rectangle((X[1] + 18, Y[3] + 16), 30, 7, facecolor="#1a7a3a", ec=INK, lw=0.3))
    ax.add_patch(Rectangle((X[1] + 24, Y[3] + 23), 22, 4, facecolor="#8a1a1a", ec=INK, lw=0.3))

    _celda(ax, X[2], Y[3], "A01", "PANTALLA", "Touch Display 2 · 7 in", "193 × 111 × 8,6 · 154,9 × 86,5 útil")
    ax.add_patch(Rectangle((X[2] + 22, Y[3] + 14), 42, 20, facecolor=BLACK, ec=INK, lw=0.4))
    ax.add_patch(Rectangle((X[2] + 29, Y[3] + 18), 28, 12, facecolor="#243040", ec="none"))

    _celda(ax, X[3], Y[3], "V01", "TORNILLERÍA", "acero / goma", "M4 × 20 · 4 gomas Ø32")
    ax.add_patch(Circle((X[3] + 30, Y[3] + 24), 3, facecolor="#cccccc", ec=INK, lw=0.3))
    ax.add_patch(Rectangle((X[3] + 44, Y[3] + 19), 14, 8, facecolor="#333333", ec=INK, lw=0.3))

    ax.text(16, 54, "Corte CNC o láser · DXF en mm con capas CORTE, TALADRO, POCKET y GRABADO · "
                    "montar en seco y sellar juntas interiores.", fontsize=4.8, color=INK)
    s.save(pdf)


# ================================================================== 6 ALTAVOCES
def p6(pdf):
    s = Sheet("Altavoces y puerto", "Posiciones, cortes y afinación · alzado 1:2,5", 6, "1:2,5")
    ax = s.ax
    v = View(s, 140, 128, 0.40)
    draw_front(v)
    v.dim_h(-270, 270, -16, yref=0)
    v.dim_v(286, 0, 262, xref=272, side=1)
    v.dim_h(-P.X_WOOF, P.X_WOOF, 6, yref=16, text="270")
    v.dim_h(-P.X_MID, P.X_MID, 240, yref=236, text="170")
    v.dim_h(-P.X_TWE, P.X_TWE, 252, yref=236, text="380")
    v.dim_v(-278, 0, P.WOOF["y"], xref=-272, side=-1, text="85")
    v.dim_v(278, 0, P.MID["y"], xref=272, side=1, text="186")
    rows = []
    for tag, d, x in (("Grave", P.WOOF, P.X_WOOF), ("Medio", P.MID, P.X_MID),
                      ("Agudo", P.TWE, P.X_TWE)):
        rows.append((tag, f"{d['cut']:.0f}", f"{d['od']:.0f}", f"{d['depth']:.0f}",
                     f"±{x:.0f}", f"{d['y']:.0f}"))
    tabla(ax, 274, 254, ["VÍA", "CORTE", "EXT.", "FONDO", "X", "Y"], rows,
          [24, 20, 18, 20, 18, 16])
    nota(ax, 274, 220, [
        "Cajas de medios: PVC Ø115 × 88,7 mm,",
        "selladas y rellenas de lana mineral.",
        "",
        "Puerto: Ø40 × 136 mm, a 16 mm del",
        "fondo, centrado a 30 mm del suelo.",
        "",
        "Fb = 55 Hz con 7,55 L netos.",
        "Medir los altavoces reales antes de cortar:",
        "los diámetros son estimaciones de referencia.",
    ], title="Montaje", fs=5.0)
    # detalle del puerto
    vp = View(s, 255, 150, 0.85)
    vp.fillrect(0, -20, 136, 40, fc="#eeeeee", ec=INK, lw=0.5)
    vp.line(0, -20, 0, 20)
    vp.line(136, -20, 136, 20)
    vp.dim_h(0, 136, -30, yref=-20)
    vp.dim_v(146, -20, 20, xref=136)
    vp.text(68, 8, "tubo PVC Ø40", fs=5.0)
    vp.text(68, -8, "Fb 55 Hz", fs=5.0)
    s.save(pdf)


# ================================================================== 7 PANTALLA
def p7(pdf):
    s = Sheet("Pantalla y asa", "Detalle de tapa a 1:2 · pila de pantalla y herrajes", 7, "1:2")
    ax = s.ax
    v = View(s, 150, 148, 0.38)
    # tapa
    v.fill(rrp(-272, -2, 544, 240, 82), fc=OAK)
    v.fill(rrp(-125, 40, 250, 170, 24), fc="#f4ecdc", lw=0.4)
    v.fill(rrp(-122, 43, 244, 164, 36), fc=OAKD, lw=0.4)
    v.fill(rrp(-83, 76, 166, 98, 20), fc=BLACK, lw=0.3)
    v.poly(rrp(-55, -2, 110, 36, 10), ls="--", lw=0.4)
    v.fillrect(-45, 4, 90, 22, fc=LEATHER, lw=0.3)
    v.circle(P.KNOB_X, P.KNOB_Z, P.KNOB_D / 2 + 2, lw=0.5)
    v.circle(P.KNOB_X, P.KNOB_Z, P.KNOB_D / 2, lw=0.4)
    # cotas
    v.dim_h(-125, 125, 250, yref=238, text="250")
    v.dim_h(-122, 122, 262, yref=238, text="244")
    v.dim_h(-83, 83, 274, yref=238, text="166")
    v.dim_v(-140, 40, 210, xref=-125, side=-1, text="170")
    v.dim_v(-156, 43, 207, xref=-125, side=-1, text="164")
    v.leader(0, 125, 100, 118, "ventana 166 × 98", fs=4.8)
    v.leader(0, 20, 70, 14, "asa 110 × 36", fs=4.8)
    v.text(0, -14, "TAPA · 544 × 240 · R82", fs=5.4)
    nota(ax, 18, 108, [
        "1  Tapa de roble 18 mm, pocket 250 × 170 × 12.",
        "2  Módulo Touch Display 2: 192,96 × 110,76 × 8,6.",
        "3  Junta de espuma 2 mm sobre el pocket.",
        "4  Bisel de nogal 244 × 164 × 6, ventana 166 × 98.",
        "5  Cuatro grapas o imanes para desmontar el bisel.",
        "",
        "El módulo, de 8,6 mm, queda 3,4 mm por debajo de",
        "la cara superior; el bisel vuela 2,6 mm y protege el cristal.",
        "El cable sale por un paso de 12 × 10 sellado,",
        "fuera del eje del divisorio.",
    ], title="Pila de pantalla", fs=5.0)
    # seccion de la pila en el pocket
    vx = View(s, 300, 90, 1.0)
    vx.fillrect(0, 0, 60, 18, fc=OAK, lw=0.4)
    vx.fillrect(8, 6, 44, 12, fc="white", ec=INK, lw=0.4)
    vx.fillrect(10, 6, 40, 8.6, fc=BLACK, ec=INK, lw=0.3)
    vx.fillrect(6, 14.6, 48, 6, fc=OAKD, ec=INK, lw=0.3)
    vx.text(66, 12, "módulo 8,6", fs=4.5, ha="left")
    vx.text(66, 17.6, "bisel 6", fs=4.5, ha="left")
    vx.text(66, 3, "tapa 18", fs=4.5, ha="left")
    vx.dim_v(-8, 6, 18, xref=0, side=-1, text="12")
    vx.dim_v(-22, 18, 20.6, xref=0, side=-1, text="2,6")
    vx.text(30, -8, "pocket 12 · módulo 8,6 · bisel 6 · total 20,6", fs=4.4)
    s.save(pdf)


# ================================================================== 8 LISTA
def p8(pdf):
    s = Sheet("Lista de piezas y montaje", "Códigos, materiales y secuencia", 8, "—")
    ax = s.ax
    rows = [
        ("B01", "Banda exterior 8 mm", "1", "Contrachapado flexible", "1389 × 226"),
        ("B02", "Banda interior 8 mm", "1", "Contrachapado flexible", "1364 × 226"),
        ("T01", "Tapa", "1", "Roble 18 mm", "544 × 240"),
        ("T02", "Base", "1", "Roble 18 mm", "544 × 240"),
        ("B03", "Bafle", "1", "MDF 18 mm", "508 × 226"),
        ("B04", "Rejilla", "1", "MDF 12 mm", "500 × 210"),
        ("B05", "Frente textil", "1", "Lino + fieltro 14", "504 × 214"),
        ("B06", "Divisorio A", "1", "MDF 18 mm", "73 × 226"),
        ("B07", "Divisorio B", "1", "MDF 18 mm", "113 × 144"),
        ("B08", "Bahía techo", "1", "MDF 18 mm", "256 × 113"),
        ("B09", "Bahía frente", "1", "MDF 18 mm", "256 × 82"),
        ("B10", "Bahía lateral", "2", "MDF 18 mm", "113 × 82"),
        ("B11", "Puerta", "1", "MDF 18 mm", "200 × 64"),
        ("B12", "Bisel pantalla", "1", "Nogal 6 mm", "244 × 164"),
        ("B13", "Junta pantalla", "1", "Espuma EPDM 3 mm", "244 × 164"),
        ("B14", "Plantilla altavoces", "1", "MDF 6 mm", "540 × 260"),
    ]
    tabla(ax, 16, 254, ["CÓD.", "PIEZA", "CANT.", "MATERIAL", "MEDIDAS"], rows,
          [16, 62, 14, 54, 40], fs=4.6, rh=5.0)
    nota(ax, 208, 250, [
        "MONTAJE",
        "1. Cortar y lijar las piezas. Sellar los cantos.",
        "2. Curvar la banda en dos capas con cola y",
        "   plantilla; secar 24 h.",
        "3. Unir base y banda. Comprobar diagonal.",
        "4. Montar bahía, divisores y bafle.",
        "5. Cablear Pi 5, DigiAMP+ y pantalla.",
        "6. Cerrar la tapa con junta y 12 tornillos M4.",
        "7. Grapar el tejido a la rejilla y encajar.",
        "8. Montar bisel, asa, mando y patas.",
        "9. Probar estanqueidad y respuesta.",
    ], fs=4.7)
    nota(ax, 208, 150, [
        "ARCHIVOS",
        "16 DXF en salida/dxf (capas CORTE/TALADRO/",
        "POCKET/GRABADO), STEP y FCStd del modelo,",
        "8 hojas A3 en PDF y PNG, renders.",
        "",
        "Verificar los diámetros reales de los altavoces",
        "con la plantilla B14 antes de mecanizar.",
        "",
        "Tolerancia ±0,5 mm. No escalar en pantalla.",
    ], fs=4.7)
    s.save(pdf)


if __name__ == "__main__":
    main()
