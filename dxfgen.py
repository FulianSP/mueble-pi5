# -*- coding: utf-8 -*-
"""Generador de DXF (R12) por pieza, listo para corte por CNC."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import parametros as P

OUT = os.path.join(HERE, "salida", "dxf")
os.makedirs(OUT, exist_ok=True)


class DXF:
    def __init__(self):
        self.e = []

    def line(self, x1, y1, x2, y2, capa="CORTE"):
        self.e.append(f"0\nLINE\n8\n{capa}\n10\n{x1:.3f}\n20\n{y1:.3f}\n11\n{x2:.3f}\n21\n{y2:.3f}")

    def rect(self, x, y, w, h, capa="CORTE"):
        self.line(x, y, x + w, y, capa)
        self.line(x + w, y, x + w, y + h, capa)
        self.line(x + w, y + h, x, y + h, capa)
        self.line(x, y + h, x, y, capa)

    def circle(self, x, y, r, capa="CORTE"):
        self.e.append(f"0\nCIRCLE\n8\n{capa}\n10\n{x:.3f}\n20\n{y:.3f}\n40\n{r:.3f}")

    def text(self, x, y, s, h=6.0, capa="TEXTO"):
        self.e.append(f"0\nTEXT\n8\n{capa}\n10\n{x:.3f}\n20\n{y:.3f}\n40\n{h}\n1\n{s}")

    def save(self, path):
        hdr = ("0\nSECTION\n2\nHEADER\n9\n$INSUNITS\n70\n4\n9\n$MEASUREMENT\n70\n1\n0\nENDSEC\n")
        body = "0\nSECTION\n2\nENTITIES\n" + "\n".join(self.e) + "\n0\nENDSEC\n0\nEOF\n"
        with open(path, "w", encoding="ascii", errors="replace") as f:
            f.write(hdr + body)


def caja(d, w, h, cod, nom, e):
    d.rect(0, 0, w, h)
    d.text(6, h - 14, f"{cod}  {nom}", h=7)
    d.text(6, h - 24, f"{w:.0f} x {h:.0f} x {e:.0f} mm", h=5)


def gen():
    # ---------------------------------------------------------- F01 frontal
    d = DXF()
    caja(d, P.W, P.H, "F01", "FRONTAL", P.T)
    ox, oy = P.W / 2, 0
    d.rect(ox - P.OPEN_W / 2, P.SCR_CY - P.OPEN_H / 2, P.OPEN_W, P.OPEN_H)
    for s in (1, -1):
        d.circle(ox + s * abs(P.X_L), P.WOOF["y"], P.WOOF["cut"] / 2)
        d.circle(ox + s * (P.X_L + P.MID["dx"]), P.MID["y"], P.MID["cut"] / 2)
        d.circle(ox + s * (P.X_L + P.TWE["dx"]), P.TWE["y"], P.TWE["cut"] / 2)
    for (bx, by) in [(-70, 65), (70, 65), (-70, 275), (70, 275), (0, 65), (0, 275)]:
        d.circle(ox + bx, by, 3.0, capa="TALADRO")
    d.save(os.path.join(OUT, "F01-frontal.dxf"))

    # ---------------------------------------------------------- F02 trasero
    d = DXF()
    caja(d, P.W, P.H, "F02", "TRASERO", P.T)
    ox = P.W / 2
    d.circle(ox + P.X_L, P.PORT_Y, P.PORT_D / 2)
    d.circle(ox + P.X_R, P.PORT_Y, P.PORT_D / 2)
    d.rect(ox - 41, 33, 82, 18)
    d.circle(ox + P.JACK_X, P.JACK_Y, P.JACK_D / 2)
    d.rect(ox + P.SW_X - P.SW_W / 2, P.SW_Y, P.SW_W, P.SW_H)
    d.circle(ox, 285, 19.0)
    for (fx, fy) in [(-16, 269), (16, 269), (-16, 301), (16, 301)]:
        d.circle(ox + fx, fy, 2.25, capa="TALADRO")
    for yy in (215, 225, 235, 245, 255):
        d.rect(ox - 22.5, yy, 45, 5)
    for (sx, sy) in [(-230, 331), (-115, 331), (0, 331), (115, 331), (230, 331),
                     (-230, 9), (-115, 9), (0, 9), (115, 9), (230, 9),
                     (-271, 80), (-271, 170), (-271, 260),
                     (271, 80), (271, 170), (271, 260)]:
        d.circle(ox + sx, sy, 2.25, capa="TALADRO")
    d.save(os.path.join(OUT, "F02-trasero.dxf"))

    # ---------------------------------------------------------- laterales
    for cod in ("L01", "L02"):
        d = DXF()
        d.rect(0, 0, P.ID, P.H)
        d.text(6, P.H - 14, f"{cod}  LATERAL", h=7)
        d.text(6, P.H - 24, f"{P.H:.0f} x {P.ID:.0f} x {P.T:.0f} mm", h=5)
        d.save(os.path.join(OUT, f"{cod}-lateral.dxf"))

    # ---------------------------------------------------------- tapa / base
    for cod, nom, vents in (("T01", "TAPA", False), ("B01", "BASE", True)):
        d = DXF()
        caja(d, P.IW, P.ID, cod, nom, P.T)
        if vents:
            for zz in (120, 130, 140, 150, 160):
                d.rect(P.IW / 2 - 22.5, zz, 45, 5)
        d.save(os.path.join(OUT, f"{cod}-{'tapa' if cod=='T01' else 'base'}.dxf"))

    # ---------------------------------------------------------- divisorios
    for cod in ("D01", "D02"):
        d = DXF()
        caja(d, P.IH, P.ID, cod, "DIVISORIO", P.T)
        d.circle(P.IH - 14, 30, 7.0)
        d.save(os.path.join(OUT, f"{cod}-divisorio.dxf"))

    # ---------------------------------------------------------- refuerzos
    for cod in ("R01", "R02"):
        d = DXF()
        caja(d, P.CH_W, P.ID, cod, "REFUERZO", P.T_BRACE)
        d.circle(P.CH_W / 2, P.ID / 2, 60.0)
        d.save(os.path.join(OUT, f"{cod}-refuerzo.dxf"))

    # ---------------------------------------------------------- bisel
    d = DXF()
    caja(d, P.BEZ_OW, P.BEZ_OH, "Z01", "BISEL", P.BEZ_T)
    d.rect((P.BEZ_OW - P.BEZ_IW) / 2, (P.BEZ_OH - P.BEZ_IH) / 2, P.BEZ_IW, P.BEZ_IH)
    for (bx, by) in [(-70, 65), (70, 65), (-70, 275), (70, 275), (0, 65), (0, 275)]:
        d.circle(P.BEZ_OW / 2 + bx, by - (P.SCR_CY - P.BEZ_OH / 2), 2.25, capa="TALADRO")
    d.save(os.path.join(OUT, "Z01-bisel.dxf"))

    print("DXF generados en", OUT)


if __name__ == "__main__":
    gen()
