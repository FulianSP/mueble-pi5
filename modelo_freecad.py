# -*- coding: utf-8 -*-
"""
Modelo 3D paramétrico de la PiConsole 6.
Ejecutar con:  ~/.local/bin/freecadcmd modelo_freecad.py
Genera: PiConsole6.FCStd, STEP/PiConsole6.step
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import FreeCAD as App
import Part
from FreeCAD import Vector as V
import parametros as P

OUT = os.path.join(HERE, "salida")
os.makedirs(OUT, exist_ok=True)
os.makedirs(os.path.join(OUT, "dxf"), exist_ok=True)

# ---------------------------------------------------------------- helpers
def box(x, y, z, dx, dy, dz):
    return Part.makeBox(dx, dy, dz, V(x, y, z))


def cyl_z(x, y, r, z0, z1):
    return Part.makeCylinder(r, z1 - z0, V(x, y, z0), V(0, 0, 1))


def cyl_y(x, y, r, z, y0, y1):
    return Part.makeCylinder(r, y1 - y0, V(x, y0, z), V(0, 1, 0))


def cut_all(base, tools):
    s = base
    for t in tools:
        s = s.cut(t)
    return s


# ---------------------------------------------------------------- piezas
T, W, H, D = P.T, P.W, P.H, P.D
IW, IH, ID = P.IW, P.IH, P.ID
XL, XR = P.X_L, P.X_R

parts = []          # (nombre, forma, color)
refs = []           # referencias de electrónica

# --- frontal (con todos los mecanizados) --------------------------------
baf = box(-W / 2, 0, 0, W, H, T)
tools = [
    # ventana de pantalla
    box(-P.OPEN_W / 2, P.SCR_CY - P.OPEN_H / 2, -1, P.OPEN_W, P.OPEN_H, T + 2),
]
for sx in (1, -1):
    tools.append(cyl_z(sx * abs(XL), P.WOOF["y"], P.WOOF["cut"] / 2, -1, T + 1))
    tools.append(cyl_z(sx * (XL + P.MID["dx"]), P.MID["y"], P.MID["cut"] / 2, -1, T + 1))
    tools.append(cyl_z(sx * (XL + P.TWE["dx"]), P.TWE["y"], P.TWE["cut"] / 2, -1, T + 1))
# taladros del marco-bisel (M4, insertos roscados ciegos)
for (bx, by) in [(-70, 65), (70, 65), (-70, 275), (70, 275), (0, 65), (0, 275)]:
    tools.append(cyl_z(bx, by, 3.0, -1, 9))
baf = cut_all(baf, tools)
parts.append(("Frontal", baf, (0.82, 0.78, 0.70)))

# --- trasero -------------------------------------------------------------
rea = box(-W / 2, 0, D - T, W, H, T)
tools = [
    cyl_z(XL, P.PORT_Y, P.PORT_D / 2, D - T - 1, D + 1),
    cyl_z(XR, P.PORT_Y, P.PORT_D / 2, D - T - 1, D + 1),
    box(-41, 33, D - T - 1, 82, 18, T + 2),          # boca de puertos Pi
    cyl_z(P.JACK_X, P.JACK_Y, P.JACK_D / 2, D - T - 1, D + 1),   # jack DC
    box(P.SW_X - P.SW_W / 2, P.SW_Y, D - T - 1, P.SW_W, P.SW_H, T + 2),  # interruptor
    cyl_z(0, 285, 19.0, D - T - 1, D + 1),           # ventilador 40 mm
    cyl_z(-16, 269, 2.25, D - T - 1, D + 1),
    cyl_z(16, 269, 2.25, D - T - 1, D + 1),
    cyl_z(-16, 301, 2.25, D - T - 1, D + 1),
    cyl_z(16, 301, 2.25, D - T - 1, D + 1),
]
for yy in (215, 225, 235, 245, 255):
    tools.append(box(-22.5, yy, D - T - 1, 45, 5, T + 2))
for (sx, sy) in [(-230, 331), (-115, 331), (0, 331), (115, 331), (230, 331),
                 (-230, 9), (-115, 9), (0, 9), (115, 9), (230, 9),
                 (-271, 80), (-271, 170), (-271, 260),
                 (271, 80), (271, 170), (271, 260)]:
    tools.append(cyl_z(sx, sy, 2.25, D - T - 1, D + 1))
rea = cut_all(rea, tools)
parts.append(("Trasero", rea, (0.78, 0.74, 0.66)))

# --- laterales -----------------------------------------------------------
for nm, x0 in (("Lateral Izq", -W / 2), ("Lateral Der", W / 2 - T)):
    parts.append((nm, box(x0, 0, T, T, H, D - 2 * T), (0.80, 0.76, 0.68)))

# --- tapa y base ---------------------------------------------------------
parts.append(("Tapa", box(-IW / 2, H - T, T, IW, T, D - 2 * T), (0.80, 0.76, 0.68)))
base = box(-IW / 2, 0, T, IW, T, D - 2 * T)
bt = [box(-22.5, -1, zz, 45, T + 2, 5) for zz in (120, 130, 140, 150, 160)]
base = cut_all(base, bt)
parts.append(("Base", base, (0.80, 0.76, 0.68)))

# --- divisorios ----------------------------------------------------------
for nm, x0 in (("Divisorio Izq", -IW / 2 + P.CH_W), ("Divisorio Der", IW / 2 - P.CH_W - T)):
    dv = box(x0, T, T, T, IH, ID)
    dv = dv.cut(Part.makeCylinder(7, T + 2, V(x0 - 1, 290, 30), V(1, 0, 0)))
    parts.append((nm, dv, (0.86, 0.83, 0.76)))

# --- refuerzos (window brace) -------------------------------------------
for nm, xc in (("Refuerzo Izq", XL), ("Refuerzo Der", XR)):
    br = box(xc - P.CH_W / 2, 174, T, P.CH_W, P.T_BRACE, ID)
    br = br.cut(cyl_y(xc, 173, 60, T + ID / 2, 173, 187))
    parts.append((nm, br, (0.88, 0.85, 0.78)))

# --- cajas de medios (tubo PVC) -----------------------------------------
for nm, xc in (("CajaMedios Izq", XL + P.MID["dx"]), ("CajaMedios Der", XR - P.MID["dx"])):
    cup = cyl_z(xc, P.MID["y"], P.MID_CUP_D / 2, T, T + P.MID_CUP_L)
    cup = cup.cut(cyl_z(xc, P.MID["y"], P.MID_CUP_D / 2 - 3.2, T - 1, T + P.MID_CUP_L - 3))
    parts.append((nm, cup, (0.70, 0.72, 0.75)))

# --- bisel ---------------------------------------------------------------
bez = box(-P.BEZ_OW / 2, P.SCR_CY - P.BEZ_OH / 2, -P.BEZ_T, P.BEZ_OW, P.BEZ_OH, P.BEZ_T)
bez = bez.cut(box(-P.BEZ_IW / 2, P.SCR_CY - P.BEZ_IH / 2, -P.BEZ_T - 1, P.BEZ_IW, P.BEZ_IH, P.BEZ_T + 2))
for (bx, by) in [(-70, 65), (70, 65), (-70, 275), (70, 275), (0, 65), (0, 275)]:
    bez = bez.cut(cyl_z(bx, by, 2.25, -P.BEZ_T - 1, 1))
parts.append(("Bisel", bez, (0.86, 0.82, 0.72)))

# --- referencias de electrónica (no se exportan) ------------------------
refs.append(("Pantalla", box(-P.SCR_W / 2, P.SCR_CY - P.SCR_H / 2, 0, P.SCR_W, P.SCR_H, P.SCR_D), (0.15, 0.15, 0.18)))
pi_y = P.TRAY_Y
refs.append(("RaspberryPi5", box(-P.PI_W / 2, pi_y, D - T - P.PI_L, P.PI_W, P.PI_H, P.PI_L), (0.10, 0.45, 0.20)))
refs.append(("DigiAMP", box(-P.HAT_W / 2, pi_y + 4, D - T - P.HAT_L, P.HAT_W, 12, P.HAT_L), (0.55, 0.10, 0.10)))

# ---------------------------------------------------------------- documento
doc = App.newDocument("PiConsole6")
for nm, shp, col in parts + refs:
    o = doc.addObject("Part::Feature", nm.replace(" ", ""))
    o.Label = nm
    o.Shape = shp
    try:
        o.ViewObject.ShapeColor = col
    except Exception:
        pass

doc.recompute()

cabinet = [o for o in doc.Objects if o.Label not in ("Pantalla", "RaspberryPi5", "DigiAMP")]
Part.export(cabinet, os.path.join(OUT, "PiConsole6.step"))
doc.saveAs(os.path.join(OUT, "PiConsole6.FCStd"))

# ---------------------------------------------------------------- informe
print("\n" + "=" * 62)
print(" MODELO PiConsole 6")
print("=" * 62)
tot = 0.0
for o in cabinet:
    v = o.Shape.Volume / 1e6
    tot += v
    bb = o.Shape.BoundBox
    print(f" {o.Label:16s} V={v:7.3f} L   bbox {bb.XLength:6.1f} x {bb.YLength:6.1f} x {bb.ZLength:6.1f}")
print("-" * 62)
print(f" Volumen total de material: {tot:.2f} L  (~{tot*0.72:.2f} kg MDF 720 kg/m3)")
print(P.resumen())
