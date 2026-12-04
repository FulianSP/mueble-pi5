# -*- coding: utf-8 -*-
"""
PiConsole 6 - Edicion Capsula (v4)
Modelo 3D parametrico.
    ~/.local/bin/freecadcmd modelo_freecad.py
Genera  salida/PiConsole6-Capsula.FCStd  y  .step
"""
import os
import sys
import math

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import FreeCAD as App
import Part
from FreeCAD import Vector as V
import parametros as P
import _geo as G

OUT = os.path.join(HERE, "salida")
os.makedirs(OUT, exist_ok=True)

T, W, H, D = P.T, P.W, P.H, P.D
IW, IH, ID = P.IW, P.IH, P.ID
Z_BAF, Z_GRILLE, Z_FABRIC = P.Z_BAF, P.Z_GRILLE, P.Z_FABRIC
CY = (T + H - T) / 2.0          # centro vertical de la boca: 131

SAGE    = (0.43, 0.49, 0.40)
SAGE2   = (0.30, 0.35, 0.29)
OAK     = (0.45, 0.33, 0.21)
OAK2    = (0.32, 0.23, 0.14)
LINEN   = (0.84, 0.80, 0.70)
LEATHER = (0.45, 0.24, 0.12)
BRASS   = (0.72, 0.55, 0.26)
ALU     = (0.66, 0.68, 0.70)
PVC     = (0.74, 0.74, 0.72)
DARK    = (0.08, 0.08, 0.09)
RUBBER  = (0.10, 0.10, 0.11)

parts = []
refs = []


def add(nm, shp, col):
    parts.append((nm, shp, col))


def addref(nm, shp, col):
    refs.append((nm, shp, col))


# ------------------------------------------------------------------ banda
outer = G.prism_xz(W, D, P.BAND_H, P.R_OUT, 0, D / 2, T)
inner = G.prism_xz(IW, ID, P.BAND_H, P.R_IN, 0, D / 2, T)
band = outer.cut(inner)

# boca delantera
band = band.cut(G.prism_xy(P.OPEN_W, P.OPEN_H, 22, P.OPEN_R,
                           0, CY, P.Z_GRILLE - 1))
# puerta trasera
band = band.cut(G.box(-P.DOOR_W / 2, P.BAY_Y, -1,
                      P.DOOR_W, P.DOOR_H, P.T_BAND + 1))
# pasos de los puertos
for sx in (-1, 1):
    band = band.cut(G.cyl(sx * P.PORT_X, P.PORT_Y, -1,
                          P.PORT_D / 2, P.T_BAND + 2))
    band = band.cut(G.cyl(sx * P.PORT_X, P.PORT_Y, P.T_BAND - 1,
                          P.PORT_D / 2 + 3.5, 6))
add("Banda", band, SAGE)

# ------------------------------------------------------------------ base
base = G.prism_xz(P.W_RING, P.D_RING, T, P.R_RING, 0, D / 2, 0)
for fx in (-P.FOOT_X, P.FOOT_X):
    for fz in (P.FOOT_Z, D - P.FOOT_Z):
        base = base.cut(G.cyl(fx, -1, fz, P.FOOT_D / 2, P.FOOT_H + 1, axis="y"))
add("Base", base, OAK)

# ------------------------------------------------------------------ tapa
top = G.prism_xz(P.W_RING, P.D_RING, T, P.R_RING, 0, D / 2, H - T)
# alojamiento de la pantalla
top = top.cut(G.prism_xz(P.POCKET_W, P.POCKET_H, P.POCKET_D + 2, P.POCKET_R,
                         0, P.SCR_CZ, H - P.POCKET_D))
# dimple del mando y paso del eje del codificador
top = top.cut(G.cyl(P.KNOB_X, H - 6, P.KNOB_Z, P.KNOB_D / 2 + 4, 8, axis="y"))
top = top.cut(G.cyl(P.KNOB_X, H - T, P.KNOB_Z, 5, 12, axis="y"))
# rebaje del asa
top = top.cut(G.prism_xz(P.HANDLE_W, P.HANDLE_D, 10, 10,
                         0, P.HANDLE_Z, H - 8))
# paso del cable de pantalla, fuera del divisorio
top = top.cut(G.box(54, H - T, 58, 12, T + 1, 10))
add("Tapa", top, OAK)

# ------------------------------------------------------------------ bafle
baf = G.prism_xy(IW - 1, IH - 1, T, P.R_IN - 1, 0, CY, Z_BAF)
tools = []
for sx in (-1, 1):
    tools.append(G.cyl(sx * P.X_WOOF, P.WOOF["y"], Z_BAF - 1,
                       P.WOOF["cut"] / 2, T + 2))
for x, y, d in ((P.X_MID, P.MID["y"], P.MID["cut"]),
                (-P.X_MID, P.MID["y"], P.MID["cut"]),
                (P.X_TWE, P.TWE["y"], P.TWE["cut"]),
                (-P.X_TWE, P.TWE["y"], P.TWE["cut"])):
    tools.append(G.cyl(x, y, Z_BAF - 1, d / 2, T + 2))
baf = G.cut_all(baf, tools)
baf = baf.cut(band)          # ajusta el contorno a la cara interior curva
add("Bafle", baf, SAGE2)

# ------------------------------------------------------------------ rejilla
gr = G.prism_xy(P.GR_W, P.GR_H, P.T_GRILLE, P.OPEN_R, 0, CY, Z_GRILLE)
gt = []
for sx in (-1, 1):
    for d in (P.WOOF, P.MID, P.TWE):
        x = sx * {"Grave 12 cm": P.X_WOOF, "Medio 8 cm": P.X_MID,
                  "Agudo 5 cm": P.X_TWE}[d["name"]]
        gt.append(G.cyl(x, d["y"], Z_GRILLE - 1, d["hole"] / 2, P.T_GRILLE + 2))
gr = G.cut_all(gr, gt)
add("Rejilla", gr, OAK)

# ------------------------------------------------------------------ tejido
fab = G.prism_xy(P.GR_W + 4, P.GR_H + 4, P.T_FABRIC, P.OPEN_R, 0, CY, Z_FABRIC)
fab = fab.fuse(G.prism_xy(P.GR_W - 20, P.GR_H - 20, 5, P.OPEN_R - 6,
                          0, CY, Z_FABRIC + P.T_FABRIC))
add("Tejido", fab, LINEN)

# ------------------------------------------------------------------ bahia
bay = G.prism_xy(P.BAY_OUT_W, P.BAY_OUT_H, P.BAY_OUT_D, 8,
                 0, P.BAY_OUT_Y + P.BAY_OUT_H / 2, P.BAY_Z)
bay = bay.cut(G.box(-P.BAY_W / 2, P.BAY_Y, P.BAY_Z,
                    P.BAY_W, P.BAY_H, P.BAY_D + 1))
add("Bahia", bay, SAGE2)

# ------------------------------------------------------------------ divisores
add("Divisorio A", G.box(-P.X_DIV, T, P.DIV_A_Z0,
                         2 * P.X_DIV, H - 2 * T, P.DIV_A_Z1 - P.DIV_A_Z0), SAGE2)
add("Divisorio B", G.box(-P.X_DIV, P.DIV_B_Y0, P.DIV_B_Z0,
                         2 * P.X_DIV, H - T - P.DIV_B_Y0,
                         P.DIV_B_Z1 - P.DIV_B_Z0), SAGE2)

# ------------------------------------------------------------------ puerta
door = G.prism_xy(P.DOOR_W, P.DOOR_H, P.DOOR_T, P.DOOR_R,
                  0, P.BAY_Y + P.DOOR_H / 2, 1)
dt = [G.cyl(-55, P.BAY_Y + 32, 0, P.FAN_D / 2, P.DOOR_T + 4),
      G.cyl(55, P.BAY_Y + 32, 0, P.JACK_D / 2, P.DOOR_T + 4)]
for i in range(5):
    for j in range(4):
        dt.append(G.cyl(-10 + 12 * i, P.BAY_Y + 18 + 12 * j, 0, 3.0,
                        P.DOOR_T + 4))
door = G.cut_all(door, dt)
add("Puerta", door, OAK2)

# ------------------------------------------------------------------ puertos
for sx in (-1, 1):
    x = sx * P.PORT_X
    t = G.cyl(x, P.PORT_Y, P.T_BAND, P.PORT_D / 2 + 6, 5)
    t = t.fuse(G.cyl(x, P.PORT_Y, P.T_BAND, P.PORT_D / 2, P.PORT_L))
    t = t.cut(G.cyl(x, P.PORT_Y, P.T_BAND - 4.5, P.PORT_D / 2 - 2,
                    P.PORT_L + 6))
    addref(f"Puerto {'Izq' if sx < 0 else 'Der'}", t, PVC)

# ------------------------------------------------------------------ cajas de medios
for sx in (-1, 1):
    x = sx * P.MID_CUP_X
    cup = G.cyl(x, P.MID["y"], Z_BAF - P.MID_CUP_L, P.MID_CUP_D / 2,
                P.MID_CUP_L)
    cup = cup.cut(G.cyl(x, P.MID["y"], Z_BAF - P.MID_CUP_L + 3,
                        P.MID_CUP_D / 2 - 3, P.MID_CUP_L))
    addref(f"Kubo medios {'Izq' if sx < 0 else 'Der'}", cup, PVC)

# ------------------------------------------------------------------ pantalla
scr = G.prism_xz(P.SCR_W, P.SCR_H, P.SCR_D, 6, 0, P.SCR_CZ, H - P.POCKET_D)
add("Pantalla", scr, DARK)

bez = G.prism_xz(P.BEZ_W, P.BEZ_H, P.BEZ_T, P.BEZ_R, 0, P.SCR_CZ,
                 H - P.POCKET_D + P.SCR_D)
bez = bez.cut(G.prism_xz(P.WIN_W, P.WIN_H, P.BEZ_T + 2, P.WIN_R,
                         0, P.SCR_CZ, H - P.POCKET_D + P.SCR_D - 0.2))
add("Bisel", bez, OAK2)

# ------------------------------------------------------------------ asa
def _strap():
    a, b, th = 13.0, 24.0, 4.0
    z0, y0 = P.HANDLE_Z, H - 8
    n = 36
    out, inn = [], []
    for i in range(n + 1):
        t = math.pi * i / n
        out.append(V(0, y0 + b * math.sin(t), z0 - a * math.cos(t)))
        inn.append(V(0, y0 + (b - th) * math.sin(t),
                     z0 - (a - th) * math.cos(t)))
    wire = Part.makePolygon(out + inn[::-1] + [out[0]])
    face = Part.Face(wire)
    s = face.extrude(V(90, 0, 0))
    return s.translate(V(-45, 0, 0))


add("Asa", _strap(), LEATHER)
for z in (P.HANDLE_Z - 13, P.HANDLE_Z + 13):
    add("Herraje asa", G.box(-50, H - 8, z - 2.5, 100, 4, 5), BRASS)

# ------------------------------------------------------------------ mando / patas / placa
aro = G.cyl(P.KNOB_X, H - 6, P.KNOB_Z, P.KNOB_D / 2 + 2, 2, axis="y")
aro = aro.cut(G.cyl(P.KNOB_X, H - 8, P.KNOB_Z, P.KNOB_D / 2, 4, axis="y"))
add("Aro mando", aro, BRASS)
add("Mando", G.cyl(P.KNOB_X, H - 6, P.KNOB_Z, P.KNOB_D / 2, P.KNOB_H + 6, axis="y"), ALU)
for fx in (-P.FOOT_X, P.FOOT_X):
    for fz in (P.FOOT_Z, D - P.FOOT_Z):
        add(f"Pata {fx:+.0f}/{fz:.0f}",
            G.cyl(fx, 0, fz, P.FOOT_D / 2, P.FOOT_H, axis="y"), RUBBER)
add("Placa", G.box(-200, 36, Z_FABRIC + P.T_FABRIC + 5, 40, 8, 1.5), BRASS)

# ------------------------------------------------------------------ referencias
for sx, tag in ((-1, "Izq"), (1, "Der")):
    for d, x in ((P.WOOF, P.X_WOOF), (P.MID, P.X_MID), (P.TWE, P.X_TWE)):
        if d is P.MID:
            body = G.cyl(sx * x, d["y"], Z_BAF - d["depth"], 36, d["depth"])
            flange = G.cyl(sx * x, d["y"], Z_BAF + 18, d["od"] / 2, 6)
            addref(f"{d['name']} {tag}", body.fuse(flange), DARK)
        else:
            addref(f"{d['name']} {tag}",
                   G.cyl(sx * x, d["y"], Z_BAF - d["depth"],
                         d["od"] / 2, d["depth"]), DARK)

addref("Bandeja", G.box(-100, P.BAY_Y + 2, 20, 200, 3, 82), (0.30, 0.32, 0.34))
addref("Raspberry Pi 5", G.box(-29, P.BAY_Y + 6, 22, 58, P.PI_H, P.PI_L),
       (0.10, 0.45, 0.20))
addref("DigiAMP+", G.box(-29, P.BAY_Y + 7.6, 22, 58, P.HAT_H, P.HAT_L),
       (0.55, 0.10, 0.10))
addref("Codificador", G.box(P.KNOB_X - 6, H - 32, P.KNOB_Z - 6, 12, 14, 12),
       (0.25, 0.25, 0.28))

# ------------------------------------------------------------------ documento
doc = App.newDocument("PiConsole6Capsula")
for nm, shp, col in parts + refs:
    o = doc.addObject("Part::Feature",
                      nm.replace(" ", "").replace("+", "").replace("/", ""))
    o.Label = nm
    o.Shape = shp
    try:
        o.ViewObject.ShapeColor = col
    except Exception:
        pass
doc.recompute()

ref_labels = {r[0] for r in refs}
cabinet = [o for o in doc.Objects if o.Label not in ref_labels]
Part.export(cabinet, os.path.join(OUT, "PiConsole6-Capsula.step"))
doc.saveAs(os.path.join(OUT, "PiConsole6-Capsula.FCStd"))

print("\n" + "=" * 70)
print(" MODELO PiConsole 6 - Edicion Capsula (v4)")
print("=" * 70)
tot = 0.0
for o in cabinet:
    v = o.Shape.Volume / 1e6
    tot += v
    bb = o.Shape.BoundBox
    print(f" {o.Label:20s} V={v:7.3f} L  bbox {bb.XLength:6.1f} x {bb.YLength:6.1f} x {bb.ZLength:6.1f}")
print("-" * 70)
print(f" Volumen de material: {tot:.2f} L")
print(P.resumen())
