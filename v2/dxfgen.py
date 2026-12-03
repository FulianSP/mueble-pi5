# -*- coding: utf-8 -*-
"""
PiConsole 6 - Edicion Atelier (v2)
Generador de DXF R12 por pieza + hoja de comprobacion.

    python3 dxfgen.py

Salidas:
    salida/dxf/*.dxf
    salida/dxf/contacto.png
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

    # ------------------------------------------------------------ primitivas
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

    # ------------------------------------------------------------ cabecera
    def title(self, w, h):
        m = 18.0 if max(w, h) > 300 else 10.0
        self.text(m, h + 26, f"{self.cod}   {self.nom}", h=9)
        self.text(m, h + 16, f"{w:.1f} x {h:.1f} mm   |   {self.mat}   |   x{self.qty}", h=5.5)
        if self.notes:
            self.text(m, -26, self.notes, h=4.6)
        # marca de origen y norte de la pieza
        self.line(0, 0, 30, 0, ENGRAVE)
        self.line(0, 0, 0, 30, ENGRAVE)
        self.circle(0, 0, 3, ENGRAVE)
        # cotas generales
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


# ---------------------------------------------------------------- utilidades
def join_holes(d, xs, ys, r=2.0, capa=DRILL):
    for x in xs:
        for y in ys:
            d.circle(x, y, r, capa)


def sello(d, x, y, w=40, h=10):
    """Fresado de 3 mm para asentar el textil (linea de referencia)."""
    d.rect(x, y, w, h, ENGRAVE)


# ---------------------------------------------------------------- piezas
def lateral(cod):
    h = P.H_BAF - P.T                      # 304
    db = P.z_inner(P.T) - P.T              # 216.16
    dt = P.z_inner(P.H_BAF) - P.T           # 171.45
    d = DXF(cod, "LATERAL", 2, "MDF 18 mm",
            "Par: L01 y L02 son simetricas (misma pieza).")
    d.poly([(0, 0), (db, 0), (dt, h), (0, h)])
    # taladros de union a base / tapa (desde el exterior, avellanados)
    for z in (45, 110, 175):
        d.circle(z, 9, 2.2, DRILL)
        d.circle(P.z_inner(0) - P.T - z, 9, 2.2, DRILL)  # espejo delantero
        d.circle(z, h - 9, 2.2, DRILL)
    # union al trasero
    for y in (60, 152, 244):
        d.circle(9, y, 2.2, DRILL)
    # union al frontal: 4 tornillos perpendiculares al canto inclinado
    for v in (55, 130, 205, 280):
        zz = db - (db - dt) * v / h - 11
        d.circle(zz, v, 2.2, DRILL)
    # alojamiento del refuerzo superior
    d.rect(6, h - 52, 46, 40, ENGRAVE)
    d.title(db, h)
    return d.save()


def base():
    d = DXF("B01", "BASE", 1, "MDF 18 mm", "Canto frontal biselado 8,37 grados.")
    dep = P.z_inner(0) - P.T               # 218.81
    d.rect(0, 0, P.W, dep)
    # arista superior del bisel
    d.line(0, P.z_inner(P.T) - P.T, P.W, P.z_inner(P.T) - P.T, ENGRAVE)
    # rejillas de ventilacion
    for i in range(5):
        d.rect(P.W / 2 - 22.5, 82 + 12 * i, 45, 5)
    # tornillos a laterales y trasero
    for x in (26, 100, 424, 498):
        d.circle(x, 9, 2.2, DRILL)
    for x in (26, 498):
        d.circle(x, dep - 12, 2.2, DRILL)
    d.title(P.W, dep)
    return d.save()


def tapa():
    d = DXF("T01", "TAPA", 1, "Roble macizo 18 mm", "Canto frontal recto; visera 22 mm.")
    dep = 212.0
    d.rect(0, 0, P.W, dep)
    for i in range(5):
        d.rect(P.W / 2 - 22.5, 12 + 12 * i, 45, 5)
    d.circle(P.W / 2, P.KNOB_Y - P.T, 3.5)          # eje del mando
    d.circle(P.W / 2, P.KNOB_Y - P.T, 22.0, ENGRAVE)  # aro decorativo
    for x in (26, 100, 424, 498):
        d.circle(x, 9, 2.2, DRILL)
    for x in (26, 498):
        d.circle(x, dep - 12, 2.2, DRILL)
    d.title(P.W, dep)
    return d.save()


def frontal():
    d = DXF("F01", "FRONTAL", 1, "MDF 18 mm", "Desarrollo del plano inclinado (8,37 grados).")
    d.rect(0, 0, P.W, P.SLOPE)
    cx = P.W / 2
    # ventana de pantalla
    d.rect(cx - P.OPEN_W / 2, P.v_of_y(P.SCR_CY) - P.OPEN_H / 2, P.OPEN_W, P.OPEN_H)
    # altavoces
    for s in (-1, 1):
        for drv in (P.WOOF, P.MID, P.TWE):
            d.circle(cx + s * P.X_DRV, P.v_of_y(drv["y"]), drv["cut"] / 2)
    # alojamientos de imanes del bisel
    for x in (-75, 0, 75):
        for y in (65, 275):
            d.circle(cx + x, P.v_of_y(y), 6.0, POCKET)
    # alojamientos de imanes de la rejilla
    for x in (-P.MAG_X, P.MAG_X):
        for v in (40, 160, 280):
            d.circle(cx + x, v, 6.0, POCKET)
    for v in (12.5, 307.0):
        d.circle(cx, v, 6.0, POCKET)
    d.title(P.W, P.SLOPE)
    return d.save()


def trasero():
    d = DXF("R01", "TRASERO", 1, "MDF 18 mm", "Puerta central desmontable + puertos bass-reflex.")
    d.rect(0, 0, P.W, P.H)
    cx = P.W / 2
    d.rect(cx - P.DOOR_OPEN_W / 2, P.DOOR_OPEN_Y, P.DOOR_OPEN_W, P.DOOR_OPEN_H)
    for x in (P.X_L, P.X_R):
        d.circle(cx + x, P.PORT_Y, P.PORT_D / 2)
    # hueco del ventilador (alineado con la puerta)
    d.circle(cx, P.FAN_Y, P.FAN_D / 2)
    # insertos de la puerta
    for x in (-62, 62):
        for y in (45, 155, 265):
            d.circle(cx + x, y, 2.4, DRILL)
    # uniones
    for x in (30, 130, 394, 494):
        d.circle(x, 9, 2.4, DRILL)
        d.circle(x, P.H - 9, 2.4, DRILL)
    for y in (90, 170, 250):
        d.circle(9, y, 2.4, DRILL)
        d.circle(P.W - 9, y, 2.4, DRILL)
    d.title(P.W, P.H)
    return d.save()


def separador(cod):
    h = P.H_BAF - P.T
    db = P.z_inner(P.T) - P.T
    dt = P.z_inner(P.H_BAF) - P.T
    d = DXF(cod, "DIVISORIO", 2, "MDF 18 mm", "Identico al lateral; sella las camaras.")
    d.poly([(0, 0), (db, 0), (dt, h), (0, h)])
    d.rect(6, h - 52, 46, 40, ENGRAVE)
    d.circle(db - 40, 9, 2.2, DRILL)
    d.circle(9, h - 9, 2.2, DRILL)
    d.title(db, h)
    return d.save()


def rejilla():
    d = DXF("G01", "REJILLA", 1, "MDF 18 mm", "Marco portaskin; alojamientos magneticos.")
    sl = P.SLOPE - 6
    d.rect(0, 0, P.W, sl)
    cx = P.W / 2
    vf = P.v_of_y(P.SCR_CY)
    d.rect(cx - 86, vf - 121, 172, 242)
    d.rect(cx - 235, 25, 115, 270)
    d.rect(cx + 120, 25, 115, 270)
    for x in (-P.MAG_X, P.MAG_X):
        for v in (40, 160, 280):
            d.circle(cx + x, v, 5.0, POCKET)
    for v in (12.5, 307.0):
        d.circle(cx, v, 5.0, POCKET)
    d.title(P.W, sl)
    return d.save()


def bisel():
    d = DXF("Z01", "BISEL", 1, "Roble macizo 18 mm", "Marco de pantalla; imanes ocultos.")
    cx = P.BEZ_OW / 2
    d.rect(0, 0, P.BEZ_OW, P.BEZ_OH)
    d.rect(cx - P.BEZ_IW / 2, (P.BEZ_OH - P.BEZ_IH) / 2, P.BEZ_IW, P.BEZ_IH)
    v0 = P.v_of_y(P.SCR_CY) - P.BEZ_OH / 2
    for x in (10, cx, P.BEZ_OW - 10):
        for v in (P.v_of_y(65) - v0, P.v_of_y(275) - v0):
            d.circle(x, v, 5.0, POCKET)
    d.title(P.BEZ_OW, P.BEZ_OH)
    return d.save()


def zocalo():
    d = DXF("P01", "ZOCALO", 1, "Roble macizo 20 mm", "Canal LED perimetral en la cara inferior.")
    d.rect(0, 0, P.PLINTH_W, P.PLINTH_D)
    d.rect(12, 12, P.PLINTH_W - 24, P.PLINTH_D - 24, ENGRAVE)
    for x in (P.PLINTH_W / 2 - P.FOOT_X, P.PLINTH_W / 2 + P.FOOT_X):
        for y in (P.PLINTH_D / 2 - P.FOOT_Z, P.PLINTH_D / 2 + P.FOOT_Z):
            d.circle(x, y, 4.0, DRILL)
    d.circle(P.PLINTH_W / 2, P.PLINTH_D / 2, 12.0)   # pasacables
    d.title(P.PLINTH_W, P.PLINTH_D)
    return d.save()


def puerta():
    d = DXF("M01", "PUERTA", 1, "Roble macizo 18 mm", "Puerta trasera: jack, interruptor y ventilacion.")
    cx = P.DOOR_W / 2
    d.rect(0, 0, P.DOOR_W, P.DOOR_H)
    for x in (-62, 62):
        for y in (20, 130, 240):
            d.circle(cx + x, y, 2.4, DRILL)
    # jack de alimentacion y interruptor
    d.circle(cx + P.JACK_X, P.JACK_Y - P.DOOR_OPEN_Y, P.JACK_D / 2)
    d.rect(cx + P.SW_X - P.SW_W / 2, P.SW_Y - P.DOOR_OPEN_Y, P.SW_W, P.SW_H)
    # rejilla del ventilador
    d.circle(cx, P.FAN_Y - P.DOOR_OPEN_Y, 19.0)
    for (fx, fy) in ((-16, -16), (16, -16), (-16, 16), (16, 16)):
        d.circle(cx + fx, P.FAN_Y - P.DOOR_OPEN_Y + fy, 2.0, DRILL)
    d.title(P.DOOR_W, P.DOOR_H)
    return d.save()


def refuerzo(cod):
    d = DXF(cod, "REFUERZO", 2, "MDF 12 mm", "Rigidiza el frontal en la zona superior.")
    d.rect(0, 0, P.CH_W, 40)
    d.circle(P.CH_W / 2, 20, 15.0)
    d.title(P.CH_W, 40)
    return d.save()


# ---------------------------------------------------------------- pieles
def piel_listones():
    d = DXF("G02", "PIEL-LISTONES", 1, "Roble macizo 18 mm", "Alternativa 2: 11 listones de roble.")
    sl = P.SLOPE - 6
    n, gap = 11, 3.0
    w = (sl - (n - 1) * gap) / n
    for i in range(n):
        d.rect(0, i * (w + gap), P.W, w)
    # marco trasero que los agrupa
    d.rect(6, 6, P.W - 12, sl - 12, ENGRAVE)
    d.title(P.W, sl)
    return d.save()


def piel_perforada():
    d = DXF("G03", "PIEL-PERFORADA", 1, "Chapa acero 1,5 mm", "Alternativa 3: taladro Ø3, paso 12 mm.")
    sl = P.SLOPE - 6
    d.rect(0, 0, P.W, sl)
    cx, vf = P.W / 2, P.v_of_y(P.SCR_CY)
    d.rect(cx - 86, vf - 121, 172, 242)
    r, paso = 1.5, 12.0
    for ix in range(int(10 / paso), int((P.W - 10) / paso) + 1):
        for iy in range(int(10 / paso), int((sl - 10) / paso) + 1):
            x, y = ix * paso, iy * paso
            if abs(x - cx) < 100 and abs(y - vf) < 138:
                continue
            if not (14 < x < P.W - 14 and 14 < y < sl - 14):
                continue
            d.circle(x, y, r)
    d.title(P.W, sl)
    return d.save()


# ---------------------------------------------------------------- contacto
def contacto(files):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        from matplotlib.patches import Polygon, Circle
        from matplotlib.backends.backend_pdf import PdfPages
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
        rejilla(), bisel(), zocalo(), puerta(),
        refuerzo("R02"), refuerzo("R03"),
        piel_listones(), piel_perforada(),
    ]
    print(f"{len(files)} DXF generados en {OUT}")
    for f in files:
        print("  ", os.path.basename(f))
    contacto(files)


if __name__ == "__main__":
    gen()
