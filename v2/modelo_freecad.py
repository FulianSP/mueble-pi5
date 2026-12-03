# -*- coding: utf-8 -*-
"""
PiConsole 6 - Edicion Atelier (v2)
Modelo 3D parametrico. Ejecutar con:
    ~/.local/bin/freecadcmd modelo_freecad.py
Genera:
    salida/PiConsole6-Atelier.FCStd
    salida/PiConsole6-Atelier.step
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

T, W, H = P.T, P.W, P.H
DB, DT, OFF = P.DB, P.DT, P.OFF
HBAF = P.H_BAF


# ------------------------------------------------------------------ helpers
def box(x, y, z, dx, dy, dz):
    return Part.makeBox(dx, dy, dz, V(x, y, z))


def prism_x(profile, x0, width):
    """Extruye un perfil (z, y) a lo largo de X."""
    pts = [V(x0, y, z) for (z, y) in profile]
    wire = Part.makePolygon(pts + [pts[0]])
    face = Part.Face(wire)
    return face.extrude(V(width, 0, 0))


def cut_all(base, tools):
    s = base
    for t in tools:
        s = s.cut(t)
    return s


def on_baffle(shape, n0=0.0):
    """Coloca una pieza definida en coords locales (x, v, n) sobre el frontal.
    v = 0 en el borde inferior; n = 0 en la cara exterior."""
    shape.rotate(V(0, 0, 0), V(1, 0, 0), -math.degrees(P.TILT))
    shape.translate(V(0, 0, DB) + V(0, P.SIN, P.COS) * n0)
    return shape


def lb(x, v, n, w, h, d):
    """Caja local sobre el frontal: esquina (x, v, n), tamaño (w, h, d)."""
    return Part.makeBox(w, h, d, V(x, v, n))


def lc(x, v, n, r, d):
    """Cilindro local sobre el frontal, eje +n."""
    return Part.makeCylinder(r, d, V(x, v, n), V(0, 0, 1))


parts = []      # (nombre, forma, color)
refs = []       # referencias de electronica / altavoces

BLACK  = (0.20, 0.21, 0.22)
BLACK2 = (0.10, 0.10, 0.11)
OAK    = (0.68, 0.48, 0.28)
FABRIC = (0.44, 0.42, 0.37)
BRASS  = (0.74, 0.56, 0.24)
ALU    = (0.66, 0.68, 0.70)
PVC    = (0.74, 0.74, 0.72)

# ------------------------------------------------------------------ laterales
for nm, x0 in (("Lateral Izq", -W / 2), ("Lateral Der", W / 2 - T)):
    parts.append((nm, prism_x(P.SIDE_IN, x0, T), BLACK))

# ------------------------------------------------------------------ trasero
rea = box(-W / 2, 0, 0, W, H, T)
rea = cut_all(rea, [
    box(-P.DOOR_OPEN_W / 2, P.DOOR_OPEN_Y, -1,
        P.DOOR_OPEN_W, P.DOOR_OPEN_H, T + 2),
    Part.makeCylinder(P.PORT_D / 2, T + 2, V(P.X_L, P.PORT_Y, -1), V(0, 0, 1)),
    Part.makeCylinder(P.PORT_D / 2, T + 2, V(P.X_R, P.PORT_Y, -1), V(0, 0, 1)),
    Part.makeCylinder(P.FAN_D / 2, T + 2, V(0, P.FAN_Y, -1), V(0, 0, 1)),
])
# taladros de insertos para la tapa trasera
for sx in (-1, 1):
    for sy in (45, 155, 265):
        rea = rea.cut(Part.makeCylinder(2.25, 14, V(sx * 62, sy, -1), V(0, 0, 1)))
parts.append(("Trasero", rea, BLACK))

# ------------------------------------------------------------------ base
base = prism_x([(T, 0), (P.z_inner(0), 0), (P.z_inner(T), T), (T, T)], -W / 2, W)
for i in range(5):
    base = base.cut(box(-22.5, -1, 100 + 12 * i, 45, T + 2, 5))
parts.append(("Base", base, BLACK))

# ------------------------------------------------------------------ tapa de roble
top = box(-W / 2, H - T, T, W, T, 230 - T)
for i in range(5):
    top = top.cut(box(-22.5, H - T - 1, 30 + 10 * i, 45, T + 2, 5))
top = top.cut(Part.makeCylinder(3.2, T + 4, V(0, H - T - 1, P.KNOB_Y), V(0, 1, 0)))
parts.append(("Tapa", top, OAK))

# ------------------------------------------------------------------ frontal
baf = prism_x([(DB, 0), (P.z_front(HBAF), HBAF),
               (P.z_front(HBAF) - OFF, HBAF), (DB - OFF, 0)], -W / 2, W)
tools = []
# ventana de pantalla
tools.append(on_baffle(lb(-P.OPEN_W / 2, P.v_of_y(P.SCR_CY) - P.OPEN_H / 2,
                          -T - 2, P.OPEN_W, P.OPEN_H, T + 4)))
# altavoces
for sx in (-1, 1):
    for d in (P.WOOF, P.MID, P.TWE):
        v = P.v_of_y(d["y"])
        tools.append(on_baffle(lc(sx * P.X_DRV, v, -T - 2, d["cut"] / 2, T + 4)))
# alojamientos de imanes (bisel + rejilla)
bez_v = [P.v_of_y(y) for y in (65, 275)]
for x in (-75, 0, 75):
    for v in bez_v:
        tools.append(on_baffle(lc(x, v, -1.8, 6.0, 3.0)))
for x in (-248.5, 248.5):
    for v in (40, 160, 280):
        tools.append(on_baffle(lc(x, v, -1.8, 6.0, 3.0)))
for v in (12.5, 307.0):
    tools.append(on_baffle(lc(0, v, -1.8, 6.0, 3.0)))
baf = cut_all(baf, tools)
parts.append(("Frontal", baf, BLACK))

# ------------------------------------------------------------------ divisorios
for nm, x0 in (("Divisorio Izq", P.X_DIV_L), ("Divisorio Der", P.X_DIV_R)):
    parts.append((nm, prism_x(P.SIDE_IN, x0, T), BLACK2))

# ------------------------------------------------------------------ refuerzos
for nm, xc in (("Refuerzo Izq", P.X_L), ("Refuerzo Der", P.X_R)):
    br = box(xc - P.CH_W / 2, 310, T, P.CH_W, 12, 40)
    br = br.cut(Part.makeCylinder(15, 14, V(xc, 309, 38), V(0, 1, 0)))
    parts.append((nm, br, BLACK))

# ------------------------------------------------------------------ puerta trasera
door = box(-P.DOOR_W / 2, 25, -T, P.DOOR_W, P.DOOR_H, T)
door = cut_all(door, [
    Part.makeCylinder(20, T + 2, V(0, P.FAN_Y, -T - 1), V(0, 0, 1)),
    Part.makeCylinder(6, T + 2, V(P.JACK_X, P.JACK_Y, -T - 1), V(0, 0, 1)),
    box(P.SW_X - P.SW_W / 2, P.SW_Y, -T - 1, P.SW_W, P.SW_H, T + 2),
])
for sx in (-1, 1):
    for sy in (45, 155, 265):
        door = door.cut(Part.makeCylinder(2.25, T + 2, V(sx * 62, sy, -T - 1), V(0, 0, 1)))
for (fx, fy) in ((-16, 252), (16, 252), (-16, 284), (16, 284)):
    door = door.cut(Part.makeCylinder(2.25, T + 2, V(fx, fy, -T - 1), V(0, 0, 1)))
parts.append(("Tapa trasera", door, OAK))

# ------------------------------------------------------------------ zocalo
plinth = box(-P.PLINTH_W / 2, -P.PLINTH_H, P.PLINTH_Z, P.PLINTH_W, P.PLINTH_H, P.PLINTH_D)
for i in range(5):
    plinth = plinth.cut(box(-22.5, -P.PLINTH_H - 1, 100 + 12 * i, 45, P.PLINTH_H + 2, 5))
parts.append(("Zocalo", plinth, OAK))

# ------------------------------------------------------------------ bisel
bez = lb(-P.BEZ_OW / 2, P.v_of_y(P.SCR_CY) - P.BEZ_OH / 2, 0,
         P.BEZ_OW, P.BEZ_OH, P.BEZ_T)
bez = cut_all(bez, [
    lb(-P.BEZ_IW / 2, P.v_of_y(P.SCR_CY) - P.BEZ_IH / 2, -1,
       P.BEZ_IW, P.BEZ_IH, P.BEZ_T + 2),
])
for x in (-75, 0, 75):
    for v in bez_v:
        bez = bez.cut(lc(x, v, -0.5, 5.0, 3.5))
bez = on_baffle(bez, 0.5)
parts.append(("Bisel", bez, OAK))

# ------------------------------------------------------------------ rejilla
SL = P.SLOPE
vf = P.v_of_y(P.SCR_CY)
grille = lb(-W / 2, 0, 0, W, SL - 6, P.T)
grille = cut_all(grille, [
    lb(-86, vf - 121, -1, 172, 242, P.T + 2),
    lb(-235, 25, -1, 115, 270, P.T + 2),
    lb(120, 25, -1, 115, 270, P.T + 2),
])
# alojamientos de imanes en los largueros (nunca en las aberturas)
for x in (-248.5, 248.5):
    for v in (40, 160, 280):
        grille = grille.cut(lc(x, v, -0.5, 5.0, 3.5))
for v in (12.5, 307.0):
    grille = grille.cut(lc(0, v, -0.5, 5.0, 3.5))
grille = on_baffle(grille, 0.5)
parts.append(("Rejilla", grille, BLACK2))

# tejido tensado (1 mm)
fabric = lb(-W / 2 + 10, 10, 0, W - 20, SL - 26, 1.0)
fabric = fabric.cut(lb(-86, vf - 121, -1, 172, 242, 3))
fabric = on_baffle(fabric, P.T + 0.5)
parts.append(("Tejido", fabric, FABRIC))

# ------------------------------------------------------------------ patas / mando
for (fx, fz) in ((-P.FOOT_X, P.FOOT_Z), (P.FOOT_X, P.FOOT_Z),
                 (-P.FOOT_X, P.DB - P.FOOT_Z), (P.FOOT_X, P.DB - P.FOOT_Z)):
    parts.append((f"Pata {fx:+.0f}/{fz:.0f}",
                  Part.makeCylinder(P.FOOT_D / 2, P.FOOT_H, V(fx, -P.PLINTH_H - P.FOOT_H, fz), V(0, 1, 0)),
                  BRASS))

parts.append(("Aro mando",
              Part.makeCylinder(P.KNOB_D / 2 + 2, 2, V(0, H, P.KNOB_Y), V(0, 1, 0)), BRASS))
parts.append(("Mando",
              Part.makeCylinder(P.KNOB_D / 2, P.KNOB_H, V(0, H + 2, P.KNOB_Y), V(0, 1, 0)), ALU))

# franja LED bajo el cuerpo (4 tiras finas)
for (x, z, dx, dz) in ((-W / 2 + 12, 10, 2, DB - 20), (W / 2 - 14, 10, 2, DB - 20),
                       (-W / 2 + 14, 10, W - 28, 2), (-W / 2 + 14, DB - 12, W - 28, 2)):
    parts.append(("LED", box(x, -2, z, dx, 2, dz), (1.0, 0.78, 0.45)))

# ------------------------------------------------------------------ referencias
refs.append(("Pantalla", on_baffle(lb(-P.SCR_W / 2, P.v_of_y(P.SCR_CY) - P.SCR_H / 2,
                                      -P.SCR_D, P.SCR_W, P.SCR_H, P.SCR_D), 0.0),
             (0.03, 0.03, 0.04)))

for sx, tag in ((-1, "Izq"), (1, "Der")):
    for d in (P.WOOF, P.MID, P.TWE):
        refs.append((f"{d['name']} {tag}",
                     on_baffle(Part.makeCylinder(d["od"] / 2, d["depth"],
                                                 V(sx * P.X_DRV, P.v_of_y(d["y"]), -d["depth"]),
                                                 V(0, 0, 1)), 0.5),
                     (0.20, 0.20, 0.22)))
    # tubo PVC del medio
    v = P.v_of_y(P.MID["y"])
    tube = Part.makeCylinder(P.MID_CUP_D / 2, P.MID_CUP_L,
                             V(sx * P.X_DRV, v, -T - P.MID_CUP_L), V(0, 0, 1))
    tube = tube.cut(Part.makeCylinder(P.MID_CUP_D / 2 - 3.2, P.MID_CUP_L + 1,
                                      V(sx * P.X_DRV, v, -T - P.MID_CUP_L), V(0, 0, 1)))
    refs.append((f"Kubo medios {tag}", on_baffle(tube, 0.0), PVC))

for xc, tag in ((P.X_L, "Izq"), (P.X_R, "Der")):
    port = Part.makeCylinder(P.PORT_D / 2, P.PORT_TUBE + 5,
                             V(xc, P.PORT_Y, -5), V(0, 0, 1))
    port = port.fuse(Part.makeCylinder(27.5, 5, V(xc, P.PORT_Y, -5), V(0, 0, 1)))
    port = port.cut(Part.makeCylinder(P.PORT_D / 2 - 1.5, P.PORT_TUBE + 6,
                                      V(xc, P.PORT_Y, -5.5), V(0, 0, 1)))
    refs.append((f"Puerto {tag}", port, PVC))

# electronica
refs.append(("Bandeja", box(-60, P.TRAY_Y - 3, 20, 120, 3, 146), (0.30, 0.32, 0.34)))
refs.append(("Raspberry Pi 5", box(-29, P.TRAY_Y, 20, 58, P.PI_H, P.PI_L), (0.10, 0.45, 0.20)))
refs.append(("DigiAMP+", box(-29, P.TRAY_Y + 6, 20, 58, 12, P.HAT_L), (0.55, 0.10, 0.10)))
refs.append(("Codificador", box(-6, H - T - 22, P.KNOB_Y - 6, 12, 22, 12), (0.25, 0.25, 0.28)))

# ------------------------------------------------------------------ documento
doc = App.newDocument("PiConsole6Atelier")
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
Part.export(cabinet, os.path.join(OUT, "PiConsole6-Atelier.step"))
doc.saveAs(os.path.join(OUT, "PiConsole6-Atelier.FCStd"))

# ------------------------------------------------------------------ informe
print("\n" + "=" * 68)
print(" MODELO PiConsole 6 - Edicion Atelier (v2)")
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
