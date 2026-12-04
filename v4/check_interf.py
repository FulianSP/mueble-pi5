# -*- coding: utf-8 -*-
"""Comprobacion de interferencias de la v4.

Recorre todas las parejas de solidos con volumen y mide la interseccion.
Los contactos de montaje previstos se declaran en CONTACTO y no cuentan
como error; cualquier otro solape mayor de 1 mm3 se marca como interferencia.
"""
import os
import itertools
import FreeCAD as App

HERE = os.path.dirname(os.path.abspath(__file__))
doc = App.openDocument(os.path.join(HERE, "salida", "PiConsole6-Capsula.FCStd"))

# pares que se tocan a proposito (brida del puerto, herrajes del asa)
CONTACTO = {
    ("Banda", "Puerto Izq"), ("Banda", "Puerto Der"),
    ("Base", "Puerto Izq"), ("Base", "Puerto Der"),
    ("Asa", "Herraje asa"), ("Asa", "Herraje asa001"),
}

objs = {o.Label: o for o in doc.Objects
        if hasattr(o, "Shape") and o.Shape.Volume > 0}
names = sorted(objs)
print(f"Solidos: {len(names)}")

inter = 0
contactos = 0
pares = 0
for a, b in itertools.combinations(names, 2):
    sa, sb = objs[a].Shape, objs[b].Shape
    ba, bb = sa.BoundBox, sb.BoundBox
    if (ba.XMax <= bb.XMin + 1e-6 or bb.XMax <= ba.XMin + 1e-6 or
            ba.YMax <= bb.YMin + 1e-6 or bb.YMax <= ba.YMin + 1e-6 or
            ba.ZMax <= bb.ZMin + 1e-6 or bb.ZMax <= ba.ZMin + 1e-6):
        continue
    pares += 1
    try:
        v = sa.common(sb).Volume
    except Exception as e:
        print(f"  ERROR {a} / {b}: {e}")
        continue
    if v <= 1.0:
        continue
    if (a, b) in CONTACTO or (b, a) in CONTACTO:
        contactos += 1
        print(f"  contacto  {a} / {b}: {v:.1f} mm3")
    else:
        inter += 1
        print(f"  INTERFERENCIA {a} / {b}: {v:.1f} mm3")

print(f"Pares con caja comun: {pares} | contactos: {contactos} | interferencias: {inter}")
