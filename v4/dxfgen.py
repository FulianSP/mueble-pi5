# -*- coding: utf-8 -*-
"""
PiConsole 6 - Edicion Capsula (v4)
Generador de DXF R12 por pieza (con ARC para las esquinas curvas).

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
    def __init__(self, cod, nom, qty=1, mat="MDF 18 mm", notes="", thick=None):
        self.cod, self.nom, self.qty, self.mat, self.notes = cod, nom, qty, mat, notes
        self.thick = thick
        self.e = []

    def line(self, x1, y1, x2, y2, capa=CUT):
        self.e.append(f"0\nLINE\n8\n{capa}\n10\n{x1:.3f}\n20\n{y1:.3f}\n11\n{x2:.3f}\n21\n{y2:.3f}")

    def arc(self, cx, cy, r, a0, a1, capa=CUT):
        self.e.append(f"0\nARC\n8\n{capa}\n10\n{cx:.3f}\n20\n{cy:.3f}\n40\n{r:.3f}\n50\n{a0:.3f}\n51\n{a1:.3f}")

    def circle(self, x, y, r, capa=CUT):
        self.e.append(f"0\nCIRCLE\n8\n{capa}\n10\n{x:.3f}\n20\n{y:.3f}\n40\n{r:.3f}")

    def rect(self, x, y, w, h, capa=CUT):
        self.line(x, y, x + w, y, capa)
        self.line(x + w, y, x + w, y + h, capa)
        self.line(x + w, y + h, x, y + h, capa)
        self.line(x, y + h, x, y, capa)

    def rrect(self, x, y, w, h, r, capa=CUT):
        """Rectangulo redondeado; (x,y) es la esquina inferior izquierda."""
        r = min(r, w / 2, h / 2)
        self.line(x + r, y, x + w - r, y, capa)
        self.arc(x + w - r, y + r, r, 270, 360, capa)
        self.line(x + w, y + r, x + w, y + h - r, capa)
        self.arc(x + w - r, y + h - r, r, 0, 90, capa)
        self.line(x + w - r, y + h, x + r, y + h, capa)
        self.arc(x + r, y + h - r, r, 90, 180, capa)
        self.line(x, y + h - r, x, y + r, capa)
        self.arc(x + r, y + r, r, 180, 270, capa)

    def text(self, x, y, s, h=6.0, capa=TEXT):
        self.e.append(f"0\nTEXT\n8\n{capa}\n10\n{x:.3f}\n20\n{y:.3f}\n40\n{h}\n1\n{s.replace(chr(10), ' ')}")

    def title(self, w, h):
        m = 20.0 if max(w, h) > 300 else 10.0
        self.text(m, h + 24, f"{self.cod}   {self.nom}", h=8.5)
        t = f"{w:.1f} x {h:.1f} mm | {self.mat}"
        if self.thick:
            t += f" | e={self.thick:g}"
        t += f" | x{self.qty}"
        self.text(m, h + 14, t, h=5.0)
        if self.notes:
            self.text(m, -28, self.notes, h=4.2)
        self.line(0, 0, 25, 0, ENGRAVE)
        self.line(0, 0, 0, 25, ENGRAVE)
        self.circle(0, 0, 3, ENGRAVE)

    def save(self):
        slug = self.nom.lower().replace(" ", "-").replace("/", "-")
        path = os.path.join(OUT, f"{self.cod}-{slug}.dxf")
        hdr = ("0\nSECTION\n2\nHEADER\n9\n$INSUNITS\n70\n4\n9\n$MEASUREMENT\n70\n1\n0\nENDSEC\n")
        body = "0\nSECTION\n2\nENTITIES\n" + "\n".join(self.e) + "\n0\nENDSEC\n0\nEOF\n"
        with open(path, "w", encoding="ascii", errors="replace") as f:
            f.write(hdr + body)
        return path


FILES = []


def emit(d):
    FILES.append(os.path.basename(d.save()))


# ------------------------------------------------------------------ banda
def banda_layers():
    # desarrollo de cada capa de 8 mm por la fibra media
    for cod, tmid, nom in (("B01", 76.0, "BANDA-EXT"),
                           ("B02", 72.0, "BANDA-INT")):
        w = 2 * (P.W - P.T_BAND - 2 * tmid) + 2 * (P.D - P.T_BAND - 2 * tmid) + 2 * math.pi * tmid
        d = DXF(cod, nom, 1, "Contrachapado flexible 8 mm",
                "Tira curva: desarrollar sobre la fibra media. "
                "Radio minimo 72 mm. Unir en inglete en la trasera.", 8.0)
        d.rect(0, 0, w, P.BAND_H)
        d.text(10, P.BAND_H + 8, f"L = {w:.1f} mm", h=7)
        # marcas de centro de la puerta y de los puertos
        for u in range(0, int(w), 100):
            d.line(u, P.BAND_H - 12, u, P.BAND_H, ENGRAVE)
            d.text(u + 2, P.BAND_H - 10, str(u), h=4, capa=ENGRAVE)
        emit(d)


# ------------------------------------------------------------------ tapa
def tapa():
    d = DXF("T01", "TAPA", 1, "Contrachapado de roble 18 mm",
            "Pocket pantalla 12 mm. Rebaje de asa pasante en el borde trasero. "
            "Taladros de mando y cable.", 18.0)
    d.rrect(0, 0, P.W_RING, P.D_RING, P.R_RING)
    d.rrect((P.W_RING - P.POCKET_W) / 2, P.POCKET_Z + 2,
            P.POCKET_W, P.POCKET_H, P.POCKET_R, POCKET)
    # rebaje del asa abierto al borde trasero (y=0)
    x0 = (P.W_RING - P.HANDLE_W) / 2
    d.line(x0, 0, x0, P.HANDLE_D - 10, CUT)
    d.arc(x0 + 10, P.HANDLE_D - 10, 10, 180, 270, CUT)
    d.line(x0 + 10, P.HANDLE_D, x0 + P.HANDLE_W - 10, P.HANDLE_D, CUT)
    d.arc(x0 + P.HANDLE_W - 10, P.HANDLE_D - 10, 10, 270, 360, CUT)
    d.line(x0 + P.HANDLE_W, P.HANDLE_D - 10, x0 + P.HANDLE_W, 0, CUT)
    # dimple del mando
    d.circle(P.D_RING / 2 + P.KNOB_X, P.KNOB_Z + 2,
             P.KNOB_D / 2 + 4, POCKET)
    d.circle(P.D_RING / 2 + P.KNOB_X, P.KNOB_Z + 2, 3.0, DRILL)
    # paso del cable de pantalla
    d.rect(P.D_RING / 2 + 54, 60, 12, 10, POCKET)
    # taladros de union al borde de la banda
    for i in range(7):
        x = 60 + i * (P.W_RING - 120) / 6
        d.circle(x, 10, 2.2, DRILL)
        d.circle(x, P.D_RING - 10, 2.2, DRILL)
    emit(d)


# ------------------------------------------------------------------ base
def base():
    d = DXF("T02", "BASE", 1, "Contrachapado de roble 18 mm",
            "Rebajes de goma en la cara inferior. Taladros de union.", 18.0)
    d.rrect(0, 0, P.W_RING, P.D_RING, P.R_RING)
    for fx in (P.FOOT_X, P.W_RING - P.FOOT_X):
        for fz in (P.FOOT_Z + 2, P.D - P.FOOT_Z + 2):
            d.circle(fx, fz, P.FOOT_D / 2, POCKET)
    for i in range(7):
        x = 60 + i * (P.W_RING - 120) / 6
        d.circle(x, 10, 2.2, DRILL)
        d.circle(x, P.D_RING - 10, 2.2, DRILL)
    emit(d)


# ------------------------------------------------------------------ bafle
def bafle():
    d = DXF("B03", "BAFLE", 1, "MDF 18 mm",
            "Taladros de altavoces y pasos de tornillo. "
            "Sellar con junta perimetral.", 18.0)
    ox = (508 - (P.IW - 1)) / 2
    oy = (P.D_RING - (P.IH - 1)) / 2
    d.rrect(ox, oy, P.IW - 1, P.IH - 1, P.R_IN - 1)
    for sx in (-1, 1):
        for drv, x in ((P.WOOF, P.X_WOOF), (P.MID, P.X_MID), (P.TWE, P.X_TWE)):
            d.circle(ox + (P.IW - 1) / 2 + sx * x,
                     oy + drv["y"] - 18, drv["cut"] / 2)
    for sx in (-1, 1):
        for y in (30, 210):
            d.circle(ox + 12, oy + y, 2.2, DRILL)
            d.circle(ox + P.IW - 13, oy + y, 2.2, DRILL)
    emit(d)


# ------------------------------------------------------------------ rejilla
def rejilla():
    d = DXF("B04", "REJILLA", 1, "MDF 12 mm",
            "Marco perforado: el tejido se grapa por detrás. "
            "Taladros mayores que el altavoz para dejar salir el sonido.", 12.0)
    ox = (508 - P.GR_W) / 2
    oy = (P.D_RING - P.GR_H) / 2
    d.rrect(ox, oy, P.GR_W, P.GR_H, P.OPEN_R)
    for sx in (-1, 1):
        for drv, x in ((P.WOOF, P.X_WOOF), (P.MID, P.X_MID), (P.TWE, P.X_TWE)):
            d.circle(ox + P.GR_W / 2 + sx * x,
                     oy + drv["y"] - 18, drv["hole"] / 2)
    for sx in (-1, 1):
        for y in (24, 198):
            d.circle(ox + 14, oy + y, 2.2, DRILL)
            d.circle(ox + P.GR_W - 14, oy + y, 2.2, DRILL)
    emit(d)


# ------------------------------------------------------------------ textil
def textil():
    d = DXF("B05", "FRENTE-TEXTIL", 1, "Lino crudo + fieltro 14 mm",
            "Patron de corte del tejido. Margen de grapado 12 mm por detras.")
    d.rrect(0, 0, P.GR_W + 4, P.GR_H + 4, P.OPEN_R)
    d.rrect(8, 8, P.GR_W - 12, P.GR_H - 12, P.OPEN_R - 4, ENGRAVE)
    emit(d)


# ------------------------------------------------------------------ divisores
def divisores():
    d = DXF("B06", "DIVISORIO-A", 1, "MDF 18 mm",
            "Delante de la bahia, de suelo a tapa. Encaja a inglete con B07.", 18.0)
    d.rect(0, 0, P.DIV_A_Z1 - P.DIV_A_Z0, P.H - 2 * P.T)
    emit(d)
    d = DXF("B07", "DIVISORIO-B", 1, "MDF 18 mm",
            "Sobre la bahia. Sella el paso entre camaras.", 18.0)
    d.rect(0, 0, P.DIV_B_Z1 - P.DIV_B_Z0, P.H - P.T - P.DIV_B_Y0)
    emit(d)


# ------------------------------------------------------------------ bahia
def bahia():
    d = DXF("B08", "BAHIA-TECHO", 1, "MDF 18 mm", "", 18.0)
    d.rect(0, 0, P.BAY_OUT_W, P.BAY_OUT_D)
    emit(d)
    d = DXF("B09", "BAHIA-FRENTE", 1, "MDF 18 mm", "", 18.0)
    d.rect(0, 0, P.BAY_OUT_W, P.BAY_H)
    emit(d)
    d = DXF("B10", "BAHIA-LATERAL", 2, "MDF 18 mm", "Par simetrico.", 18.0)
    d.rect(0, 0, P.BAY_OUT_D, P.BAY_H)
    emit(d)


# ------------------------------------------------------------------ puerta
def puerta():
    d = DXF("B11", "PUERTA", 1, "MDF 18 mm",
            "Ventilacion y conectores. Junta de goma perimetral.", 18.0)
    d.rrect(0, 0, P.DOOR_W, P.DOOR_H, P.DOOR_R)
    d.circle(45, P.DOOR_H / 2, P.FAN_D / 2)
    d.circle(P.DOOR_W - 45, P.DOOR_H / 2, P.JACK_D / 2)
    for i in range(6):
        for j in range(4):
            d.circle(90 + 20 * i, 12 + 13 * j, 3.0, DRILL)
    for x in (12, P.DOOR_W - 12):
        for y in (12, P.DOOR_H - 12):
            d.circle(x, y, 2.2, DRILL)
    emit(d)


# ------------------------------------------------------------------ bisel
def bisel():
    d = DXF("B12", "BISEL-PANTALLA", 1, "Nogal 6 mm",
            "Marco de la pantalla. Ventana 166 x 98.", 6.0)
    d.rrect(0, 0, P.BEZ_W, P.BEZ_H, P.BEZ_R)
    d.rrect((P.BEZ_W - P.WIN_W) / 2, (P.BEZ_H - P.WIN_H) / 2,
            P.WIN_W, P.WIN_H, P.WIN_R)
    emit(d)


# ------------------------------------------------------------------ trasera pantalla
def tapa_pantalla():
    d = DXF("B13", "JUNTA-PANTALLA", 1, "Espuma EPDM 3 mm",
            "Marco de estanqueidad alrededor del modulo. Se comprime bajo el bisel.", 3.0)
    d.rrect(0, 0, P.BEZ_W, P.BEZ_H, P.BEZ_R)
    d.rrect((P.BEZ_W - P.SCR_W) / 2, (P.BEZ_H - P.SCR_H) / 2,
            P.SCR_W, P.SCR_H, 6)
    emit(d)


# ------------------------------------------------------------------ plantilla
def plantilla():
    d = DXF("B14", "PLANTILLA-ALTAVOCES", 1, "MDF 6 mm",
            "Plantilla 1:1 para comprobar los diametros reales antes de cortar.")
    d.rect(0, 0, 540, 260)
    for sx in (-1, 1):
        for drv, x in ((P.WOOF, P.X_WOOF), (P.MID, P.X_MID), (P.TWE, P.X_TWE)):
            cx, cy = 270 + sx * x, drv["y"] + 18
            d.circle(cx, cy, drv["cut"] / 2)
            d.circle(cx, cy, drv["od"] / 2, ENGRAVE)
            d.text(cx - 12, cy - 3, drv["name"].split()[0], h=5, capa=ENGRAVE)
    d.text(20, 246, "Comprobar contra el altavoz real antes de mecanizar", h=6)
    emit(d)


def main():
    banda_layers()
    tapa()
    base()
    bafle()
    rejilla()
    textil()
    divisores()
    bahia()
    puerta()
    bisel()
    tapa_pantalla()
    plantilla()
    print(f"DXF generados: {len(FILES)}")
    for f in FILES:
        print(" ", f)


if __name__ == "__main__":
    main()
