# -*- coding: utf-8 -*-
"""
PiConsole 6 - Edicion Atelier (v2)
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
from matplotlib.patches import Polygon, Rectangle, Circle, FancyArrowPatch, Arc, FancyBboxPatch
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
OAK = "#e9dcc6"
OAKD = "#7a5a34"
FAB = "#d8d2c5"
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
                     "Edición Atelier  ·  Raspberry Pi 5 + DigiAMP+ + Touch Display 2  ·  versión 2",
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
        ax.text(x0 + 2, y0 + 23, "PiConsole 6 · Atelier", fontsize=6.6, weight="bold")
        ax.text(x0 + 2, y0 + 12, "Consola 524 × 340 × 255 mm", fontsize=4.9)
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

    def fill(self, pts, fc=OAK, ec=INK, hatch=None, lw=0.5, alpha=1.0, z=0.6):
        self.ax.add_patch(Polygon([self.P(*p) for p in pts], closed=True, facecolor=fc,
                                  edgecolor=ec, hatch=hatch, lw=lw, alpha=alpha, zorder=z))

    def rect(self, x, y, w, h, **kw):
        self.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], **kw)

    def fillrect(self, x, y, w, h, fc=OAK, ec=INK, hatch=None, lw=0.5, z=0.6):
        self.ax.add_patch(Rectangle(self.P(x, y), w * self.s, h * self.s, facecolor=fc,
                                    edgecolor=ec, hatch=hatch, lw=lw, zorder=z))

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
            ax.plot([x + i * 1.6, x + i * 1.6], [y, y + h], color="#c3bbab", lw=0.25, alpha=0.8)
        for j in range(int(h / 1.6)):
            ax.plot([x, x + w], [y + j * 1.6, y + j * 1.6], color="#cec7b8", lw=0.22, alpha=0.8)
    elif kind == "listones":
        ax.add_patch(Rectangle((x, y), w, h, facecolor="#f3ead9", edgecolor=INK, lw=0.5))
        n = 10
        for i in range(n):
            yy = y + i * h / n
            ax.add_patch(Rectangle((x, yy + h / n * 0.12), w, h / n * 0.76,
                                   facecolor=OAK, edgecolor=OAKD, lw=0.35))
    else:
        ax.add_patch(Rectangle((x, y), w, h, facecolor="#343434", edgecolor=INK, lw=0.5))
        for i in range(1, int(w / 4)):
            for j in range(1, int(h / 4)):
                ax.add_patch(Circle((x + i * 4, y + j * 4), 0.75, facecolor="#b9b9b9",
                                    edgecolor="none"))


# ================================================================== 1 PORTADA
def p1(pdf):
    s = Sheet("Una consola, tres pieles", "Segunda versión: frontal inclinado, velo textil y zócalo luminoso", 1,
              "—", "MDF + roble + latón")
    ax = s.ax

    img = mpimg.imread(os.path.join(OUT, "preview-atelier.png"))
    ax.imshow(img, extent=(22, 252, 72, 248.3), aspect="auto", zorder=0.2)

    ax.text(264, 246, "EDICIÓN\nATELIER", fontsize=17, weight="bold", va="top",
            linespacing=0.92)
    ax.text(264, 221, "PiConsole 6 · versión 2", fontsize=7.6, color=GREY)
    ax.plot([264, 405], [217, 217], lw=0.6, color=INK)

    ax.text(264, 210,
            "La v1 era un prisma recto. La v2 inclina el frontal 8,37°\n"
            "para alinear los altavoces y romper las paredes paralelas,\n"
            "cubre el frente con un velo textil y separa el mueble del\n"
            "suelo con un zócalo de roble y una línea de luz cálida.",
            fontsize=5.7, va="top", linespacing=1.5)

    datos = [
        ("Dimensiones", "524 × 340 × 255/205 mm"),
        ("Altura total", "370 mm (zócalo y patas)"),
        ("Volumen neto", "2 × 7,56 L · Fb 55 Hz"),
        ("Puerto", "Ø40 × 135 mm, trasero"),
        ("Altavoces", "2 × (12 + 8 + 5 cm), 3 vías"),
        ("Amplificación", "DigiAMP+ 2 × 35 W"),
        ("Procesado", "Raspberry Pi 5 + CamillaDSP"),
        ("Pantalla", "Touch Display 2 de 7\""),
        ("Peso estimado", "≈ 14 kg"),
    ]
    yy = 190
    for k, v in datos:
        ax.text(264, yy, k, fontsize=5.0, color=GREY)
        ax.text(264, yy - 3.7, v, fontsize=6.0, weight="bold")
        yy -= 8.9

    ax.text(264, 100, "TRES PIELES INTERCAMBIABLES", fontsize=6.2, weight="bold")
    for i, (kind, lab) in enumerate((("textil", "Textil carbón"),
                                     ("listones", "Listones de roble"),
                                     ("perforada", "Chapa perforada"))):
        swatch(ax, 264 + i * 47, 78, 42, 16, kind)
        ax.text(264 + i * 47, 74, lab, fontsize=5.0)

    ax.text(22, 64,
            "Qué cambia frente a la v1:  ·  frontal inclinado y bisel de pantalla enrasado  ·  "
            "carcasa 524 mm más compacta  ·  piel textil magnética\n"
            "·  zócalo flotante con LED y patas de latón  ·  mando de volumen en la tapa  ·  "
            "puerta trasera de servicio en roble.",
            fontsize=5.4, va="top", linespacing=1.55, color=INK)
    ax.text(22, 55,
            "Referencias de lenguaje (no de forma): Braun SK4 · B&O Beosound A9 · Teenage Engineering OB-4 · "
            "JBL L100 · Sony LSPX-S2 · Marshall.",
            fontsize=4.7, color=GREY)
    s.save(pdf)


# ================================================================== 2 ALZADO / PERFIL
def p2(pdf):
    s = Sheet("Alzado y perfil", "Dimensiones principales, bisel y posición de los altavoces", 2,
              "1:2,5", "MDF 18 + roble 18")
    ax = s.ax

    # ---------------------------------------------------------- alzado
    v = View(s, 126, 100, 0.40)
    v.fillrect(-P.W / 2, 0, P.W, P.H, fc="#3a3a3a", ec=INK, lw=0.7)
    v.fillrect(-P.W / 2, 0, P.W, P.SLOPE * math.cos(P.TILT), fc="#242424", ec=INK, lw=0.4, z=0.7)
    v.fillrect(-P.W / 2 + 10, 9.9, P.W - 20, 296.3, fc="#b7b2a6", ec="#4a463d", lw=0.5, z=0.8)
    # bisel y ventana
    v.fillrect(-P.BEZ_OW / 2, P.SCR_CY - P.BEZ_OH / 2, P.BEZ_OW, P.BEZ_OH, fc=OAK, ec=INK, lw=0.6, z=0.9)
    v.fillrect(-P.BEZ_IW / 2, P.SCR_CY - P.BEZ_IH / 2, P.BEZ_IW, P.BEZ_IH, fc="#101418", ec=INK, lw=0.5, z=1.0)
    # altavoces ocultos (trazo discontinuo)
    for sg in (-1, 1):
        for d, r in ((P.WOOF, P.WOOF["cut"] / 2), (P.MID, P.MID["cut"] / 2), (P.TWE, P.TWE["cut"] / 2)):
            v.circle(sg * P.X_DRV, d["y"], r, lw=0.45, ls=(0, (2, 2)), color="#6d6a60")
            v.circle(sg * P.X_DRV, d["y"], d["od"] / 2, lw=0.3, ls=(0, (1, 2)), color="#8a8678")
    # zócalo y patas
    v.fillrect(-P.PLINTH_W / 2, -P.PLINTH_H, P.PLINTH_W, P.PLINTH_H, fc=OAK, ec=INK, lw=0.6, z=0.7)
    for x in (-P.FOOT_X, P.FOOT_X):
        v.fillrect(x - P.FOOT_D / 2, -P.PLINTH_H - P.FOOT_H, P.FOOT_D, P.FOOT_H, fc=BRASS, ec=INK, lw=0.5, z=0.7)
    v.line(0, -6, 0, P.H + 4, lw=0.25, color=GREY, ls="-.")
    v.line(-P.W / 2 - 4, P.SCR_CY, P.W / 2 + 4, P.SCR_CY, lw=0.25, color=GREY, ls="-.")

    v.dim_h(-P.W / 2, P.W / 2, -46, yref=-P.PLINTH_H - P.FOOT_H)
    v.dim_v(-P.W / 2 - 15, 0, P.H, xref=-P.W / 2)
    v.dim_v(P.W / 2 + 12, 0, P.H, xref=P.W / 2, text="340")
    v.dim_h(-P.BEZ_OW / 2, P.BEZ_OW / 2, P.SCR_CY + P.BEZ_OH / 2 + 10,
            yref=P.SCR_CY + P.BEZ_OH / 2, text="170")
    v.dim_v(P.BEZ_OW / 2 + 14, P.SCR_CY - P.BEZ_OH / 2, P.SCR_CY + P.BEZ_OH / 2,
            xref=P.BEZ_OW / 2, text="240")
    v.dim_h(-P.X_DRV, P.X_DRV, 42, yref=0, text="342")
    v.dim_v(P.W / 2 + 32, 0, P.PLINTH_H, text="20")

    ax.text(126, 76, "ALZADO FRONTAL  ·  F01 + G01 + Z01", fontsize=6.2, weight="bold", ha="center")
    ax.text(126, 72, "El textil tapa los altavoces; se dibujan en trazo discontinuo.", fontsize=5.0,
            ha="center", color=GREY)

    # ---------------------------------------------------------- perfil
    w = View(s, 292, 100, 0.40)
    H = P.H
    # contorno
    w.fill([(0, 0), (P.DB, 0), (P.z_front(P.H_BAF), P.H_BAF), (230, P.H_BAF),
            (230, H), (0, H)], fc="#333333", ec=INK, lw=0.7, z=0.6)
    # tapa de roble
    w.fill([(P.T, P.H_BAF), (230, P.H_BAF), (230, H), (P.T, H)], fc=OAK, ec=INK, lw=0.5, z=0.8)
    # frontal
    w.fill([(P.z_front(P.T), P.T), (P.z_inner(P.T), P.T),
            (P.z_inner(P.H_BAF), P.H_BAF), (P.z_front(P.H_BAF), P.H_BAF)],
           fc="#151515", ec=INK, lw=0.5, z=0.9)
    # zócalo y pata
    w.fillrect(P.PLINTH_Z, -P.PLINTH_H, P.PLINTH_D, P.PLINTH_H, fc=OAK, ec=INK, lw=0.5, z=0.7)
    w.fillrect(P.PLINTH_Z + P.FOOT_Z - P.FOOT_D / 2, -P.PLINTH_H - P.FOOT_H,
               P.FOOT_D, P.FOOT_H, fc=BRASS, ec=INK, lw=0.5, z=0.7)
    w.fillrect(P.PLINTH_Z + P.PLINTH_D - P.FOOT_Z - P.FOOT_D / 2, -P.PLINTH_H - P.FOOT_H,
               P.FOOT_D, P.FOOT_H, fc=BRASS, ec=INK, lw=0.5, z=0.7)
    # visera y eje del mando
    w.line(P.z_front(P.H_BAF), P.H_BAF, 230, P.H_BAF, lw=0.4, color=INK)
    # cota de inclinacion
    w.line(P.DB, 0, P.z_front(P.H_BAF) + (P.DB - P.z_front(P.H_BAF)), 0, lw=0.25, color=GREY, ls="-.")
    w.line(P.z_front(0), 0, P.z_front(P.H_BAF), P.H_BAF, lw=0.25, color=GREY, ls="-.")
    ang = Arc(w.P(P.z_front(0), 0), 110 * w.s, 110 * w.s, angle=0,
              theta1=90, theta2=90 + math.degrees(P.TILT), lw=0.5, color=INK)
    ax.add_patch(ang)
    ax.text(*(w.P(P.z_front(0) + 8, -12)), "8,37°", fontsize=5.6, ha="left", va="center")

    w.dim_h(0, P.DB, -46, yref=0)
    w.dim_h(0, P.DT, P.H + 12, yref=P.H, text="205")
    w.dim_v(-14, 0, P.H, xref=0, text="340")

    ax.text(292, 70, "PERFIL IZQUIERDO  ·  fondo 255/205 mm", fontsize=6.2, weight="bold", ha="center")
    ax.text(292, 66, "La tapa vuela 22 mm sobre el frontal.", fontsize=5.0, ha="center", color=GREY)

    # ---------------------------------------------------------- tabla y notas
    rows = [
        ("Grave", "±171", "85", "105", "122", "58"),
        ("Medio", "±171", "200", "72", "88", "38"),
        ("Agudo", "±171", "278", "46", "58", "28"),
    ]
    tabla(ax, 24, 62, ["Altavoz", "X", "Y", "Ø corte", "Ø ext.", "Fondo"],
          rows, [30, 20, 18, 22, 22, 20], fs=4.6, rh=5.0)
    nota(ax, 178, 72, [
        "X e Y en mm desde el eje y la base del cuerpo.",
        "Los Ø exteriores son de referencia: medir los altavoces",
        "reales antes de mecanizar el frontal.",
        "Cámaras: 2 × 161 mm + central 130 mm; divisores de 18 mm.",
    ], title="POSICIÓN DE LOS ALTAVOCES", fs=4.8)
    s.save(pdf)


# ================================================================== 3 PLANTA
def p3(pdf):
    s = Sheet("Planta", "Tapa de roble, zócalo retranqueado y reparto de bahías", 3, "1:2",
              "Roble 18 + MDF 18")
    ax = s.ax
    v = View(s, 158, 88, 0.50)

    # huella del cuerpo (discontinua)
    v.rect(-P.W / 2, 0, P.W, P.DB, lw=0.5, ls=(0, (3, 2)), color=GREY)
    # zocalo
    v.fillrect(-P.PLINTH_W / 2, P.PLINTH_Z, P.PLINTH_W, P.PLINTH_D, fc=OAK, ec=INK, lw=0.5,
               hatch="....", z=0.5)
    # tapa
    v.fillrect(-P.W / 2, P.T, P.W, 212.0, fc=OAK, ec=INK, lw=0.6, z=0.7)
    v.rect(-P.W / 2, P.T, P.W, 212.0, lw=0.4, color=INK)
    # rejillas de ventilacion
    for i in range(5):
        v.fillrect(-22.5, 30 + 12 * i, 45, 5, fc="#2a2a2a", ec="none", z=0.9)
    # mando
    v.circle(0, P.KNOB_Y, P.KNOB_D / 2, lw=0.6)
    v.circle(0, P.KNOB_Y, P.KNOB_D / 2 + 2.0, lw=0.4, ls=(0, (1.5, 1.5)))
    v.dot(0, P.KNOB_Y, 1.5)
    # puertos y puerta (debajo)
    for x in (P.X_L, P.X_R):
        v.circle(x, P.PORT_Y, P.PORT_D / 2, lw=0.4, ls=(0, (2, 2)), color="#555555")
    v.rect(-P.DOOR_W / 2, -1, P.DOOR_W, 2, lw=0.4, color="#555555")

    v.dim_h(-P.W / 2, P.W / 2, -22, yref=0)
    v.dim_v(P.W / 2 + 18, 0, P.DB, xref=P.W / 2, text="255")
    v.dim_v(-P.W / 2 - 18, P.T, 230, xref=-P.W / 2, text="212")
    v.dim_h(-P.KNOB_D / 2, P.KNOB_D / 2, P.KNOB_Y + 30, yref=P.KNOB_Y + P.KNOB_D / 2, text="42")
    v.dim_h(-P.PLINTH_W / 2, P.PLINTH_W / 2, -34, yref=0, text="496")
    v.dim_v(P.W / 2 + 38, P.PLINTH_Z, P.PLINTH_Z + P.PLINTH_D, text="222")
    v.leader(0, P.KNOB_Y, -80, 150, "Mando de volumen\nØ42, aluminio + aro de latón", fs=4.9)
    v.leader(-P.PLINTH_W / 2 + 8, P.PLINTH_Z + 40, -160, 120, "Zócalo de roble 496 × 222 × 20\nretranqueado 14 mm", fs=4.9, ha="right")
    v.leader(0, 70, 90, 65, "5 ranuras de ventilación\nsobre la electrónica", fs=4.9)

    # notas derecha
    nota(ax, 300, 232, [
        "La tapa de roble cubre el cuerpo y vuela 22 mm",
        "sobre el plano inclinado del frontal.",
        "",
        "El zócalo se retranquea 14 mm por cada lado y",
        "14 mm en profundidad: la sombra separa el mueble",
        "del suelo. La tira LED va en su canal perimetral.",
        "",
        "Los puertos bass-reflex quedan en la trasera,",
        "a 48 mm de la base, con 100 mm de aire libre",
        "respecto de la pared.",
        "",
        "La puerta de servicio (roble, 140 × 290 mm) se",
        "desmonta con 6 tornillos M4 y una junta de 2 mm.",
    ], title="LECTURA DE LA PLANTA", fs=5.1)

    ax.text(158, 62, "PLANTA SUPERIOR  ·  escala 1:2,1", fontsize=6.2, weight="bold", ha="center")
    s.save(pdf)


# ================================================================== 4 SECCIONES
def p4(pdf):
    s = Sheet("Secciones", "B-B por el eje de un altavoz · A-A horizontal por la pantalla", 4,
              "1:2,4", "MDF 18 mm")
    ax = s.ax

    cut = dict(fc="#f6f1e7", hatch="//", ec="#8a8a8a", lw=0.5)

    # ---------------------------------------------------------- B-B lateral
    v = View(s, 58, 100, 0.42)

    def baf_pt(y, n):
        return (P.z_front(y) + n * P.COS, y + n * P.SIN)

    v.fill([(0, 0), (P.T, 0), (P.T, P.H), (0, P.H)], **cut)
    v.fill([(P.T, 0), (P.z_inner(0), 0), (P.z_inner(P.T), P.T), (P.T, P.T)], **cut, z=0.8)
    v.fill([(P.T, P.H_BAF), (230, P.H_BAF), (230, P.H), (P.T, P.H)], **cut, z=0.8)
    v.fill([(P.z_front(P.T), P.T), (P.z_inner(P.T), P.T),
            (P.z_inner(P.H_BAF), P.H_BAF), (P.z_front(P.H_BAF), P.H_BAF)], **cut, z=0.9)
    v.fillrect(P.PLINTH_Z, -P.PLINTH_H, P.PLINTH_D, P.PLINTH_H, fc="#efe6d4",
               hatch="//", ec="#8a8a8a", lw=0.5, z=0.8)
    for z in (P.PLINTH_Z + P.FOOT_Z, P.PLINTH_Z + P.PLINTH_D - P.FOOT_Z):
        v.fillrect(z - P.FOOT_D / 2, -P.PLINTH_H - P.FOOT_H, P.FOOT_D, P.FOOT_H,
                   fc=BRASS, ec=INK, lw=0.5, z=0.8)

    # puerto
    v.fillrect(P.T, P.PORT_Y - P.PORT_D / 2, P.PORT_TUBE, P.PORT_D, fc="#f2f1ea",
               hatch="\\\\", ec="#8a8a8a", lw=0.5, z=0.95)
    v.fillrect(P.T + 1, P.PORT_Y - P.PORT_D / 2 + 3, P.PORT_TUBE - 2, P.PORT_D - 6,
               fc="white", ec=INK, lw=0.4, z=1.0)

    # tubo de medios y altavoces
    p0 = baf_pt(P.MID["y"] - P.MID_CUP_D / 2, -P.T)
    p1 = baf_pt(P.MID["y"] + P.MID_CUP_D / 2, -P.T)
    p2 = baf_pt(P.MID["y"] + P.MID_CUP_D / 2, -P.T - P.MID_CUP_L)
    p3 = baf_pt(P.MID["y"] - P.MID_CUP_D / 2, -P.T - P.MID_CUP_L)
    v.fill([p0, p1, p2, p3], fc="white", ec="#777777", lw=0.6, z=0.9)

    for d, dep in ((P.WOOF, P.WOOF["depth"]), (P.MID, P.MID["depth"]), (P.TWE, P.TWE["depth"])):
        y0 = d["y"]
        q = [baf_pt(y0 - d["od"] / 2, -P.T), baf_pt(y0 + d["od"] / 2, -P.T),
             baf_pt(y0 + d["od"] / 2, -P.T - dep), baf_pt(y0 - d["od"] / 2, -P.T - dep)]
        v.fill(q, fc="#3f3f3f", ec=INK, lw=0.5, z=1.1)

    # cotas
    v.dim_h(0, P.DB, -P.PLINTH_H - P.FOOT_H - 14, yref=0, text="255")
    v.dim_v(-16, 0, P.H, xref=0, text="340")
    v.dim_v(-28, -P.PLINTH_H - P.FOOT_H, 0, text="30")
    v.dim_v(-28, -P.PLINTH_H - P.FOOT_H, 0, xref=15, text="30")
    v.dim_h(P.T, P.T + P.PORT_TUBE, P.PORT_Y + 34, yref=P.PORT_Y, text="136")

    # llamadas dentro de la cámara
    v.leader(*baf_pt(P.MID["y"], -P.MID_CUP_L * 0.5), 95, 262,
             "Tubo PVC Ø110 × 100", fs=4.3, ha="left")
    v.leader(*baf_pt(P.WOOF["y"] - 30, -22), 78, 150, "Grave 12 cm", fs=4.3, ha="left")
    v.leader(P.T + P.PORT_TUBE * 0.5, P.PORT_Y, 84, 108,
             "Puerto Ø40 × 136\ncentro a 48 de la base", fs=4.3, ha="left")

    ax.text(112, 74, "SECCIÓN B-B  ·  cámara izquierda", fontsize=5.9, weight="bold", ha="center")
    ax.text(112, 69.5, "Volumen neto 7,56 L · Fb 55 Hz", fontsize=4.7, ha="center", color=GREY)

    # ---------------------------------------------------------- A-A en planta
    w = View(s, 272, 165, 0.38)
    zf, zi = P.z_front(P.SCR_CY), P.z_inner(P.SCR_CY)

    w.fill([(-P.W / 2, 0), (P.W / 2, 0), (P.W / 2, P.T), (-P.W / 2, P.T)], **cut)
    for x in (-P.W / 2, P.W / 2 - P.T):
        w.fill([(x, P.T), (x + P.T, P.T), (x + P.T, zi), (x, zi)], **cut)
    for x in (-P.IW / 2 + P.CH_W, P.CTR_W / 2):
        w.fill([(x, P.T), (x + P.T, P.T), (x + P.T, zi), (x, zi)], **cut)
    for x0, x1 in ((-P.W / 2, -P.OPEN_W / 2), (P.OPEN_W / 2, P.W / 2)):
        w.fill([(x0, zi), (x1, zi), (x1, zf), (x0, zf)], **cut, z=0.9)
    w.fillrect(-P.OPEN_W / 2, zf - P.SCR_D, P.OPEN_W, P.SCR_D,
               fc="#16232b", ec=INK, lw=0.4, z=1.0)
    for xc in (P.X_L, P.X_R):
        w.fillrect(xc - P.MID_CUP_D / 2, zi - P.MID_CUP_L, P.MID_CUP_D, P.MID_CUP_L,
                   fc="white", ec="#777777", lw=0.4, z=0.95)

    w.dim_h(-P.W / 2, P.W / 2, -14, text="524")
    w.dim_h(-P.IW / 2, P.IW / 2, -26, text="488")
    w.dim_h(-P.IW / 2, -P.IW / 2 + P.CH_W, -40, text="161")
    w.dim_h(-P.CTR_W / 2, P.CTR_W / 2, -40, text="130")
    w.dim_v(P.DB + 14, 0, zf, text="230")

    ax.text(272, 124, "SECCIÓN A-A  ·  y = 170 mm", fontsize=5.9, weight="bold", ha="center")
    ax.text(272, 119.5, "Tres bahías; la central aloja Pi 5 y DigiAMP+.", fontsize=4.7,
            ha="center", color=GREY)

    nota(ax, 168, 110, [
        "• El frontal se pega y atornilla al canto inclinado de laterales y divisores.",
        "• Las cámaras se sellan con silicona neutra en todas las juntas.",
        "• El tubo de medios se pega por detrás del altavoz de 8 cm y se cierra en",
        "  su extremo posterior: cámara propia de 0,95 L.",
        "• El puerto Ø40 × 136 se pega desde el interior; la brida tapa el canto.",
    ], fs=4.7)
    s.save(pdf)


# ================================================================== 5 DESPIECE
def p5(pdf):
    s = Sheet("Despiece y lista de corte", "Todas las piezas, su cantidad y su material", 5, "—",
              "MDF · roble · acero")
    ax = s.ax
    img = mpimg.imread(os.path.join(OUT, "preview-despiece.png"))
    ax.imshow(img, extent=(20, 250, 78, 250), aspect="auto", zorder=0.2)

    rows = [
        ("L01/L02", "Lateral", "2", "MDF 18", "216/171 × 304"),
        ("D01/D02", "Divisorio", "2", "MDF 18", "216/171 × 304"),
        ("B01", "Base", "1", "MDF 18", "524 × 219"),
        ("T01", "Tapa", "1", "Roble 18", "524 × 212"),
        ("F01", "Frontal", "1", "MDF 18", "524 × 325,5"),
        ("R01", "Trasero", "1", "MDF 18", "524 × 340"),
        ("M01", "Puerta", "1", "Roble 18", "140 × 290"),
        ("G01", "Rejilla", "1", "MDF 18", "524 × 319,5"),
        ("G02", "Piel listones", "1", "Roble 18", "524 × 319,5"),
        ("G03", "Piel perforada", "1", "Acero 1,5", "524 × 319,5"),
        ("Z01", "Bisel", "1", "Roble 18", "170 × 240"),
        ("P01", "Zócalo", "1", "Roble 20", "496 × 222"),
        ("R02/R03", "Refuerzo", "2", "MDF 12", "161 × 40"),
    ]
    tabla(ax, 256, 246, ["Cód.", "Pieza", "Cant.", "Material", "Medidas"],
          rows, [16, 44, 10, 28, 50], fs=4.5, rh=5.4)

    nota(ax, 256, 160, [
        "No incluidos en la lista de corte:",
        "• 4 patas de latón Ø30 × 10 mm (torneadas).",
        "• 4 imanes Ø10 × 3 mm en el bisel y 8 en la rejilla.",
        "• Tubos PVC Ø40 × 135 mm (puertos) y Ø110 × 100 mm",
        "  (cámaras de medios).",
        "• Tela acústica, junta de 2 mm y tira LED de 2700 K.",
        "",
        "Los DXF incluyen contornos, taladros y alojamientos",
        "de imanes en capas separadas (CORTE, TALADRO,",
        "POCKET, GRABADO).",
        "",
        "Todas las piezas caben en 2 tableros de MDF de",
        "2440 × 1220 mm y 1 tablero de roble de 2440 × 610 mm.",
    ], title="NOTAS DE CORTE", fs=4.9)

    ax.text(20, 66, "DESPIECE AXONOMÉTRICO  ·  sin escala", fontsize=6.2, weight="bold")
    s.save(pdf)


# ================================================================== 6 FRONTAL MAGNETICO
def p6(pdf):
    s = Sheet("Frontal magnético", "Bisel, pantalla y piel: el sándwich de 18 + 18 + 1 mm", 6,
              "1:1", "Roble + MDF + textil")
    ax = s.ax

    ax.text(24, 252,
            "El frente es un sándwich desmontable de 37 mm: el frontal de MDF recibe\n"
            "el bisel de roble y el marco de la rejilla; la piel se tensa sobre el marco\n"
            "y se sujeta con imanes. No hay tornillos a la vista en el frontal.",
            fontsize=5.0, va="top", linespacing=1.5, color=INK)

    # ---------------------------------------------------------- detalle D1
    v = View(s, -155, -110, 1.0)

    def bp(y, n):
        return (P.z_front(y) + n * P.COS, y + n * P.SIN)

    def L(y, n, tx, ty, txt, fs=4.5):
        x0, y0 = bp(y, n)
        v.leader(x0, y0, (tx - v.ox) / v.s, (ty - v.oy) / v.s, txt, fs=fs, ha="left")

    # frontal MDF (bajo la ventana: 260..322)
    v.fill([bp(260, -P.T), bp(322, -P.T), bp(322, 0), bp(260, 0)],
           fc="#ddd3c2", hatch="//", ec="#8a8a8a", lw=0.5, z=0.7)
    # ventana y pantalla
    v.fill([bp(236, -P.SCR_D), bp(260, -P.SCR_D), bp(260, -0.2), bp(236, -0.2)],
           fc="#16232b", ec=INK, lw=0.5, z=0.9)
    # bisel (ocupa el hueco del marco, enrasado con la rejilla)
    v.fill([bp(260, 0), bp(290, 0), bp(290, P.BEZ_T), bp(260, P.BEZ_T)],
           fc=OAK, ec=INK, lw=0.6, z=0.95)
    # rejilla
    v.fill([bp(290, 0), bp(319.5, 0), bp(319.5, 18), bp(290, 18)],
           fc="#2c2c2c", ec=INK, lw=0.5, z=0.95)
    v.text(*bp(305, 9), "G01", fs=4.0, color="#bdbdbd")
    # textil
    v.fill([bp(290, 18), bp(319.5, 18), bp(319.5, 19), bp(290, 19)],
           fc=FAB, ec=INK, lw=0.4, z=1.0)
    # imanes en sección (10 mm en y, 3 mm en n)
    for yy, n0 in ((275, -P.MAG_T), (275, 0), (307, -P.MAG_T), (307, 0)):
        v.fill([bp(yy - P.MAG_D / 2, n0), bp(yy + P.MAG_D / 2, n0),
                bp(yy + P.MAG_D / 2, n0 + P.MAG_T), bp(yy - P.MAG_D / 2, n0 + P.MAG_T)],
               fc="#555555", ec=INK, lw=0.4, z=1.2)

    L(314, -P.T / 2, 205, 208, "Frontal F01 · MDF 18")
    L(304, 18.5, 205, 197, "Piel textil · 1 mm")
    L(304, 9, 205, 186, "Rejilla G01 · MDF 18")
    L(275, P.BEZ_T / 2, 205, 175, "Bisel Z01 · roble 18")
    L(275, 1.5, 205, 164, "Imán Ø10 × 3 (epoxi)")
    L(250, -P.SCR_D / 2, 205, 152, "Pantalla DSI 7\" + 1 mm espuma")

    ax.text(95, 126, "DETALLE D1  ·  encuentro superior", fontsize=5.8, weight="bold", ha="center")
    ax.text(95, 121.5, "Sección vertical por x = 0 · escala 1:1", fontsize=4.7,
            ha="center", color=GREY)

    # ---------------------------------------------------------- bisel frontal
    w = View(s, 300, 215, 0.33)
    w.fillrect(-P.BEZ_OW / 2, -P.BEZ_OH / 2, P.BEZ_OW, P.BEZ_OH, fc=OAK, ec=INK, lw=0.6, z=0.7)
    w.fillrect(-P.BEZ_IW / 2, -P.BEZ_IH / 2, P.BEZ_IW, P.BEZ_IH, fc="#101418", ec=INK, lw=0.5, z=0.9)
    for x in (-75, 0, 75):
        for y in (-105, 105):
            w.circle(x, y, P.MAG_D / 2, lw=0.5, color="#777777")
    w.dim_h(-P.BEZ_OW / 2, P.BEZ_OW / 2, -P.BEZ_OH / 2 - 8, text="170")
    w.dim_v(P.BEZ_OW / 2 + 8, -P.BEZ_OH / 2, P.BEZ_OH / 2, text="240")
    ax.text(300, 170, "BISEL Z01  ·  roble 18", fontsize=5.6, weight="bold", ha="center")
    ax.text(300, 166, "6 imanes ocultos · ventana 112 × 180", fontsize=4.5, ha="center", color=GREY)

    # ---------------------------------------------------------- rejilla frontal
    r = View(s, 350, 134, 0.155)
    r.fillrect(-P.W / 2, -P.SLOPE / 2, P.W, P.SLOPE, fc="#2c2c2c", ec=INK, lw=0.5, z=0.7)
    r.rect(-P.BEZ_OW / 2, -P.BEZ_OH / 2, P.BEZ_OW, P.BEZ_OH,
           lw=0.5, ls=(0, (2, 2)), color="#dddddd")
    r.text(0, 0, "bisel", fs=4.0, color="#dddddd")
    for x in (-235, 120):
        r.fillrect(x, -135, 115, 270, fc="#444444", ec=INK, lw=0.4, z=0.8)
    for x in (-P.MAG_X, P.MAG_X):
        for yy in (-120, 0, 120):
            r.circle(x, yy, P.MAG_D / 2, lw=0.4, color="#999999")
    r.dim_h(-P.W / 2, P.W / 2, -P.SLOPE / 2 - 8, text="524")
    ax.text(350, 100, "REJILLA G01  ·  MDF 18", fontsize=5.6, weight="bold", ha="center")
    ax.text(350, 96, "8 imanes · aberturas de 115 × 270", fontsize=4.5, ha="center", color=GREY)

    # ---------------------------------------------------------- notas
    nota(ax, 205, 118, [
        "1. El bisel Z01 se pega sobre el frontal; sus imanes atraen",
        "   los del frontal y lo dejan enrasado sin tornillos vistos.",
        "2. La pantalla entra desde el frente y se presiona con espuma",
        "   de 10 mm desde atrás.",
        "3. La rejilla G01 lleva la piel tensada en su cara exterior.",
        "4. Textil, listones y chapa comparten el mismo marco.",
        "",
        "Pegar los imanes con epoxi y dejar curar 24 h. Comprobar la",
        "polaridad con un imán testigo antes de cerrar.",
    ], title="MONTAJE DEL FRENTE", fs=4.5)

    s.save(pdf)


# ================================================================== 7 ZOCALO / MANDO / CONEXION
def p7(pdf):
    s = Sheet("Zócalo, mando y conexionado", "Luz indirecta, control de volumen y esquema eléctrico", 7,
              "1:4 / 1:1", "Roble + latón")
    ax = s.ax

    # ---------------------------------------------------------- zocalo
    v = View(s, 118, 205, 0.34)
    v.fillrect(-P.W / 2, 0, P.W, 30, fc="#333333", ec=INK, lw=0.6, z=0.6)
    v.fillrect(-P.PLINTH_W / 2, -P.PLINTH_H, P.PLINTH_W, P.PLINTH_H, fc=OAK, ec=INK, lw=0.6, z=0.8)
    v.fillrect(-P.PLINTH_W / 2 + 12, -P.PLINTH_H - 1, P.PLINTH_W - 24, 2, fc="#ffd27a",
               ec="none", z=1.0)
    for x in (-P.FOOT_X, P.FOOT_X):
        v.fillrect(x - P.FOOT_D / 2, -P.PLINTH_H - P.FOOT_H, P.FOOT_D, P.FOOT_H,
                   fc=BRASS, ec=INK, lw=0.5, z=0.8)
    v.dim_h(-P.W / 2, P.W / 2, 40, yref=30, text="524")
    v.dim_h(-P.PLINTH_W / 2, P.PLINTH_W / 2, -P.PLINTH_H - P.FOOT_H - 12,
            yref=-P.PLINTH_H - P.FOOT_H, text="496")
    v.leader(-P.PLINTH_W / 2 + 22, -P.PLINTH_H + 3, (226 - v.ox) / v.s, (202 - v.oy) / v.s,
             "LED 2700 K\nen canal perimetral", fs=4.4, ha="left")

    ax.text(118, 186, "ZÓCALO FLOTANTE  ·  alzado frontal", fontsize=5.8, weight="bold", ha="center")
    ax.text(118, 181.5, "Roble 20 mm · retranqueo 14 mm · patas de latón", fontsize=4.5,
            ha="center", color=GREY)

    # ---------------------------------------------------------- mando
    k = View(s, 330, 215, 1.0)
    k.fillrect(-40, -6, 80, 6, fc=OAK, ec=INK, lw=0.5, z=0.6)
    k.fillrect(-P.KNOB_D / 2, 0, P.KNOB_D, P.KNOB_H, fc="#b9bcbe", ec=INK, lw=0.5, z=0.9)
    k.fillrect(-P.KNOB_D / 2 - 2, 0, 4, 2, fc=BRASS, ec=INK, lw=0.4, z=1.0)
    k.fillrect(P.KNOB_D / 2 - 2, 0, 4, 2, fc=BRASS, ec=INK, lw=0.4, z=1.0)
    k.fillrect(-6, -22, 12, 16, fc="#444444", ec=INK, lw=0.4, z=0.8)
    k.dim_h(-P.KNOB_D / 2, P.KNOB_D / 2, 28, yref=P.KNOB_H, text="42")
    k.dim_v(P.KNOB_D / 2 + 8, 0, P.KNOB_H, text="18")
    ax.text(330, 187, "MANDO  ·  1:1", fontsize=5.8, weight="bold", ha="center")
    ax.text(330, 182.5, "Encoder con pulsador · aluminio + latón", fontsize=4.5,
            ha="center", color=GREY)

    # ---------------------------------------------------------- trasera
    r = View(s, 108, 90, 0.255)
    r.fillrect(-P.W / 2, 0, P.W, P.H, fc="#333333", ec=INK, lw=0.6, z=0.6)
    r.fillrect(-P.DOOR_W / 2, 25, P.DOOR_W, P.DOOR_H, fc=OAK, ec=INK, lw=0.6, z=0.8)
    for x in (P.X_L, P.X_R):
        r.circle(x, P.PORT_Y, P.PORT_D / 2, lw=0.7, color="#dddddd")
    r.circle(0, P.FAN_Y, P.FAN_D / 2, lw=0.6, color="#dddddd")
    r.circle(P.JACK_X, P.JACK_Y, P.JACK_D / 2, lw=0.5, color="#dddddd")
    r.rect(P.SW_X - P.SW_W / 2, P.SW_Y, P.SW_W, P.SW_H, lw=0.5, color="#dddddd")
    for x in (-62, 62):
        for y in (45, 155, 265):
            r.circle(x, y, 2.2, lw=0.4, color="#dddddd")
    r.text(P.X_L, P.PORT_Y - 30, "Ø40", fs=4.2, color="#dddddd")
    r.text(P.X_R, P.PORT_Y - 30, "Ø40", fs=4.2, color="#dddddd")
    r.text(0, P.FAN_Y + 26, "Ø40", fs=4.2, color="#dddddd")
    r.text(P.JACK_X + 24, P.JACK_Y, "DC 5,5/2,5", fs=4.0, ha="left", color="#dddddd")
    r.text(P.SW_X + 26, P.SW_Y + 6, "ON/OFF", fs=4.0, ha="left", color="#dddddd")
    r.dim_h(-P.W / 2, P.W / 2, -12, yref=0, text="524")
    r.dim_v(P.W / 2 + 10, 0, P.H, text="340")

    ax.text(108, 70, "TRASERA  ·  puerta de servicio", fontsize=5.8, weight="bold", ha="center")
    ax.text(108, 65.5, "Roble 140 × 290 · 6 tornillos M4 · junta de 2 mm", fontsize=4.5,
            ha="center", color=GREY)

    # ---------------------------------------------------------- esquema
    ax.text(222, 178, "ESQUEMA DE CONEXIONADO", fontsize=6.0, weight="bold")

    def box(x, y, w, h, t, sub="", fc="#ffffff"):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4,rounding_size=1.0",
                                    facecolor=fc, edgecolor=INK, lw=0.6, zorder=2))
        ax.text(x + w / 2, y + h / 2 + (2.0 if sub else 0), t, fontsize=4.9, ha="center",
                va="center", weight="bold", zorder=3)
        if sub:
            ax.text(x + w / 2, y + h / 2 - 2.9, sub, fontsize=3.8, ha="center", va="center",
                    color=GREY, zorder=3)

    def arrow(x1, y1, x2, y2, lab="", lx=0, ly=0):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="-|>", lw=0.7, color=INK, mutation_scale=5),
                    zorder=1)
        if lab:
            ax.text((x1 + x2) / 2 + lx, (y1 + y2) / 2 + ly, lab, fontsize=3.9,
                    ha="center", va="center", color="#444444", zorder=3,
                    bbox=dict(fc="white", ec="none", pad=0.15))

    # fila superior
    box(220, 152, 42, 18, "RED", "19 V · 3,5 A")
    box(282, 152, 42, 18, "DigiAMP+", "2 × 35 W")
    box(344, 152, 44, 18, "Pantalla", "DSI 7\"")
    # fila media
    box(220, 118, 42, 18, "LED", "5 V conmutada")
    box(282, 118, 42, 18, "Pi 5", "8 GB")
    box(344, 118, 44, 18, "Encoder", "GPIO")
    # fila inferior
    box(220, 84, 42, 18, "Ventilador", "5 V conmutado")
    box(282, 84, 42, 18, "Altavoces", "2 × 3 vías")

    arrow(262, 161, 282, 161, "19 V", ly=2.0)
    arrow(303, 152, 303, 136, "I²S + 5,1 V", lx=8.0)
    arrow(324, 127, 344, 127, "GPIO", ly=2.0)
    arrow(324, 137, 344, 158, "DSI", lx=4.5)
    arrow(282, 127, 262, 127, "MOSFET", ly=2.0)
    arrow(282, 121, 262, 96, "PWM", lx=-3.0)
    ax.plot([324, 396, 396, 324], [150, 150, 93, 93], color=INK, lw=0.7, zorder=1)
    ax.annotate("", xy=(324, 93), xytext=(396, 93),
                arrowprops=dict(arrowstyle="-|>", lw=0.7, color=INK, mutation_scale=5))
    ax.text(397.5, 126, "L / R", fontsize=3.9, color="#444444", rotation=90,
            va="center", ha="center", zorder=3,
            bbox=dict(fc="white", ec="none", pad=0.15))

    ax.text(220, 76, "Fuente 19 V 3,5 A · jack 5,5/2,5 · interruptor general en la puerta.",
            fontsize=4.2, color="#444444")
    ax.text(220, 71, "LED y ventilador conmutados por MOSFET · masa común a la carcasa.",
            fontsize=4.2, color="#444444")
    ax.text(220, 65, "Filtro CamillaDSP en la Pi 5: 3 vías por canal, 48 kHz / 24 bit.",
            fontsize=4.2, color="#444444")
    ax.text(220, 60, "DigiAMP+ alimenta grave y medio; el agudo lleva atenuación resistiva.",
            fontsize=4.2, color="#444444")

    s.save(pdf)


# ================================================================== 8 PIELES / MONTAJE
def p8(pdf):
    s = Sheet("Pieles y montaje", "Tres frentes intercambiables y secuencia de armado", 8,
              "1:2", "Textil · roble · acero")
    ax = s.ax

    ax.text(24, 240, "TRES PIELES, UN MISMO MARCO", fontsize=6.6, weight="bold")
    for i, (kind, title, sub) in enumerate((
            ("textil", "A · Textil carbón", "tela acústica tensada"),
            ("listones", "B · Listones de roble", "11 listones de 26 mm"),
            ("perforada", "C · Chapa perforada", "Ø3 cada 12 mm"))):
        x = 24 + i * 128
        ax.add_patch(Rectangle((x, 166), 118, 68, facecolor="white", edgecolor="#bbbbbb", lw=0.4))
        swatch(ax, x + 5, 170, 108, 60, kind)
        ax.text(x + 59, 161, title, fontsize=5.8, weight="bold", ha="center")
        ax.text(x + 59, 156, sub, fontsize=4.7, ha="center", color=GREY)
        ax.text(x + 59, 151, "mismo marco G01 · 8 imanes", fontsize=4.4, ha="center", color=GREY)

    # ---------------------------------------------------------- montaje
    ax.text(24, 140, "SECUENCIA DE MONTAJE", fontsize=6.6, weight="bold")
    pasos = [
        ("01", "Cortar y mecanizar", "Según DXF. Etiquetar cada pieza y comprobar\nlos alojamientos de imanes."),
        ("02", "Armar la caja", "Base + laterales + divisores + trasero.\nCola y tornillos; comprobar escuadra."),
        ("03", "Pegar el frontal", "Sobre el canto inclinado. Sellar las juntas\ncon silicona neutra."),
        ("04", "Montar puertos", "Pegar los tubos Ø40 desde el interior y\nlos tubos Ø110 de los medios."),
        ("05", "Electrónica", "Bandeja, Pi 5, DigiAMP+, pantalla y cableado.\nProbar antes de cerrar."),
        ("06", "Tapa y zócalo", "Roble aceitado, LED, patas y mando.\nAlinear la visera."),
        ("07", "Imanes y piel", "Epoxi, polaridad, 24 h. Tensar la piel\ny ajustar el bisel."),
        ("08", "Ajuste final", "Nivelar patas, comprobar Fb y respuesta.\nFijar la puerta con junta."),
    ]
    for i, (n, t, d) in enumerate(pasos):
        col = i // 4
        row = i % 4
        x = 24 + col * 190
        y = 130 - row * 18
        ax.add_patch(Circle((x + 4, y), 4.2, facecolor="#222222", edgecolor="none"))
        ax.text(x + 4, y, n, fontsize=4.6, color="white", ha="center", va="center", weight="bold")
        ax.text(x + 12, y + 2.2, t, fontsize=5.5, weight="bold")
        ax.text(x + 12, y - 3.0, d, fontsize=4.2, color="#333333", va="top", linespacing=1.35)

    # ---------------------------------------------------------- verificacion
    nota(ax, 24, 48, [
        "Verificación: barrido 20–200 Hz con micrófono a 1 m; buscar el mínimo de impedancia en 55 Hz.",
        "Las tres pieles se cambian sin herramientas: se retiran tirando de un tirador de tela.",
        "El bisel se desmonta con la misma operación; la pantalla queda sujeta por la espuma.",
    ], title="PUESTA A PUNTO", fs=4.6)

    s.save(pdf)


# ================================================================== main
def main():
    pdf_path = os.path.join(OUT, "PiConsole6-Atelier-planos.pdf")
    with PdfPages(pdf_path) as pdf:
        p1(pdf); p2(pdf); p3(pdf); p4(pdf); p5(pdf); p6(pdf); p7(pdf); p8(pdf)
    print("PDF:", pdf_path)
    print("PNG:", OUT)


if __name__ == "__main__":
    main()
