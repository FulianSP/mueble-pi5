# -*- coding: utf-8 -*-
"""Comprobacion de interferencias de la v3."""
import os, itertools
import FreeCAD as App
HERE = os.path.dirname(os.path.abspath(__file__))
doc = App.openDocument(os.path.join(HERE, "salida", "PiConsole6-Horizonte.FCStd"))
REF = {"Pantalla", "Grave 12 cm Izq", "Grave 12 cm Der", "Medio 8 cm Izq", "Medio 8 cm Der",
       "Agudo 5 cm Izq", "Agudo 5 cm Der", "Kubo medios Izq", "Kubo medios Der",
       "Puerto Izq", "Puerto Der", "Bandeja", "Raspberry Pi 5", "DigiAMP+", "Codificador"}
objs = {o.Label: o for o in doc.Objects if hasattr(o, "Shape") and o.Shape.Volume > 0 and o.Label not in REF}
names = sorted(objs)
print("Piezas:", len(names))
bad = 0; checked = 0
for a, b in itertools.combinations(names, 2):
    sa, sb = objs[a].Shape, objs[b].Shape
    ba, bb = sa.BoundBox, sb.BoundBox
    if (ba.XMax <= bb.XMin + 1e-6 or bb.XMax <= ba.XMin + 1e-6 or
        ba.YMax <= bb.YMin + 1e-6 or bb.YMax <= ba.YMin + 1e-6 or
        ba.ZMax <= bb.ZMin + 1e-6 or bb.ZMax <= ba.ZMin + 1e-6):
        continue
    checked += 1
    try:
        v = sa.common(sb).Volume
    except Exception as e:
        print("  ERROR", a, b, e); continue
    if v > 1.0:
        bad += 1
        print(f"  INTERFERENCIA {a} / {b}: {v:.1f} mm3")
print(f"Pares comprobados: {checked}  |  interferencias: {bad}")
