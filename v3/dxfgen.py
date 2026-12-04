# -*- coding: utf-8 -*-
"""
PiConsole 6 - Edicion Horizonte (v3)
Generador de DXF R12 por pieza + hoja de comprobacion.

    python3 dxfgen.py
"""
import os
import sys
import math

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import parametros as P

OUT = os.path.join(HERE, "salida", "dxf")
os.makedirs(OUT, exist_ok=True)

CUT, DRILL, POCKET, ENGRAVE, TEXT = "CORTE", "TALADRO", "POCKET", "GRABADO", "TEXTO"


class DXF:
    def __init__(self, cod, nom, qty=1, mat="MDF 18 mm", notes=""):
        self.cod, self.nom, self.qty, self.mat, self.notes = cod, nom, qty, mat, notes
        self.e = []

    def line(self, x1, y1, x2, y2, capa=CUT):
        self.e.append(f"0\nLINE\n8\n{capa}\n10\n{x1:.3f}\n20\n{y1:.3f}\n11\n{x2:.3f}\n21\n{y2:.3f}")

    def poly(self, pts, capa=CUT, close=True):
        n = len(pts)
        for i in range(n if close else n - 1):
            a, b = pts[i], pts[(i + 1) % n]
            self.line(a[0], a[1], b[0], b[1], capa)

    def rect(self, x, y, w, h, capa=CUT):
        self.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], capa)

    def circle(self, x, y, r, capa=CUT):
        self.e.append(f"0\nCIRCLE\n8\n{capa}\n10\n{x:.3f}\n20\n{y:.3f}\n40\n{r:.3f}")

    def text(self, x, y, s, h=6.0, capa=TEXT):
        s = s.replace("\n", " ")
        self.e.append(f"0\nTEXT\n8\n{capa}\n10\n{x:.3f}\n20\n{y:.3f}\n40\n{h}\n1\n{s}")

    def title(self, w, h):
        m = 18.0 if max(w, h) > 300 else 10.0
        self.text(m, h + 26, f"{self.cod}   {self.nom}", h=9)
        self.text(m, h + 16, f"{w:.1f} x {h:.1f} mm   |   {self.mat}   |   x{self.qty}", h=5.5)
        if self.notes:
            self.text(m, -26, self.notes, h=4.6)
        self.line(0, 0, 30, 0, ENGRAVE)
        self.line(0, 0, 0, 30, ENGRAVE)
        self.circle(0, 0, 3, ENGRAVE)
        self.line(0, -7, w, -7, "COTA")
        self.text(w / 2, -13, f"{w:.1f}", h=6, capa="COTA")
        self.line(-7, 0, -7, h, "COTA")
        self.text(-15, h / 2, f"{h:.1f}", h=6, capa="COTA")

    def save(self):
        path = os.path.join(OUT, f"{self.cod}-{self.nom.lower().replace(' ', '-')}.dxf")
        hdr = ("0\nSECTION\n2\nHEADER\n9\n$INSUNITS\n70\n4\n9\n$MEASUREMENT\n70\n1\n0\nENDSEC\n")
        body = "0\nSECTION\n2\nENTITIES\n" + "\n".join(self.e) + "\n0\nENDSEC\n0\nEOF\n"
        with open(path, "w", encoding="ascii", errors="replace") as f:
            f.write(hdr + body)
        return path


# ---------------------------------------------------------------- piezas
def lateral(cod):
    d = DXF(cod, "LATERAL", 2, "MDF 18 mm",
            "Par simetrico: L01 y L02. Canto trasero recto, canto delantero oculto por la rejilla.")
    d.rect(0, 0, P.D, P.IH)
    # union a base y tapa
    for x in (40, 120, 200):
        d.circle(x, 9, 2.2, DRILL)
        d.circle(x, P.IH - 9, 2.2, DRILL)
    # union al trasero y al bafle
    for y in (60, 120):
        d.circle(9, y, 2.2, DRILL)
        d.circle(P.D - 9, y, 2.2, DRILL)
    d.title(P.D, P.IH)
    return d.save()


def base():
    d = DXF("B01", "BASE", 1, "MDF 18 mm", "Ranuras de ventilacion bajo la bahia central.")
    d.rect(0, 0, P.W, P.D_FRONT)
    for i in range(4):
        d.rect(P.W / 2 - 40, 90 + 14 * i, 80, 6)
    for x in (30, 120, 410, 700, 790):
        d.circle(x, 9, 2.2, DRILL)
        d.circle(x, P.D_FRONT - 9, 2.2, DRILL)
    for y in (90, 160):
        d.circle(9, y, 2.2, DRILL)
        d.circle(P.W - 9, y, 2.2, DRILL)
    d.title(P.W, P.D_FRONT)
    return d.save()


def tapa():
    d = DXF("T01", "TAPA", 1, "Roble macizo 18 mm",
            "Tapa volada: 5 mm por cada lado y 7 mm al frente.")
    d.rect(0, 0, P.W + 10, P.D_FRONT + 7)
    d.circle(P.W / 2 + 5, P.KNOB_Z, 4.2)
    d.circle(P.W / 2 + 5, P.KNOB_Z, 23.0, ENGRAVE)
    # pilotos de fijacion a los laterales
    for x in (45, 410, 785):
        d.circle(x, 20, 2.2, DRILL)
        d.circle(x, P.D_FRONT - 6, 2.2, DRILL)
    d.title(P.W + 10, P.D_FRONT + 7)
    return d.save()


def frontal():
    d = DXF("F01", "FRONTAL", 1, "MDF 18 mm",
            "Bafle fijo. Alojamientos magneticos en la cara exterior.")
    d.rect(0, 0, P.IW, P.IH)
    cx, cy = P.IW / 2, P.SCR_CY - P.T
    d.rect(cx - P.BEZ_REB_W / 2, cy - P.BEZ_REB_H / 2, P.BEZ_REB_W, P.BEZ_REB_H)
    for s in (-1, 1):
        d.circle(cx + s * P.X_WOOF, P.WOOF["y"] - P.T, P.WOOF["cut"] / 2)
        d.circle(cx + s * P.X_MID, P.MID["y"] - P.T, P.MID["cut"] / 2)
        d.circle(cx + s * P.X_MID, P.TWE["y"] - P.T, P.TWE["cut"] / 2)
    for x in (-370, 370, -135, 135):
        for y in (30, 190):
            d.circle(cx + x, y - P.T, 6.0, POCKET)
    for x in (-105, 105):
        d.circle(cx + x, P.SCR_CY - P.T, 6.0, POCKET)
    for y in (47, 174):
        d.circle(cx, y - P.T, 6.0, POCKET)
    d.title(P.IW, P.IH)
    return d.save()


def trasero():
    d = DXF("R01", "TRASERO", 1, "MDF 18 mm",
            "Puerta de servicio central y dos puertos bass-reflex.")
    d.rect(0, 0, P.IW, P.IH)
    cx, cy = P.IW / 2, P.DOOR_OPEN_Y - P.T
    d.rect(cx - P.DOOR_OPEN_W / 2, cy, P.DOOR_OPEN_W, P.DOOR_OPEN_H)
    for x in (P.X_WOOF_L, P.X_WOOF_R):
        d.circle(cx + x, P.PORT_Y - P.T, P.PORT_D / 2)
    for sx in (-1, 1):
        for sy in (45, 110, 175):
            d.circle(cx + sx * 60, sy - P.T, 2.4, DRILL)
    d.title(P.IW, P.IH)
    return d.save()


def separador(cod):
    d = DXF(cod, "DIVISORIO", 2, "MDF 18 mm", "Sella las camaras; identico en ambos lados.")
    d.rect(0, 0, P.ID, P.IH)
    d.circle(40, 9, 2.2, DRILL)
    d.circle(P.ID - 40, 9, 2.2, DRILL)
    d.title(P.ID, P.IH)
    return d.save()


def rejilla():
    d = DXF("G01", "REJILLA", 1, "Roble macizo 12 mm",
            "Marco portatejido. Alojamientos magneticos en la cara interior.")
    d.rect(0, 0, P.GR_W, P.GR_H)
    cx = P.GR_W / 2
    for s in (-1, 1):
        d.circle(cx + s * P.X_WOOF, P.WOOF["y"] - P.GR_Y0, P.WOOF["hole"] / 2)
        d.circle(cx + s * P.X_MID, P.MID["y"] - P.GR_Y0, P.MID["hole"] / 2)
        d.circle(cx + s * P.X_MID, P.TWE["y"] - P.GR_Y0, P.TWE["hole"] / 2)
    d.rect(cx - P.GAP_W / 2, P.SCR_CY - P.GAP_H / 2 - P.GR_Y0, P.GAP_W, P.GAP_H)
    for x in (-370, 370, -135, 135):
        for y in (30, 190):
            d.circle(cx + x, y - P.GR_Y0, 5.0, POCKET)
    d.title(P.GR_W, P.GR_H)
    return d.save()


def piel_listones():
    d = DXF("G02", "PIEL-LISTONES", 1, "Roble macizo 12 mm",
            "Alternativa 2: 13 listones de 55 mm con junta de 3 mm.")
    n, w, gap = 14, 55.0, 3.0
    x0 = (P.GR_W - (n * w + (n - 1) * gap)) / 2
    for i in range(n):
        d.rect(x0 + i * (w + gap), 0, w, P.GR_H)
    d.title(P.GR_W, P.GR_H)
    return d.save()


def piel_perforada():
    d = DXF("G03", "PIEL-PERFORADA", 1, "Chapa acero 1,5 mm",
            "Alternativa 3: taladro Ø3 cada 12 mm, marco de 20 mm.")
    d.rect(0, 0, P.GR_W, P.GR_H)
    cx, cy = P.GR_W / 2, P.SCR_CY - P.GR_Y0
    d.rect(cx - P.GAP_W / 2, cy - P.GAP_H / 2, P.GAP_W, P.GAP_H)
    r, paso = 1.5, 12.0
    ix = 2
    while ix * paso <= P.GR_W - 22:
        iy = 2
        while iy * paso <= P.GR_H - 22:
            x, y = ix * paso, iy * paso
            iy += 1
            if abs(x - cx) < P.GAP_W / 2 + 8 and abs(y - cy) < P.GAP_H / 2 + 8:
                continue
            d.circle(x, y, r)
        ix += 1
    d.title(P.GR_W, P.GR_H)
    return d.save()


def bisel():
    d = DXF("Z01", "BISEL", 1, "Roble macizo 13 mm",
            "Marco de pantalla. Rebaje trasero 196 x 114 x 6 mm.")
    d.rect(0, 0, P.BEZ_W, P.BEZ_H)
    d.rect((P.BEZ_W - P.WIN_W) / 2, (P.BEZ_H - P.WIN_H) / 2, P.WIN_W, P.WIN_H)
    d.rect((P.BEZ_W - P.BEZ_REB_W) / 2, (P.BEZ_H - P.BEZ_REB_H) / 2,
           P.BEZ_REB_W, P.BEZ_REB_H, POCKET)
    for x in (P.BEZ_W / 2 - 105, P.BEZ_W / 2 + 105):
        d.circle(x, P.BEZ_H / 2, 5.0, POCKET)
    for y in (P.BEZ_H / 2 - 63, P.BEZ_H / 2 + 64):
        d.circle(P.BEZ_W / 2, y, 5.0, POCKET)
    d.title(P.BEZ_W, P.BEZ_H)
    return d.save()


def tapa_pantalla():
    d = DXF("Z02", "TAPA-PANTALLA", 1, "MDF 3 mm",
            "Apoyo trasero de la pantalla; se atornilla al bafle.")
    d.rect(0, 0, P.COVER_W, P.COVER_H)
    d.rect(P.COVER_W / 2 - 10, P.COVER_H / 2 - 6, 20, 12)
    for x in (12, P.COVER_W - 12):
        for y in (12, P.COVER_H - 12):
            d.circle(x, y, 2.2, DRILL)
    d.title(P.COVER_W, P.COVER_H)
    return d.save()


def puerta():
    d = DXF("M01", "PUERTA", 1, "Roble macizo 18 mm",
            "Puerta de servicio: jack, interruptor, ventilador y junta.")
    d.rect(0, 0, P.DOOR_W, P.DOOR_H)
    cx = P.DOOR_W / 2
    for sx in (-1, 1):
        for sy in (45, 110, 175):
            d.circle(cx + sx * 60, sy - 25, 2.4, DRILL)
    d.circle(cx + P.JACK_X, P.JACK_Y - 25, P.JACK_D / 2)
    d.rect(cx + P.SW_X - P.SW_W / 2, P.SW_Y - 25 - P.SW_H / 2, P.SW_W, P.SW_H)
    d.circle(cx, P.FAN_Y - 25, 19.0)
    for (fx, fy) in ((-14, -14), (14, -14), (-14, 14), (14, 14)):
        d.circle(cx + fx, P.FAN_Y - 25 + fy, 2.0, DRILL)
    d.title(P.DOOR_W, P.DOOR_H)
    return d.save()


def refuerzo(cod):
    d = DXF(cod, "REFUERZO", 2, "MDF 12 mm", "Rigidiza la parte superior de cada camara.")
    d.rect(0, 0, P.CH_W, 60)
    d.title(P.CH_W, 60)
    return d.save()


# ---------------------------------------------------------------- contacto
def contacto(files):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        from matplotlib.patches import Circle
    except Exception as e:
        print("sin matplotlib:", e)
        return

    def parse(path):
        lines = [l.strip() for l in open(path, encoding="ascii", errors="replace").read().splitlines()]
        ents = []
        i = 0
        while i < len(lines):
            if lines[i] != "0" or i + 1 >= len(lines):
                i += 1
                continue
            typ = lines[i + 1]
            j = i + 2
            kv = {}
            while j + 1 < len(lines) and lines[j] != "0":
                kv[lines[j]] = lines[j + 1]
                j += 2
            i = j
            try:
                if typ == "LINE":
                    ents.append(("l", float(kv["10"]), float(kv["20"]), float(kv["11"]), float(kv["21"]), kv.get("8", "")))
                elif typ == "CIRCLE":
                    ents.append(("c", float(kv["10"]), float(kv["20"]), float(kv["40"]), kv.get("8", "")))
                elif typ == "TEXT":
                    ents.append(("t", float(kv["10"]), float(kv["20"]), kv.get("1", ""), float(kv["40"])))
            except (KeyError, ValueError):
                pass
        return ents

    n = len(files)
    cols, rows = 3, math.ceil(n / 3)
    fig, axes = plt.subplots(rows, cols, figsize=(16.5, 11.7 * rows / 3))
    axes = axes.ravel()
    for ax, f in zip(axes, files):
        ax.set_aspect("equal")
        ax.axis("off")
        for e in parse(f):
            if e[0] == "l":
                col = {"CORTE": "#111111", "TALADRO": "#c0392b", "POCKET": "#2471a3",
                       "GRABADO": "#999999", "COTA": "#888888"}.get(e[5], "#111111")
                ax.plot([e[1], e[3]], [e[2], e[4]], color=col, lw=1.1 if e[5] == "CORTE" else 0.8)
            elif e[0] == "c":
                col = {"CORTE": "#111111", "TALADRO": "#c0392b", "POCKET": "#2471a3",
                       "GRABADO": "#999999"}.get(e[4], "#111111")
                ax.add_patch(Circle((e[1], e[2]), e[3], fill=False, color=col, lw=0.9))
            elif e[0] == "t":
                ax.text(e[1], e[2], e[3], fontsize=5.5, color="#333333")
        ax.autoscale()
    for ax in axes[n:]:
        ax.axis("off")
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "contacto.png"), dpi=130, facecolor="white")
    print("contacto:", os.path.join(OUT, "contacto.png"))


def gen():
    files = [
        lateral("L01"), lateral("L02"),
        base(), tapa(), frontal(), trasero(),
        separador("D01"), separador("D02"),
        rejilla(), piel_listones(), piel_perforada(),
        bisel(), tapa_pantalla(), puerta(),
        refuerzo("R02"), refuerzo("R03"),
    ]
    print(f"{len(files)} DXF generados en {OUT}")
    for f in files:
        print("  ", os.path.basename(f))
    contacto(files)


if __name__ == "__main__":
    gen()
