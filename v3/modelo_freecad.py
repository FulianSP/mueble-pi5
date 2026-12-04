# -*- coding: utf-8 -*-
"""
PiConsole 6 - Edicion Horizonte (v3)
Modelo 3D parametrico. Ejecutar con:
    ~/.local/bin/freecadcmd modelo_freecad.py
Genera:
    salida/PiConsole6-Horizonte.FCStd
    salida/PiConsole6-Horizonte.step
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

OUT = os.path.join(HERE, "salida")
os.makedirs(OUT, exist_ok=True)

T, W, H, D = P.T, P.W, P.H, P.D
IW, IH, ID = P.IW, P.IH, P.ID
DF = P.D_FRONT


# ------------------------------------------------------------------ helpers
def box(x, y, z, dx, dy, dz):
    return Part.makeBox(dx, dy, dz, V(x, y, z))


def cyl(x, y, z, r, h, axis="z"):
    d = {"z": V(0, 0, 1), "y": V(0, 1, 0), "x": V(1, 0, 0)}[axis]
    return Part.makeCylinder(r, h, V(x, y, z), d)


def cut_all(base, tools):
    s = base
    for t in tools:
        s = s.cut(t)
    return s


parts = []      # (nombre, forma, color)
refs = []       # referencias: altavoces, electronica, pantalla

BODY  = (0.58, 0.56, 0.51)      # gris calido RAL 7032
BODY2 = (0.40, 0.39, 0.36)
OAK   = (0.72, 0.55, 0.33)
LINEN = (0.82, 0.78, 0.68)
BRASS = (0.74, 0.56, 0.24)
ALU   = (0.66, 0.68, 0.70)
PVC   = (0.74, 0.74, 0.72)
DARK  = (0.10, 0.10, 0.11)

# ------------------------------------------------------------------ laterales
for nm, x0 in (("Lateral Izq", -W / 2), ("Lateral Der", W / 2 - T)):
    parts.append((nm, box(x0, T, 0, T, IH, D), BODY))

# ------------------------------------------------------------------ base
base = box(-W / 2, 0, 0, W, T, DF)
# ranuras de ventilacion bajo la bahia central
for i in range(4):
    base = base.cut(box(-40, -1, 90 + 14 * i, 80, T + 2, 6))
parts.append(("Base", base, BODY))

# ------------------------------------------------------------------ tapa de roble
top = box(-W / 2 - 5, H - T, 0, W + 10, T, DF + 7)
top = top.cut(cyl(P.KNOB_X, H - T - 1, P.KNOB_Z, 4.2, T + 2, "y"))
# chaflan inferior del canto (sombra)
top = top.cut(box(-W / 2 - 6, H - T, DF + 6, W + 12, 2, 2))
parts.append(("Tapa", top, OAK))

# ------------------------------------------------------------------ trasero
rea = box(-IW / 2, T, 0, IW, IH, T)
rea = cut_all(rea, [
    box(-P.DOOR_OPEN_W / 2, P.DOOR_OPEN_Y, -1, P.DOOR_OPEN_W, P.DOOR_OPEN_H, T + 2),
    cyl(P.X_WOOF_L, P.PORT_Y, -1, P.PORT_D / 2, T + 2),
    cyl(P.X_WOOF_R, P.PORT_Y, -1, P.PORT_D / 2, T + 2),
])
for sx in (-1, 1):
    for sy in (45, 110, 175):
        rea = rea.cut(cyl(sx * 60, sy, -1, 2.25, 14))
parts.append(("Trasero", rea, BODY))

# ------------------------------------------------------------------ frontal (bafle)
baf = box(-IW / 2, T, D - T, IW, IH, T)
tools = []
# ventana de pantalla
tools.append(box(-P.BEZ_REB_W / 2, P.SCR_CY - P.BEZ_REB_H / 2, D - T - 1,
                 P.BEZ_REB_W, P.BEZ_REB_H, T + 2))
# altavoces
for sx in (-1, 1):
    tools.append(cyl(sx * P.X_WOOF, P.WOOF["y"], D - T - 1, P.WOOF["cut"] / 2, T + 2))
    tools.append(cyl(sx * P.X_MID, P.MID["y"], D - T - 1, P.MID["cut"] / 2, T + 2))
    tools.append(cyl(sx * P.X_MID, P.TWE["y"], D - T - 1, P.TWE["cut"] / 2, T + 2))
# alojamientos de los imanes de la rejilla
for x in (-370, 370, -135, 135):
    for y in (30, 190):
        tools.append(cyl(x, y, D - 3, P.MAG_D / 2, 3.2))
# alojamientos de los imanes del bisel
for x in (-105, 105):
    tools.append(cyl(x, P.SCR_CY, D - 3, P.MAG_D / 2, 3.2))
for y in (47, 174):
    tools.append(cyl(0, y, D - 3, P.MAG_D / 2, 3.2))
baf = cut_all(baf, tools)
parts.append(("Frontal", baf, BODY))

# ------------------------------------------------------------------ divisorios
for nm, x0 in (("Divisorio Izq", P.X_DIV_L), ("Divisorio Der", P.X_DIV_R)):
    parts.append((nm, box(x0, T, T, T, IH, ID), BODY2))

# ------------------------------------------------------------------ refuerzos
for nm, xc in (("Refuerzo Izq", P.X_L), ("Refuerzo Der", P.X_R)):
    parts.append((nm, box(xc - P.CH_W / 2, H - T - 12, T, P.CH_W, 12, 60), BODY2))

# ------------------------------------------------------------------ rejilla
gr = box(-P.GR_W / 2, P.GR_Y0, D, P.GR_W, P.GR_H, P.GR_T)
gt = []
for sx in (-1, 1):
    gt.append(cyl(sx * P.X_WOOF, P.WOOF["y"], D - 1, P.WOOF["hole"] / 2, P.GR_T + 2))
    gt.append(cyl(sx * P.X_MID, P.MID["y"], D - 1, P.MID["hole"] / 2, P.GR_T + 2))
    gt.append(cyl(sx * P.X_MID, P.TWE["y"], D - 1, P.TWE["hole"] / 2, P.GR_T + 2))
gt.append(box(-P.GAP_W / 2, P.SCR_CY - P.GAP_H / 2, D - 1,
              P.GAP_W, P.GAP_H, P.GR_T + 2))
for x in (-370, 370, -135, 135):
    for y in (30, 190):
        gt.append(cyl(x, y, D - 0.2, P.MAG_D / 2, 3.2))
gr = cut_all(gr, gt)
parts.append(("Rejilla", gr, OAK))

# ------------------------------------------------------------------ tejido
fab = box(-P.FAB_W / 2, 28, D + P.GR_T, P.FAB_W, P.FAB_H, P.T_FABRIC)
fab = fab.cut(box(-P.GAP_W / 2, P.SCR_CY - P.GAP_H / 2, D + P.GR_T - 1,
                  P.GAP_W, P.GAP_H, P.T_FABRIC + 2))
parts.append(("Tejido", fab, LINEN))

# ------------------------------------------------------------------ bisel
bez = box(-P.BEZ_W / 2, P.SCR_CY - P.BEZ_H / 2, D, P.BEZ_W, P.BEZ_H, P.BEZ_T)
bez = cut_all(bez, [
    box(-P.WIN_W / 2, P.SCR_CY - P.WIN_H / 2, D - 1, P.WIN_W, P.WIN_H, P.BEZ_T + 2),
    box(-P.BEZ_REB_W / 2, P.SCR_CY - P.BEZ_REB_H / 2, D - 1,
        P.BEZ_REB_W, P.BEZ_REB_H, P.BEZ_REB_D + 1),
])
for x in (-105, 105):
    bez = bez.cut(cyl(x, P.SCR_CY, D - 0.2, P.MAG_D / 2, 3.2))
for y in (47, 174):
    bez = bez.cut(cyl(0, y, D - 0.2, P.MAG_D / 2, 3.2))
parts.append(("Bisel", bez, OAK))

# ------------------------------------------------------------------ tapa trasera del bisel
cover = box(-P.COVER_W / 2, P.SCR_CY - P.COVER_H / 2, D - T - 3,
            P.COVER_W, P.COVER_H, P.COVER_T)
cover = cover.cut(box(-10, P.SCR_CY - 60, D - T - 4, 20, 12, 5))
parts.append(("Tapa pantalla", cover, DARK))

# ------------------------------------------------------------------ puerta trasera
door = box(-P.DOOR_W / 2, 25, -T, P.DOOR_W, P.DOOR_H, T)
door = cut_all(door, [
    cyl(0, P.FAN_Y, -T - 1, 19.0, T + 2),
    cyl(P.JACK_X, P.JACK_Y, -T - 1, P.JACK_D / 2, T + 2),
    box(P.SW_X - P.SW_W / 2, P.SW_Y - P.SW_H / 2, -T - 1, P.SW_W, P.SW_H, T + 2),
])
for sx in (-1, 1):
    for sy in (45, 110, 175):
        door = door.cut(cyl(sx * 60, sy, -T - 1, 2.25, T + 2))
for (fx, fy) in ((-14, P.FAN_Y - 14), (14, P.FAN_Y - 14),
                 (-14, P.FAN_Y + 14), (14, P.FAN_Y + 14)):
    door = door.cut(cyl(fx, fy, -T - 1, 2.0, T + 2))
parts.append(("Puerta", door, OAK))

# ------------------------------------------------------------------ patas
for (fx, fz) in ((-P.FOOT_X, P.FOOT_Z), (P.FOOT_X, P.FOOT_Z),
                 (-P.FOOT_X, P.D - P.FOOT_Z), (P.FOOT_X, P.D - P.FOOT_Z)):
    parts.append((f"Pata {fx:+.0f}/{fz:.0f}",
                  Part.makeCone(23.0, 14.0, P.LEG_H, V(fx, 0, fz), V(0, -1, 0)), OAK))
    parts.append((f"Regaton {fx:+.0f}/{fz:.0f}",
                  cyl(fx, -P.LEG_H - 15, fz, 14.0, 15.0, "y"), BRASS))

parts.append(("Aro mando", cyl(P.KNOB_X, H, P.KNOB_Z, P.KNOB_D / 2 + 2, 2, "y"), BRASS))
parts.append(("Mando", cyl(P.KNOB_X, H + 2, P.KNOB_Z, P.KNOB_D / 2, P.KNOB_H, "y"), ALU))

# ------------------------------------------------------------------ LED
for (x, z, dx, dz) in ((-398, 18, 2, 204), (396, 18, 2, 204),
                       (-398, 4, 796, 2), (-398, 236, 796, 2)):
    parts.append(("LED", box(x, -2, z, dx, 2, dz), (1.0, 0.80, 0.50)))

# ------------------------------------------------------------------ referencias
refs.append(("Pantalla", box(-P.SCR_W / 2, P.SCR_CY - P.SCR_H / 2,
                             D + P.BEZ_REB_D - P.SCR_D, P.SCR_W, P.SCR_H, P.SCR_D), DARK))

for sx, tag in ((-1, "Izq"), (1, "Der")):
    xw, xm = sx * P.X_WOOF, sx * P.X_MID
    refs.append((f"{P.WOOF['name']} {tag}",
                 cyl(xw, P.WOOF["y"], D - T - P.WOOF["depth"], P.WOOF["od"] / 2,
                     P.WOOF["depth"]), DARK))
    refs.append((f"{P.MID['name']} {tag}",
                 cyl(xm, P.MID["y"], D - T - P.MID["depth"], P.MID["od"] / 2,
                     P.MID["depth"]), DARK))
    refs.append((f"{P.TWE['name']} {tag}",
                 cyl(xm, P.TWE["y"], D - T - P.TWE["depth"], P.TWE["od"] / 2,
                     P.TWE["depth"]), DARK))
    tube = cyl(xm, P.MID["y"], D - T - P.MID_CUP_L, P.MID_CUP_D / 2, P.MID_CUP_L)
    tube = tube.cut(cyl(xm, P.MID["y"], D - T - P.MID_CUP_L + 3, P.MID_CUP_D / 2 - 3,
                        P.MID_CUP_L - 3))
    refs.append((f"Kubo medios {tag}", tube, PVC))
    port = cyl(xw, P.PORT_Y, -5, P.PORT_D / 2, P.PORT_TUBE + 5)
    port = port.fuse(cyl(xw, P.PORT_Y, -5, 27.5, 5))
    port = port.cut(cyl(xw, P.PORT_Y, -5.5, P.PORT_D / 2 - 1.5, P.PORT_TUBE + 6))
    refs.append((f"Puerto {tag}", port, PVC))

refs.append(("Bandeja", box(-60, P.TRAY_Y, 40, 120, 3, 150), (0.30, 0.32, 0.34)))
refs.append(("Raspberry Pi 5", box(-29, P.TRAY_Y + 3, 40, 58, P.PI_H, P.PI_L), (0.10, 0.45, 0.20)))
refs.append(("DigiAMP+", box(-29, P.TRAY_Y + 4.6, 40, 58, 12, P.HAT_L), (0.55, 0.10, 0.10)))
refs.append(("Codificador", box(P.KNOB_X - 6, H - T - 14, P.KNOB_Z - 6, 12, 14, 12),
             (0.25, 0.25, 0.28)))

# ------------------------------------------------------------------ documento
doc = App.newDocument("PiConsole6Horizonte")
for nm, shp, col in parts + refs:
    o = doc.addObject("Part::Feature", nm.replace(" ", "").replace("+", "").replace("/", ""))
    o.Label = nm
    o.Shape = shp
    try:
        o.ViewObject.ShapeColor = col
    except Exception:
        pass

doc.recompute()

ref_labels = {r[0] for r in refs}
cabinet = [o for o in doc.Objects if o.Label not in ref_labels]
Part.export(cabinet, os.path.join(OUT, "PiConsole6-Horizonte.step"))
doc.saveAs(os.path.join(OUT, "PiConsole6-Horizonte.FCStd"))

print("\n" + "=" * 68)
print(" MODELO PiConsole 6 - Edicion Horizonte (v3)")
print("=" * 68)
tot = 0.0
for o in cabinet:
    v = o.Shape.Volume / 1e6
    tot += v
    bb = o.Shape.BoundBox
    print(f" {o.Label:22s} V={v:7.3f} L  bbox {bb.XLength:6.1f} x {bb.YLength:6.1f} x {bb.ZLength:6.1f}")
print("-" * 68)
print(f" Volumen total de material: {tot:.2f} L  (~{tot*0.72:.2f} kg MDF)")
print(P.resumen())
