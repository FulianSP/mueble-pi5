# -*- coding: utf-8 -*-
"""
PiConsole 6 - Edicion Horizonte (v3)
Juego de planos A3 (matplotlib -> PDF + PNG por hoja).

    python3 planos.py
"""
import os
import sys
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Circle, FancyArrowPatch, Circle as MCircle, FancyBboxPatch
from matplotlib.backends.backend_pdf import PdfPages
import matplotlib.image as mpimg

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
INK = "#141414"
GREY = "#666666"
LGREY = "#9a9a9a"
OAK = "#e6d2b0"
OAKD = "#7a5a34"
FAB = "#e2dbcb"
FABD = "#8f8878"
BLACK = "#2b2b2b"
BRASS = "#c9a24a"
RED = "#a33a2a"
TOTAL = 8


# ------------------------------------------------------------------ hoja
class Sheet:
    def __init__(self, titulo, subtitulo, hoja, escala="1:2", material="MDF 18 mm"):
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
                     "Edición Horizonte  ·  Raspberry Pi 5 + DigiAMP+ + Touch Display 2  ·  versión 3",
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
        ax.text(x0 + 2, y0 + 23, "PiConsole 6 · Horizonte", fontsize=6.6, weight="bold")
        ax.text(x0 + 2, y0 + 12, "Consola 820 × 220 × 240 mm", fontsize=4.9)
        ax.text(x0 + 102, y0 + 32, "ESCALA", fontsize=4.4, color=GREY)
        ax.text(x0 + 102, y0 + 23, escala, fontsize=6.6)
        ax.text(x0 + 142, y0 + 32, "MATERIAL", fontsize=4.4, color=GREY)
        ax.text(x0 + 142, y0 + 24, material, fontsize=5.2)
        ax.text(x0 + 102, y0 + 12, "03/12/2026", fontsize=4.9)
        ax.text(x0 + 142, y0 + 11, f"HOJA {hoja} / {TOTAL}", fontsize=5.6, weight="bold")
        ax.text(x0 + 2, y0 + 3, "Cotas en mm · tolerancia ±0,5 · no escalar en pantalla",
                fontsize=4.3, color=GREY)

    def save(self, pdf, png=True):
        pdf.savefig(self.fig)
        if png:
            self.fig.savefig(os.path.join(OUT, f"plano-{self.hoja:02d}.png"), dpi=125,
                             facecolor="white")
        plt.close(self.fig)


# ------------------------------------------------------------------ vista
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
                                  edgecolor=ec, hatch=hatch, lw=lw, alpha=alpha, zorder=z,
                                  linestyle=ls))

    def rect(self, x, y, w, h, **kw):
        self.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], **kw)

    def fillrect(self, x, y, w, h, fc=OAK, ec=INK, hatch=None, lw=0.5, z=0.6, ls="-",
                 alpha=1.0):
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

    def leader(self, x, y, tx, ty, text, fs=5.2, ha=None):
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


def nota(ax, x, y, lines, title=None, fs=5.5):
    if title:
        ax.text(x, y, title, fontsize=6.6, weight="bold", color=INK)
        y -= 5.2
    for ln in lines:
        ax.text(x, y, ln, fontsize=fs, color=INK, va="top")
        y -= fs * 0.62


def tabla(ax, x, y, cols, rows, widths, fs=4.8, rh=5.4, head_fc="#ececec"):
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


def swatch(ax, x, y, w, h, kind):
    if kind == "textil":
        ax.add_patch(Rectangle((x, y), w, h, facecolor=FAB, edgecolor=INK, lw=0.5))
        for i in range(int(w / 1.6)):
            ax.plot([x + i * 1.6, x + i * 1.6], [y, y + h], color="#cfc7b6", lw=0.25, alpha=0.9)
        for j in range(int(h / 1.6)):
            ax.plot([x, x + w], [y + j * 1.6, y + j * 1.6], color="#d7d0c0", lw=0.22, alpha=0.9)
    elif kind == "listones":
        ax.add_patch(Rectangle((x, y), w, h, facecolor="#f1e6d2", edgecolor=INK, lw=0.5))
        n = 14
        for i in range(n):
            xx = x + i * w / n
            ax.add_patch(Rectangle((xx + w / n * 0.10, y), w / n * 0.80, h,
                                   facecolor=OAK, edgecolor=OAKD, lw=0.3))
    else:
        ax.add_patch(Rectangle((x, y), w, h, facecolor="#343434", edgecolor=INK, lw=0.5))
        paso = 12.0 if w > 60 else 6.0
        rad = 1.5 if w > 60 else 0.9
        nx = int((w - 6) // paso) + 1
        ny = int((h - 6) // paso) + 1
        x0 = x + (w - (nx - 1) * paso) / 2
        y0 = y + (h - (ny - 1) * paso) / 2
        for i in range(nx):
            for j in range(ny):
                ax.add_patch(Circle((x0 + i * paso, y0 + j * paso), rad,
                                    facecolor="#b9b9b9", edgecolor="none"))


# ================================================================== 1 PORTADA
def p1(pdf):
    s = Sheet("La consola se tumba", "Tercera versión: pantalla apaisada, frente de lino y patas torneadas", 1,
              "—", "MDF + roble + latón")
    ax = s.ax

    img = mpimg.imread(os.path.join(OUT, "preview-horizonte.png"))
    ax.imshow(img, extent=(20, 252, 76, 248), aspect="auto", zorder=0.2)

    ax.text(262, 246, "EDICIÓN\nHORIZONTE", fontsize=17, weight="bold", va="top",
            linespacing=0.92)
    ax.text(262, 221, "PiConsole 6 · versión 3", fontsize=7.6, color=GREY)
    ax.plot([262, 405], [217, 217], lw=0.6, color=INK)

    ax.text(262, 210,
            "La v1 era una torre y la v2 una consola inclinada. La v3\n"
            "se tumba: 820 mm de ancho, 220 de alto y la pantalla de 7\"\n"
            "en horizontal. El frente de lino se enmarca en roble y el\n"
            "cuerpo se separa del suelo con cuatro patas torneadas.",
            fontsize=5.7, va="top", linespacing=1.5)

    datos = [
        ("Dimensiones", "820 × 220 × 240 mm"),
        ("Altura total", "340 mm (358 con el mando)"),
        ("Volumen neto", "2 × 7,56 L · Fb 55 Hz"),
        ("Puerto", "Ø40 × 135 mm, trasero"),
        ("Altavoces", "2 × (12 + 8 + 5 cm), 3 vías"),
        ("Pantalla", "7\" apaisada, 800 × 480"),
        ("Amplificación", "DigiAMP+ 2 × 35 W"),
        ("Peso estimado", "≈ 16 kg"),
    ]
    yy = 190
    for k, v in datos:
        ax.text(262, yy, k, fontsize=5.0, color=GREY)
        ax.text(262, yy - 3.7, v, fontsize=6.0, weight="bold")
        yy -= 8.6

    ax.text(262, 108, "TRES PIELES INTERCAMBIABLES", fontsize=6.2, weight="bold")
    for i, (kind, lab) in enumerate((("textil", "Lino crudo"),
                                     ("listones", "Listones de roble"),
                                     ("perforada", "Chapa perforada"))):
        swatch(ax, 262 + i * 48, 86, 43, 16, kind)
        ax.text(262 + i * 48, 82, lab, fontsize=5.0)

    ax.text(20, 66,
            "Qué cambia:  ·  pantalla apaisada en el centro del frente  ·  consola baja de 820 mm  ·  "
            "frente de lino enmarcado en roble\n"
            "·  cuatro patas torneadas de roble con regatón de latón  ·  tapa volada  ·  "
            "cuerpo gris cálido en lugar del negro.",
            fontsize=5.4, va="top", linespacing=1.55, color=INK)
    ax.text(20, 55,
            "Referencias de lenguaje (no de forma): Braun audio 308 · B&O Beovision Contour · "
            "Dieter Rams · credencias danesas de los 60 · JBL L100.",
            fontsize=4.7, color=GREY)
    s.save(pdf)


# ================================================================== 2 ALZADO / PERFIL
def p2(pdf):
    s = Sheet("Alzado y perfil", "Dimensiones, pantalla apaisada y posición de los seis altavoces", 2,
              "1:4", "MDF 18 + roble 18")
    ax = s.ax

    # ---------------------------------------------------------- alzado
    v = View(s, 135, 166, 0.25)
    v.fillrect(-P.W / 2, 0, P.W, P.H, fc="#8f8c84", ec=INK, lw=0.7)
    v.fillrect(-P.W / 2, P.H - P.T, P.W, P.T, fc=OAK, ec=INK, lw=0.6, z=0.8)
    v.fillrect(-P.W / 2, 0, P.W, P.T, fc="#77746c", ec=INK, lw=0.4, z=0.75)
    # rejilla de roble y lino
    v.fillrect(-P.GR_W / 2, P.GR_Y0, P.GR_W, P.GR_H, fc=OAK, ec=INK, lw=0.6, z=0.9)
    v.fillrect(-P.FAB_W / 2, 28, P.FAB_W, P.FAB_H, fc=FAB, ec="#8a8272", lw=0.4, z=1.0)
    # hueco y bisel
    v.fillrect(-P.GAP_W / 2, P.SCR_CY - P.GAP_H / 2, P.GAP_W, P.GAP_H,
               fc="#1a1a1a", ec=INK, lw=0.4, z=1.05)
    v.fillrect(-P.BEZ_W / 2, P.SCR_CY - P.BEZ_H / 2, P.BEZ_W, P.BEZ_H,
               fc=OAK, ec=INK, lw=0.6, z=1.1)
    v.fillrect(-P.WIN_W / 2, P.SCR_CY - P.WIN_H / 2, P.WIN_W, P.WIN_H,
               fc="#0b0f14", ec=INK, lw=0.4, z=1.2)
    # altavoces ocultos tras el lino
    for sg in (-1, 1):
        for d, xc in ((P.WOOF, P.X_WOOF), (P.MID, P.X_MID), (P.TWE, P.X_MID)):
            v.circle(sg * xc, d["y"], d["hole"] / 2, lw=0.4, ls=(0, (2, 2)),
                     color="#6d6a60")
    # patas
    for x in (-P.FOOT_X, P.FOOT_X):
        v.fill([(x - 23, 0), (x + 23, 0), (x + 14, -P.LEG_H), (x - 14, -P.LEG_H)],
               fc=OAK, ec=INK, lw=0.5, z=0.8)
        v.fillrect(x - 14, -P.LEG_H - 15, 28, 15, fc=BRASS, ec=INK, lw=0.4, z=0.8)
    # led
    v.line(-P.W / 2 + 4, -2, P.W / 2 - 4, -2, lw=1.2, color="#f0b45a")

    v.dim_h(-P.W / 2, P.W / 2, -140, yref=-120, text="820")
    v.dim_h(-P.W / 2 - 5, P.W / 2 + 5, 235, yref=220, text="830")
    v.dim_v(-P.W / 2 - 20, 0, P.H, xref=-P.W / 2, text="220")
    v.dim_v(-P.W / 2 - 52, -P.LEG_H - 15, P.H, xref=-P.W / 2, text="340")
    v.dim_h(-P.BEZ_W / 2, P.BEZ_W / 2, 196, yref=P.SCR_CY + P.BEZ_H / 2, text="220")
    v.dim_v(P.BEZ_W / 2 + 14, P.SCR_CY - P.BEZ_H / 2, P.SCR_CY + P.BEZ_H / 2,
            xref=P.BEZ_W / 2, text="140")
    v.leader(0, P.SCR_CY, 135, 150, "Ventana 172 × 102", fs=4.6, ha="left")

    ax.text(135, 110, "ALZADO FRONTAL  ·  F01 + G01 + Z01", fontsize=6.2,
            weight="bold", ha="center")
    ax.text(135, 105.5, "El lino oculta los altavoces: se dibujan en trazo discontinuo.",
            fontsize=4.8, ha="center", color=GREY)

    # ---------------------------------------------------------- perfil
    w = View(s, 330, 166, 0.25)
    w.fill([(0, 0), (P.D, 0), (P.D, P.H), (0, P.H)], fc="#8f8c84", ec=INK, lw=0.7, z=0.6)
    w.fillrect(0, 0, P.D_FRONT, P.T, fc="#77746c", ec=INK, lw=0.4, z=0.75)
    w.fill([(0, P.H - P.T), (P.D_FRONT + 7, P.H - P.T), (P.D_FRONT + 7, P.H), (0, P.H)],
           fc=OAK, ec=INK, lw=0.6, z=0.8)
    # puerta trasera
    w.fillrect(-P.T, 25, P.T, P.DOOR_H, fc=OAK, ec=INK, lw=0.5, z=0.85)
    # rejilla, lino y bisel
    w.fillrect(P.D, P.GR_Y0, P.GR_T, P.GR_H, fc=OAK, ec=INK, lw=0.5, z=0.9)
    w.fillrect(P.D + P.GR_T, 28, 1, P.FAB_H, fc=FAB, ec=INK, lw=0.3, z=1.0)
    w.fillrect(P.D + P.BEZ_REB_D - P.SCR_D, P.SCR_CY - P.SCR_H / 2, P.SCR_D, P.SCR_H,
               fc="#16232b", ec=INK, lw=0.3, z=1.05)
    w.fillrect(P.D, P.SCR_CY - P.BEZ_H / 2, P.BEZ_T, P.BEZ_H,
               fc=OAK, ec=INK, lw=0.5, z=1.1)
    # puerto oculto
    w.fillrect(0, P.PORT_Y - P.PORT_D / 2, P.PORT_TUBE, P.PORT_D,
               fc="none", ec="#d8d8d8", lw=0.4, ls=(0, (2, 2)), z=0.95)
    # patas
    for z in (P.FOOT_Z, P.D - P.FOOT_Z):
        w.fill([(z - 23, 0), (z + 23, 0), (z + 14, -P.LEG_H), (z - 14, -P.LEG_H)],
               fc=OAK, ec=INK, lw=0.5, z=0.8)
        w.fillrect(z - 14, -P.LEG_H - 15, 28, 15, fc=BRASS, ec=INK, lw=0.4, z=0.8)
    # mando sobre la tapa
    w.fillrect(P.KNOB_Z - P.KNOB_D / 2, P.H, P.KNOB_D, P.KNOB_H,
               fc=BRASS, ec=INK, lw=0.5, z=0.9)
    w.line(P.KNOB_Z - P.KNOB_D / 2, P.H + 2, P.KNOB_Z + P.KNOB_D / 2, P.H + 2,
           lw=0.4, color="#8a6a20")
    # led
    w.line(2, -2, P.D - 2, -2, lw=1.2, color="#f0b45a")

    w.dim_h(0, P.D_FRONT, 245, yref=P.H, text="253")
    w.dim_h(0, P.D, -140, yref=0, text="240")
    w.dim_v(-30, 0, P.H, xref=0, text="220")
    w.dim_v(-54, -P.LEG_H - 15, P.H, xref=0, text="340")
    w.dim_v(P.KNOB_Z + P.KNOB_D / 2 + 8, P.H, P.H + P.KNOB_H, text="18")

    ax.text(330, 110, "PERFIL DERECHO  ·  fondo 240 / 253 mm", fontsize=6.2,
            weight="bold", ha="center")
    ax.text(330, 105.5, "La tapa vuela 7 mm al frente; el mando suma 18 mm de altura.",
            fontsize=4.8, ha="center", color=GREY)

    # ---------------------------------------------------------- tabla
    rows = [
        ("Grave", "±323", "112", "105", "122", "58"),
        ("Medio", "±196", "144", "72", "88", "38"),
        ("Agudo", "±196", "52", "46", "58", "28"),
    ]
    tabla(ax, 24, 74, ["Altavoz", "X", "Y", "Ø corte", "Ø ext.", "Fondo"],
          rows, [26, 18, 16, 20, 20, 18], fs=4.5, rh=4.9)
    nota(ax, 150, 80, [
        "X e Y en mm desde el eje y la base del cuerpo.",
        "Los Ø exteriores son de referencia: medir los altavoces",
        "reales antes de mecanizar el frontal.",
        "Cámaras: 2 × 259 mm + central 230 mm; divisores de 18 mm.",
        "Pantalla: módulo 193 × 111 mm; ventana útil 172 × 102 mm.",
    ], title="POSICIÓN DE LOS ALTAVOCES", fs=4.7)
    s.save(pdf)


# ================================================================== 3 PLANTA
def p3(pdf):
    s = Sheet("Planta", "Tapa volada, reparto de bahías y recorrido del aire", 3, "1:4",
              "Roble 18 + MDF 18")
    ax = s.ax

    def tag(x, y, n, r=5.0):
        ax.add_patch(Circle((x, y), r, facecolor="white", edgecolor=INK, lw=0.6, zorder=6))
        ax.text(x, y, str(n), fontsize=4.6, ha="center", va="center",
                weight="bold", zorder=7)

    v = View(s, 150, 150, 0.25)
    # tapa volada (transparente para ver el interior)
    v.fillrect(-P.W / 2 - 5, 0, P.W + 10, P.D_FRONT + 7,
               fc=OAK, ec=INK, lw=0.6, alpha=0.22, z=0.4)
    # cuerpo
    v.fillrect(-P.W / 2, 0, P.W, P.D, fc="#f6f2ea", ec=INK, lw=0.6, z=0.6)
    for x in (-P.W / 2, P.W / 2 - P.T):
        v.fillrect(x, 0, P.T, P.D, fc="#8f8c84", ec=INK, lw=0.4, z=0.8)
    v.fillrect(-P.IW / 2, 0, P.IW, P.T, fc="#77746c", ec=INK, lw=0.4, z=0.85)
    v.fillrect(-P.IW / 2, P.D - P.T, P.IW, P.T, fc="#77746c", ec=INK, lw=0.4, z=0.85)
    for x in (P.X_DIV_L, P.X_DIV_R):
        v.fillrect(x, P.T, P.T, P.ID, fc="#77746c", ec=INK, lw=0.4, z=0.85)
    # puerta trasera
    v.fillrect(-P.DOOR_W / 2, -P.T, P.DOOR_W, P.T, fc=OAK, ec=INK, lw=0.5, z=0.9)
    # rejilla, lino y bisel
    v.fillrect(-P.GR_W / 2, P.D, P.GR_W, P.GR_T, fc=OAK, ec=INK, lw=0.5, z=0.95)
    v.fillrect(-P.FAB_W / 2, P.D + P.GR_T, P.FAB_W, 1, fc=FAB, ec=INK, lw=0.2, z=1.0)
    v.fillrect(-P.BEZ_W / 2, P.D, P.BEZ_W, P.BEZ_T, fc=OAK, ec=INK, lw=0.5, z=1.05)
    v.fillrect(-P.WIN_W / 2, P.D, P.WIN_W, 6, fc="#0b0f14", ec=INK, lw=0.3, z=1.1)

    # altavoces y tubos ocultos (trazo discontinuo)
    for sg in (-1, 1):
        xw, xm = sg * P.X_WOOF, sg * P.X_MID
        for d, xc in ((P.WOOF, xw), (P.MID, xm), (P.TWE, xm)):
            v.fillrect(xc - d["od"] / 2, P.D - P.T - d["depth"], d["od"], d["depth"],
                       fc="white", ec=GREY, lw=0.35, ls=(0, (2, 2)), z=0.7)
        v.fillrect(xw - P.PORT_D / 2, 0, P.PORT_D, P.PORT_TUBE,
                   fc="white", ec=GREY, lw=0.35, ls=(0, (2, 2)), z=0.7)
        v.fillrect(xm - P.MID_CUP_D / 2, P.D - P.T - P.MID_CUP_L, P.MID_CUP_D, P.MID_CUP_L,
                   fc="white", ec=GREY, lw=0.35, ls=(0, (2, 2)), z=0.72)
    # patas y mando
    for x in (-P.FOOT_X, P.FOOT_X):
        for z in (P.FOOT_Z, P.D - P.FOOT_Z):
            v.circle(x, z, 23, lw=0.4, ls=(0, (1, 1.5)), color="#555555")
    v.circle(0, P.KNOB_Z, P.KNOB_D / 2, lw=0.6)
    v.circle(0, P.KNOB_Z, P.KNOB_D / 2 + 2, lw=0.35, ls=(0, (1.5, 1.5)))

    # cotas
    v.dim_h(-P.W / 2 - 5, P.W / 2 + 5, 272, yref=260, text="830")
    v.dim_h(-P.W / 2, P.W / 2, -24, yref=0, text="820")
    v.dim_h(-P.IW / 2, -P.IW / 2 + P.CH_W, -8, yref=0, text="259")
    v.dim_h(P.IW / 2 - P.CH_W, P.IW / 2, -8, yref=0, text="259")
    v.dim_h(-P.CTR_W / 2, P.CTR_W / 2, 30, yref=0, text="230")
    v.dim_v(P.W / 2 + 22, 0, P.D_FRONT + 7, xref=P.W / 2 + 5, text="260")
    v.dim_v(P.W / 2 + 42, 0, P.D_FRONT, xref=P.W / 2 + 5, text="253")
    v.dim_v(P.W / 2 + 62, 0, P.D, xref=P.W / 2 + 5, text="240")

    # llamadas
    for (x, y, n) in ((-P.X_WOOF, P.PORT_Y, 1),
                      (-P.X_MID, P.D - P.T - P.MID_CUP_L / 2, 2),
                      (0, P.KNOB_Z, 3),
                      (0, -P.T / 2, 4),
                      (P.FOOT_X, P.FOOT_Z, 5)):
        px, py = v.P(x, y)
        tag(px, py, n)

    nota(ax, 300, 252, [
        "1  Puerto bass-reflex Ø40 × 135 (2)",
        "2  Cámara de medios PVC Ø110 × 100 (2)",
        "3  Mando de volumen Ø42",
        "4  Puerta de servicio 140 × 170",
        "5  Patas torneadas Ø46 → Ø28 (4)",
    ], title="LECTURA DE LA PLANTA", fs=4.9)
    nota(ax, 300, 208, [
        "La tapa de roble cubre el cuerpo y vuela",
        "5 mm por cada lado y 7 mm al frente.",
        "",
        "Las cámaras se sellan salvo por el puerto.",
        "La bahía central (230 mm) aloja la Pi 5,",
        "el DigiAMP+ y el cableado; la puerta",
        "trasera da acceso.",
        "",
        "Los puertos quedan en la trasera, a 42 mm",
        "de la base. Deja 100 mm hasta la pared.",
    ], title="NOTAS", fs=4.6)

    ax.text(150, 120, "PLANTA SUPERIOR  ·  escala 1:4", fontsize=6.2,
            weight="bold", ha="center")
    s.save(pdf)


# ================================================================== 4 SECCIONES
def p4(pdf):
    s = Sheet("Secciones", "B-B por el eje de una cámara · A-A horizontal por la pantalla", 4,
              "1:3,5 / 1:5", "MDF 18 mm")
    ax = s.ax

    cut = dict(fc="#f6f1e7", hatch="//", ec="#8a8a8a", lw=0.5)

    # ---------------------------------------------------------- B-B
    v = View(s, 105, 180, 0.2857)
    v.fill([(0, 0), (P.D_FRONT, 0), (P.D_FRONT, P.T), (0, P.T)], **cut, z=0.8)
    v.fill([(0, P.T), (P.T, P.T), (P.T, P.H - P.T), (0, P.H - P.T)], **cut, z=0.8)
    v.fill([(0, P.H - P.T), (P.D_FRONT + 7, P.H - P.T), (P.D_FRONT + 7, P.H), (0, P.H)],
           **cut, z=0.8)
    v.fill([(P.D - P.T, P.T), (P.D, P.T), (P.D, P.H - P.T), (P.D - P.T, P.H - P.T)],
           **cut, z=0.85)
    v.fill([(P.D, P.GR_Y0), (P.D + P.GR_T, P.GR_Y0), (P.D + P.GR_T, P.GR_Y0 + P.GR_H),
            (P.D, P.GR_Y0 + P.GR_H)], **cut, z=0.85)
    v.fillrect(P.D + P.GR_T, 28, 1, P.FAB_H, fc=FAB, ec=INK, lw=0.3, z=0.9)
    # refuerzo superior (60 de fondo x 12 de alto)
    v.fillrect(P.T, P.H - P.T - 12, 60, 12, **cut, z=0.9)
    # puerto: brida, tubo y alma
    v.fillrect(-5, P.PORT_Y - 27.5, 5, 55, fc="#f4f2ea", hatch="\\\\",
               ec="#8a8a8a", lw=0.4, z=0.94)
    v.fillrect(-5, P.PORT_Y - P.PORT_D / 2, P.PORT_TUBE + 5, P.PORT_D,
               fc="#f4f2ea", hatch="\\\\", ec="#8a8a8a", lw=0.4, z=0.95)
    v.fillrect(3, P.PORT_Y - P.PORT_D / 2 + 3, P.PORT_TUBE - 3, P.PORT_D - 6,
               fc="white", ec=INK, lw=0.3, z=1.0)
    # grave (corte por su eje)
    v.fillrect(P.D - P.T - P.WOOF["depth"], P.WOOF["y"] - P.WOOF["od"] / 2,
               P.WOOF["depth"], P.WOOF["od"], fc="#3f3f3f", ec=INK, lw=0.4, z=1.05)
    # pata proyectada
    v.fill([(P.FOOT_Z - 23, 0), (P.FOOT_Z + 23, 0), (P.FOOT_Z + 14, -P.LEG_H),
            (P.FOOT_Z - 14, -P.LEG_H)], fc=OAK, ec=INK, lw=0.4,
           ls=(0, (2, 2)), z=0.8, alpha=0.35)
    v.fillrect(P.FOOT_Z - 14, -P.LEG_H - 15, 28, 15, fc=BRASS, ec=INK, lw=0.4,
               ls=(0, (2, 2)), z=0.8, alpha=0.35)
    v.line(2, -2, P.D - 2, -2, lw=1.2, color="#f0b45a")

    v.dim_h(0, P.D_FRONT, -140, yref=0, text="253")
    v.dim_h(P.T, P.D - P.T, -155, yref=0, text="204")
    v.dim_v(-14, 0, P.H, xref=0, text="220")
    v.dim_v(-42, P.T, P.H - P.T, xref=0, text="184")
    v.dim_h(0, P.PORT_TUBE, P.PORT_Y + 30, yref=P.PORT_Y, text="135")
    v.dim_v(P.PORT_TUBE + 12, P.PORT_Y - P.PORT_D / 2, P.PORT_Y + P.PORT_D / 2, text="40")
    v.dim_h(P.T, P.T + 60, P.H - P.T - 24, yref=P.H - P.T - 12, text="60")
    v.dim_v(P.T + 70, P.H - P.T - 12, P.H - P.T, text="12")

    v.leader(60, 40, 92, 100, "Puerto Ø40 × 135\na 42 mm de la base", fs=4.2, ha="left")
    v.leader(190, 160, 120, 160, "Grave 12 cm\nØ122 / corte 105", fs=4.2, ha="right")
    v.leader(48, 196, 92, 184, "Refuerzo 259 × 60 × 12", fs=4.2, ha="left")

    ax.text(105, 118, "SECCIÓN B-B  ·  cámara izquierda", fontsize=5.9,
            weight="bold", ha="center")
    ax.text(105, 113, "Volumen neto 7,565 L · Fb 55 Hz", fontsize=4.7,
            ha="center", color=GREY)

    # ---------------------------------------------------------- A-A
    w = View(s, 310, 175, 0.20)
    # trasero, bafle y rejilla
    w.fillrect(-P.IW / 2, 0, P.IW, P.T, **cut)
    w.fillrect(-P.IW / 2, P.D - P.T, P.IW, P.T, **cut)
    w.fillrect(-P.W / 2, P.D, P.W, P.GR_T, **cut)
    # laterales y divisores
    for x in (-P.W / 2, P.W / 2 - P.T):
        w.fillrect(x, 0, P.T, P.D, **cut)
    for x in (P.X_DIV_L, P.X_DIV_R):
        w.fillrect(x, P.T, P.T, P.ID, **cut)
    # huecos de los altavoces en la rejilla (corte a y = 110)
    for sg in (-1, 1):
        xw, xm = sg * P.X_WOOF, sg * P.X_MID
        w.fillrect(xw - 67.97, P.D, 2 * 67.97, P.GR_T, fc="white", ec="none", z=0.96)
        w.fillrect(xm - 33.88, P.D, 2 * 33.88, P.GR_T, fc="white", ec="none", z=0.96)
    w.fillrect(-P.GAP_W / 2, P.D, P.GAP_W, P.GR_T, fc="white", ec="none", z=0.96)
    # lino fuera del hueco central
    for x0, x1 in ((-P.FAB_W / 2, -P.GAP_W / 2), (P.GAP_W / 2, P.FAB_W / 2)):
        w.fillrect(x0, P.D + P.GR_T, x1 - x0, 1, fc=FAB, ec=INK, lw=0.3, z=0.97)
    # pantalla y bisel
    w.fillrect(-P.SCR_W / 2, P.D + P.BEZ_REB_D - P.SCR_D, P.SCR_W, P.SCR_D,
               fc="#16232b", ec=INK, lw=0.4, z=0.98)
    for x in (-P.BEZ_W / 2, P.WIN_W / 2):
        w.fillrect(x, P.D, P.BEZ_W / 2 - P.WIN_W / 2, P.BEZ_T,
                   fc=OAK, ec=INK, lw=0.5, z=1.0)
    # tubos de medios y altavoces
    for sg in (-1, 1):
        xm = sg * P.X_MID
        w.fillrect(xm - 43.20, P.D - P.T - P.MID_CUP_L, 2 * 43.20, P.MID_CUP_L,
                   **cut, z=0.9)
        w.fillrect(xm - 40.20, P.D - P.T - P.MID_CUP_L + 3, 2 * 40.20, P.MID_CUP_L - 3,
                   fc="white", ec=INK, lw=0.3, z=0.91)
        w.fillrect(xm - 27.93, P.D - P.T - P.MID["depth"], 2 * 27.93, P.MID["depth"],
                   fc="#3f3f3f", ec=INK, lw=0.3, z=0.92)
        xw = sg * P.X_WOOF
        w.fillrect(xw - 60.97, P.D - P.T - P.WOOF["depth"], 2 * 60.97, P.WOOF["depth"],
                   fc="#3f3f3f", ec=INK, lw=0.3, z=0.92)

    w.dim_h(-P.W / 2, P.W / 2, 272, text="820")
    w.dim_h(-P.IW / 2, -P.IW / 2 + P.CH_W, -40, text="259")
    w.dim_h(-P.CTR_W / 2, P.CTR_W / 2, -40, text="230")
    w.dim_v(-P.W / 2 - 10, 0, P.D_FRONT, text="253")

    ax.text(310, 150, "SECCIÓN A-A  ·  y = 110 mm", fontsize=5.9,
            weight="bold", ha="center")
    ax.text(310, 145.5, "La bahía central queda libre para la electrónica.",
            fontsize=4.7, ha="center", color=GREY)

    nota(ax, 250, 135, [
        "• El bafle F01 se atornilla y encola entre laterales, base y trasero.",
        "• El frente (G01 + lino + Z01) es un sándwich desmontable de 13 mm.",
        "• Las cámaras se sellan con silicona neutra en todas las juntas.",
        "• El tubo de medios se pega por detrás del altavoz de 8 cm y se cierra",
        "  en su extremo posterior: cámara propia de 0,95 L.",
        "• El puerto Ø40 × 135 se pega desde el interior; la brida tapa el canto.",
        "• La pantalla se sujeta con espuma de 15 mm y la placa Z02 desde atrás.",
    ], fs=4.6)
    s.save(pdf)


# ================================================================== 5 DESPIECE
def p5(pdf):
    s = Sheet("Despiece y lista de corte", "Todas las piezas, su cantidad y su material", 5, "—",
              "MDF · roble · acero")
    ax = s.ax
    img = mpimg.imread(os.path.join(OUT, "preview-despiece.png"))
    ax.imshow(img, extent=(20, 250, 80, 250), aspect="auto", zorder=0.2)

    rows = [
        ("L01/L02", "Lateral", "2", "MDF 18", "240 × 184"),
        ("B01", "Base", "1", "MDF 18", "820 × 253"),
        ("T01", "Tapa", "1", "Roble 18", "830 × 260"),
        ("F01", "Bafle", "1", "MDF 18", "784 × 184"),
        ("R01", "Trasero", "1", "MDF 18", "784 × 184"),
        ("D01/D02", "Divisorio", "2", "MDF 18", "204 × 184"),
        ("G01", "Rejilla", "1", "Roble 12", "820 × 184"),
        ("G02", "Piel listones", "1", "Roble 12", "820 × 184"),
        ("G03", "Piel perforada", "1", "Acero 1,5", "820 × 184"),
        ("Z01", "Bisel", "1", "Roble 13", "220 × 140"),
        ("Z02", "Tapa pantalla", "1", "MDF 3", "200 × 118"),
        ("M01", "Puerta", "1", "Roble 18", "140 × 170"),
        ("R02/R03", "Refuerzo", "2", "MDF 12", "259 × 60"),
    ]
    tabla(ax, 256, 246, ["Cód.", "Pieza", "Cant.", "Material", "Medidas"],
          rows, [16, 42, 10, 26, 52], fs=4.4, rh=5.2)

    nota(ax, 256, 168, [
        "No incluidos en la lista de corte:",
        "• 4 patas de roble torneadas Ø46 → Ø28 × 105 mm.",
        "• 4 regatones de latón Ø28 × 15 mm.",
        "• 8 imanes Ø10 × 3 en la rejilla y 4 en el bisel,",
        "  con sus parejas alojadas en el bafle (24 en total).",
        "• Tubos PVC Ø40 × 135 (puertos) y Ø110 × 100 (medios).",
        "• Lino acústico, junta de 2 mm, tira LED 2700 K,",
        "  encoder y fuente de 19 V.",
        "",
        "Los DXF incluyen contornos, taladros y alojamientos",
        "de imanes en capas separadas (CORTE, TALADRO,",
        "POCKET, GRABADO).",
        "",
        "Todo cabe en 1 tablero de MDF de 2440 × 1220,",
        "1 tablero de roble de 2440 × 610 y un retal de 12 mm.",
    ], title="NOTAS DE CORTE", fs=4.7)

    ax.text(20, 66, "CORTE AXONOMÉTRICO  ·  sin escala", fontsize=6.2, weight="bold")
    s.save(pdf)


# ================================================================== 6 FRENTE
def p6(pdf):
    s = Sheet("Frente de lino", "Rejilla, bisel y pantalla: el sándwich desmontable", 6,
              "1:4 / 1:2 / 1:1", "Roble + MDF + lino")
    ax = s.ax

    ax.text(24, 254,
            "El frente es un sándwich de 13 mm: bafle fijo de 18 mm, rejilla de roble de 12 mm\n"
            "con el lino tensado y bisel de roble de 13 mm enrasado. La rejilla se sujeta con\n"
            "ocho imanes y el bisel con cuatro: no hay tornillos a la vista.",
            fontsize=5.0, va="top", linespacing=1.5, color=INK)

    # ---------------------------------------------------------- rejilla 1:4
    r = View(s, 115, 188, 0.25)
    r.fillrect(-P.GR_W / 2, 0, P.GR_W, P.GR_H, fc=OAK, ec=INK, lw=0.6, z=0.7)
    r.fillrect(-P.FAB_W / 2, 10, P.FAB_W, P.FAB_H, fc=FAB, ec="#8a8272", lw=0.4, z=0.8)
    r.fillrect(-P.GAP_W / 2, P.SCR_CY - P.GAP_H / 2 - P.GR_Y0, P.GAP_W, P.GAP_H,
               fc="#1a1a1a", ec=INK, lw=0.4, z=0.85)
    for sg in (-1, 1):
        for d, xc in ((P.WOOF, P.X_WOOF), (P.MID, P.X_MID), (P.TWE, P.X_MID)):
            r.circle(sg * xc, d["y"] - P.GR_Y0, d["hole"] / 2, lw=0.45, color="#6f6552")
    for x in (-370, 370, -135, 135):
        for y in (30, 190):
            r.circle(x, y - P.GR_Y0, P.MAG_D / 2, lw=0.4, color="#8a7a5c")
            r.dot(x, y - P.GR_Y0, 1.0, fc="#8a7a5c")

    r.dim_h(-P.GR_W / 2, P.GR_W / 2, -12, yref=0, text="820")
    r.dim_v(P.GR_W / 2 + 10, 0, P.GR_H, text="184")
    r.dim_h(-P.GAP_W / 2, P.GAP_W / 2,
            P.SCR_CY + P.GAP_H / 2 - P.GR_Y0 + 8,
            yref=P.SCR_CY + P.GAP_H / 2 - P.GR_Y0, text="224")
    r.dim_v(-P.GAP_W / 2 - 8, P.SCR_CY - P.GAP_H / 2 - P.GR_Y0,
            P.SCR_CY + P.GAP_H / 2 - P.GR_Y0, text="144", side=-1)

    r.text(-P.X_WOOF, P.WOOF["y"] - P.GR_Y0, "Ø136", fs=4.0, color="#444444")
    r.text(-P.X_MID, P.MID["y"] - P.GR_Y0, "Ø96", fs=3.8, color="#444444")
    r.text(-P.X_MID, P.TWE["y"] - P.GR_Y0, "Ø66", fs=3.6, color="#444444")

    ax.text(115, 169, "REJILLA G01  ·  roble 12 mm  ·  1:4", fontsize=5.8,
            weight="bold", ha="center")
    ax.text(115, 164.5, "El lino se tensa sobre la cara exterior; los imanes van ciegos por detrás.",
            fontsize=4.5, ha="center", color=GREY)

    # ---------------------------------------------------------- bisel 1:2
    b = View(s, 320, 215, 0.5)
    b.fillrect(-P.BEZ_W / 2, -P.BEZ_H / 2, P.BEZ_W, P.BEZ_H, fc=OAK, ec=INK, lw=0.6, z=0.7)
    b.fillrect(-P.WIN_W / 2, -P.WIN_H / 2, P.WIN_W, P.WIN_H, fc="#0b0f14", ec=INK, lw=0.5, z=0.9)
    b.rect(-P.BEZ_REB_W / 2, -P.BEZ_REB_H / 2, P.BEZ_REB_W, P.BEZ_REB_H,
           lw=0.4, ls=(0, (2, 2)), color="#8a7a5c")
    for x in (-105, 105):
        b.circle(x, 0, P.MAG_D / 2, lw=0.5, color="#8a7a5c")
        b.dot(x, 0, 1.0, fc="#8a7a5c")
    for y in (-63, 64):
        b.circle(0, y, P.MAG_D / 2, lw=0.5, color="#8a7a5c")
        b.dot(0, y, 1.0, fc="#8a7a5c")
    b.dim_h(-P.BEZ_W / 2, P.BEZ_W / 2, -P.BEZ_H / 2 - 10, text="220")
    b.dim_v(P.BEZ_W / 2 + 10, -P.BEZ_H / 2, P.BEZ_H / 2, text="140")
    b.dim_h(-P.WIN_W / 2, P.WIN_W / 2, P.WIN_H / 2 + 8, yref=P.WIN_H / 2, text="172")
    b.dim_v(P.WIN_W / 2 + 8, -P.WIN_H / 2, P.WIN_H / 2, text="102")

    ax.text(320, 168, "BISEL Z01  ·  roble 13 mm  ·  1:2", fontsize=5.8,
            weight="bold", ha="center")
    ax.text(320, 163.5, "Ventana 172 × 102 · 4 imanes · rebaje trasero 196 × 114 × 6",
            fontsize=4.5, ha="center", color=GREY)

    # ---------------------------------------------------------- detalle 1:1
    d = View(s, 78, 100, 1.0)
    y0 = 0
    d.fillrect(P.D - P.T, y0, P.T, 60, fc="#ddd3c2", hatch="//", ec="#8a8a8a", lw=0.5, z=0.7)
    d.fillrect(P.D, y0, P.GR_T, 60, fc=OAK, ec=INK, lw=0.5, z=0.8)
    d.fillrect(P.D + P.GR_T, y0, 1, 60, fc=FAB, ec=INK, lw=0.3, z=0.9)
    # el bisel se ve en la vista 1:2; aquí solo el borde del sándwich
    d.fillrect(P.D - P.MAG_T, y0 + 40, P.MAG_T, P.MAG_D, fc="#555555", ec=INK, lw=0.3, z=1.1)
    d.fillrect(P.D, y0 + 40, P.MAG_T, P.MAG_D, fc="#555555", ec=INK, lw=0.3, z=1.1)

    d.dim_h(P.D - P.T, P.D, -8, yref=0, text="18")
    d.dim_h(P.D, P.D + P.GR_T, -8, yref=0, text="12")
    d.dim_h(P.D + P.GR_T, P.D_FRONT, -8, yref=0, text="1")

    ax.text(315, 86, "DETALLE D1  ·  sección horizontal por el borde · 1:1",
            fontsize=5.4, weight="bold", ha="center")
    d.leader(P.D + P.MAG_T / 2, y0 + 45, P.D + 40, y0 + 50, "Imán Ø10", fs=4.3, ha="left")
    d.leader(P.D + P.GR_T + 0.5, y0 + 10, P.D + 40, y0 + 22, "Lino 1 mm", fs=4.3, ha="left")
    d.leader(P.D + 6, y0 + 6, P.D + 40, y0 - 2, "Rejilla G01", fs=4.3, ha="left")

    nota(ax, 24, 156, [
        "1. Pegar los imanes en la rejilla y en el bafle con epoxi,",
        "   comprobando la polaridad con un imán testigo.",
        "2. Tensar el lino sobre la rejilla y graparlo por detrás.",
        "3. Colocar el bisel en el hueco central, enrasado con el lino.",
        "4. La pantalla entra desde atrás y se apoya en espuma de 15 mm;",
        "   la placa Z02 la sujeta atornillada al bafle.",
        "",
        "Para cambiar la piel, retirar la rejilla tirando de un tirador",
        "de tela: los imanes la sueltan sin herramientas.",
    ], title="MONTAJE DEL FRENTE", fs=4.5)
    s.save(pdf)


# ================================================================== 7 TRASERA / PATAS / CONEXION
def p7(pdf):
    s = Sheet("Trasera, patas y conexionado", "Puerta de servicio, apoyo y esquema eléctrico", 7,
              "1:4 / 1:2", "Roble + latón")
    ax = s.ax

    # ---------------------------------------------------------- trasera
    r = View(s, 118, 200, 0.25)
    r.fillrect(-P.W / 2, 0, P.W, P.H, fc="#8f8c84", ec=INK, lw=0.6, z=0.6)
    r.fillrect(-P.W / 2 - 5, P.H - P.T, P.W + 10, P.T, fc=OAK, ec=INK, lw=0.5, z=0.8)
    r.fillrect(-P.DOOR_W / 2, 25, P.DOOR_W, P.DOOR_H, fc=OAK, ec=INK, lw=0.6, z=0.9)
    for x in (-P.X_WOOF, P.X_WOOF):
        r.circle(x, P.PORT_Y, P.PORT_D / 2, lw=0.7, color="#f2f0e8")
        r.circle(x, P.PORT_Y, P.PORT_D / 2 - 3, lw=0.3, color="#999999")
    r.circle(0, P.FAN_Y, 19.0, lw=0.6, color="#f2f0e8")
    r.circle(P.JACK_X, P.JACK_Y, P.JACK_D / 2, lw=0.5, color="#f2f0e8")
    r.rect(P.SW_X - P.SW_W / 2, P.SW_Y - P.SW_H / 2, P.SW_W, P.SW_H,
           lw=0.5, color="#f2f0e8")
    for sx in (-1, 1):
        for sy in (45, 110, 175):
            r.circle(sx * 60, sy, 2.2, lw=0.4, color="#f2f0e8")
    r.text(P.X_WOOF, P.PORT_Y - 34, "Ø40", fs=4.2)
    r.text(P.X_WOOF, P.PORT_Y + 34, "puerto", fs=4.0)
    r.text(-P.X_WOOF, P.PORT_Y - 34, "Ø40", fs=4.2)
    r.text(-P.X_WOOF, P.PORT_Y + 34, "puerto", fs=4.0)
    r.text(0, P.FAN_Y + 26, "Ø40", fs=4.2)
    r.text(P.JACK_X + 16, P.JACK_Y, "DC", fs=4.0, ha="left")
    r.text(P.SW_X + 16, P.SW_Y, "ON/OFF", fs=4.0, ha="left")
    r.dim_h(-P.W / 2, P.W / 2, -14, yref=0, text="820")
    r.dim_v(P.W / 2 + 10, 0, P.H, text="220")
    r.dim_h(-P.DOOR_W / 2, P.DOOR_W / 2, P.DOOR_H + 12,
            yref=P.DOOR_H + 25, text="140")

    ax.text(115, 164, "TRASERA  ·  puerta de servicio", fontsize=5.8,
            weight="bold", ha="center")
    ax.text(115, 159.5, "Roble 140 × 170 · 6 tornillos M4 · junta de 2 mm", fontsize=4.5,
            ha="center", color=GREY)

    # ---------------------------------------------------------- pata 1:2
    k = View(s, 320, 250, 0.5)
    k.fill([(-23, 0), (23, 0), (14, -P.LEG_H), (-14, -P.LEG_H)],
           fc=OAK, ec=INK, lw=0.6, z=0.8)
    k.fillrect(-14, -P.LEG_H - 15, 28, 15, fc=BRASS, ec=INK, lw=0.5, z=0.9)
    k.line(-40, 0, 40, 0, lw=0.4, color=INK)
    k.dim_h(-23, 23, 8, yref=0, text="46")
    k.dim_h(-14, 14, -P.LEG_H - 22, yref=-P.LEG_H, text="28")
    k.dim_v(36, 0, -P.LEG_H, text="105")
    k.dim_v(52, -P.LEG_H, -P.LEG_H - 15, text="15")
    ax.text(320, 182, "PATA  ·  roble torneado  ·  1:2", fontsize=5.8,
            weight="bold", ha="center")
    ax.text(320, 177.5, "Ø46 → Ø28 · regatón de latón Ø28 × 15", fontsize=4.5,
            ha="center", color=GREY)

    # ---------------------------------------------------------- mando 1:1
    m = View(s, 320, 140, 1.0)
    m.fillrect(-30, -4, 60, 4, fc=OAK, ec=INK, lw=0.4, z=0.6)
    m.fillrect(-P.KNOB_D / 2, 0, P.KNOB_D, P.KNOB_H, fc=BRASS, ec=INK, lw=0.5, z=0.9)
    m.fillrect(-P.KNOB_D / 2 - 2, 0, 4, 2, fc="#8a6a20", ec=INK, lw=0.3, z=1.0)
    m.fillrect(P.KNOB_D / 2 - 2, 0, 4, 2, fc="#8a6a20", ec=INK, lw=0.3, z=1.0)
    m.dim_h(-P.KNOB_D / 2, P.KNOB_D / 2, P.KNOB_H + 8, yref=P.KNOB_H, text="42")
    m.dim_v(P.KNOB_D / 2 + 6, 0, P.KNOB_H, text="18")
    ax.text(320, 130, "MANDO  ·  1:1", fontsize=5.4, weight="bold", ha="center")

    # ---------------------------------------------------------- esquema
    ax.text(24, 148, "ESQUEMA DE CONEXIONADO", fontsize=6.0, weight="bold")

    def box(x, y, w, h, t, sub="", fc="#ffffff"):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4,rounding_size=1.0",
                                    facecolor=fc, edgecolor=INK, lw=0.6, zorder=2))
        ax.text(x + w / 2, y + h / 2 + (2.0 if sub else 0), t, fontsize=4.9,
                ha="center", va="center", weight="bold", zorder=3)
        if sub:
            ax.text(x + w / 2, y + h / 2 - 2.9, sub, fontsize=3.8, ha="center",
                    va="center", color=GREY, zorder=3)

    def arrow(x1, y1, x2, y2, lab="", lx=0, ly=0):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="-|>", lw=0.7, color=INK, mutation_scale=5),
                    zorder=1)
        if lab:
            ax.text((x1 + x2) / 2 + lx, (y1 + y2) / 2 + ly, lab, fontsize=3.9,
                    ha="center", va="center", color="#444444", zorder=3,
                    bbox=dict(fc="white", ec="none", pad=0.15))

    box(24, 122, 42, 18, "RED", "19 V · 3,5 A")
    box(84, 122, 42, 18, "DigiAMP+", "2 × 35 W")
    box(144, 122, 44, 18, "Pantalla", "DSI 7\"")
    box(24, 88, 42, 18, "LED", "5 V conmutada")
    box(84, 88, 42, 18, "Pi 5", "8 GB")
    box(144, 88, 44, 18, "Encoder", "GPIO")
    box(24, 56, 42, 18, "Ventilador", "5 V conmutado")
    box(84, 56, 42, 18, "Altavoces", "2 × 3 vías")

    arrow(66, 131, 84, 131, "19 V", ly=2.0)
    arrow(105, 122, 105, 106, "I²S + 5,1 V", lx=8.5)
    arrow(126, 97, 144, 97, "GPIO", ly=2.0)
    arrow(126, 107, 144, 128, "DSI", lx=4.5)
    arrow(84, 97, 66, 97, "MOSFET", ly=2.0)
    arrow(84, 91, 66, 65, "PWM", lx=-3.0)
    ax.plot([126, 196, 196, 126], [120, 120, 65, 65], color=INK, lw=0.7, zorder=1)
    ax.annotate("", xy=(126, 65), xytext=(196, 65),
                arrowprops=dict(arrowstyle="-|>", lw=0.7, color=INK, mutation_scale=5))
    ax.text(197.5, 92, "L / R", fontsize=3.9, color="#444444", rotation=90,
            va="center", ha="center", zorder=3,
            bbox=dict(fc="white", ec="none", pad=0.15))

    ax.text(24, 48, "Fuente 19 V 3,5 A · jack 5,5/2,5 · interruptor general en la puerta.",
            fontsize=4.2, color="#444444")
    ax.text(24, 43, "LED y ventilador conmutados por MOSFET · masa común a la carcasa.",
            fontsize=4.2, color="#444444")
    ax.text(24, 38, "CamillaDSP en la Pi 5: 3 vías por canal, 48 kHz / 24 bit.",
            fontsize=4.2, color="#444444")

    nota(ax, 232, 112, [
        "La puerta se retira con 6 tornillos M4 y una junta",
        "de 2 mm; el jack, el interruptor y la rejilla del",
        "ventilador van montados en ella.",
        "",
        "Los puertos bass-reflex quedan a 42 mm de la base.",
        "Deja 100 mm de aire libre hasta la pared.",
        "",
        "Las patas se fijan con insertos roscados M8 desde",
        "el interior de la base; el regatón protege el suelo.",
        "El mando se apoya en la tapa, sobre el encoder.",
    ], title="NOTAS", fs=4.6)
    s.save(pdf)


# ================================================================== 8 PIELES / MONTAJE
def p8(pdf):
    s = Sheet("Pieles y montaje", "Tres frentes intercambiables y secuencia de armado", 8,
              "—", "Lino · roble · acero")
    ax = s.ax

    ax.text(24, 240, "TRES PIELES, UN MISMO MARCO", fontsize=6.6, weight="bold")
    for i, (kind, title, sub) in enumerate((
            ("textil", "A · Lino crudo", "tela acústica tensada"),
            ("listones", "B · Listones de roble", "14 listones de 55 mm"),
            ("perforada", "C · Chapa perforada", "Ø3 cada 12 mm"))):
        x = 24 + i * 112
        ax.add_patch(Rectangle((x, 180), 100, 50, facecolor="white",
                               edgecolor="#bbbbbb", lw=0.4))
        swatch(ax, x + 4, 184, 92, 42, kind)
        ax.text(x + 50, 174, title, fontsize=5.8, weight="bold", ha="center")
        ax.text(x + 50, 169, sub, fontsize=4.7, ha="center", color=GREY)
        ax.text(x + 50, 164, "mismo marco G01 · 8 imanes", fontsize=4.4,
                ha="center", color=GREY)

    ax.text(24, 140, "SECUENCIA DE MONTAJE", fontsize=6.6, weight="bold")
    pasos = [
        ("01", "Cortar y mecanizar", "Según DXF. Etiquetar cada pieza y comprobar\nlos alojamientos de imanes."),
        ("02", "Armar la caja", "Base + laterales + divisores + trasero.\nCola y tornillos; comprobar escuadra."),
        ("03", "Pegar el bafle", "Entre laterales, base y trasero. Sellar las\njuntas con silicona neutra."),
        ("04", "Montar puertos", "Pegar los tubos Ø40 desde el interior y\nlos tubos Ø110 de los medios."),
        ("05", "Electrónica", "Bandeja, Pi 5, DigiAMP+, pantalla y cableado.\nProbar antes de cerrar."),
        ("06", "Tapa y patas", "Roble aceitado, tapa volada, patas con\ninsertos M8 y regatones."),
        ("07", "Imanes y lino", "Epoxi, polaridad, 24 h. Tensar el lino\ny ajustar el bisel."),
        ("08", "Ajuste final", "Nivelar patas, comprobar Fb y respuesta.\nFijar la puerta con junta."),
    ]
    for i, (n, t, d) in enumerate(pasos):
        col = i // 4
        row = i % 4
        x = 24 + col * 200
        y = 128 - row * 18
        ax.add_patch(Circle((x + 4, y), 4.2, facecolor="#222222", edgecolor="none"))
        ax.text(x + 4, y, n, fontsize=4.6, color="white", ha="center", va="center",
                weight="bold")
        ax.text(x + 12, y + 2.2, t, fontsize=5.5, weight="bold")
        ax.text(x + 12, y - 3.0, d, fontsize=4.2, color="#333333", va="top",
                linespacing=1.35)

    ax.text(24, 58, "ACABADOS", fontsize=6.0, weight="bold")
    filas = [
        ("Cuerpo", "MDF 18 lacado gris cálido RAL 7032, mate"),
        ("Tapa, bisel, rejilla, puerta", "roble macizo aceitado (2 manos)"),
        ("Patas", "roble torneado + regatón de latón"),
        ("Frente", "lino acústico crudo tensado"),
        ("Herrajes", "latón: mando, regatones, tornillería vista"),
    ]
    yy = 52
    for k, v in filas:
        ax.text(24, yy, k, fontsize=4.6, color=GREY)
        ax.text(100, yy, v, fontsize=4.8)
        yy -= 5.2

    nota(ax, 24, 26, [
        "Verificación: barrido 20–200 Hz con micrófono a 1 m; buscar el mínimo de impedancia en 55 Hz.",
        "Las tres pieles se cambian sin herramientas: se retiran tirando de un tirador de tela.",
    ], fs=4.6)

    s.save(pdf)


# ================================================================== main
def main():
    pdf_path = os.path.join(OUT, "PiConsole6-Horizonte-planos.pdf")
    with PdfPages(pdf_path) as pdf:
        p1(pdf); p2(pdf); p3(pdf); p4(pdf); p5(pdf); p6(pdf); p7(pdf); p8(pdf)
    print("PDF:", pdf_path)
    print("PNG:", OUT)


if __name__ == "__main__":
    main()
