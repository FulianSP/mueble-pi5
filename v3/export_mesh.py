# -*- coding: utf-8 -*-
"""Exporta mallas del FCStd a JSON para los renders de la v3 (freecadcmd)."""
import os, json
import FreeCAD as App

HERE = os.path.dirname(os.path.abspath(__file__))
doc = App.openDocument(os.path.join(HERE, "salida", "PiConsole6-Horizonte.FCStd"))

COL = {
    "Tapa": (0.72, 0.55, 0.33), "Bisel": (0.72, 0.55, 0.33),
    "Zocalo": (0.72, 0.55, 0.33), "Puerta": (0.72, 0.55, 0.33),
    "Tejido": (0.92, 0.88, 0.78), "Rejilla": (0.72, 0.55, 0.33),
    "Pantalla": (0.05, 0.07, 0.09), "Tapa pantalla": (0.10, 0.10, 0.11),
    "Pata": (0.72, 0.55, 0.33), "Regaton": (0.74, 0.56, 0.24),
    "Aro mando": (0.74, 0.56, 0.24),
    "Mando": (0.74, 0.56, 0.24), "LED": (1.0, 0.80, 0.50),
    "Raspberry Pi 5": (0.10, 0.45, 0.20), "DigiAMP+": (0.55, 0.10, 0.10),
    "Puerto": (0.74, 0.74, 0.72), "Kubo medios": (0.74, 0.74, 0.72),
    "Grave 12 cm": (0.16, 0.16, 0.17), "Medio 8 cm": (0.16, 0.16, 0.17),
    "Agudo 5 cm": (0.16, 0.16, 0.17),
}

def color(label):
    for k in sorted(COL, key=len, reverse=True):
        if label.startswith(k):
            return COL[k]
    return (0.52, 0.51, 0.47)

objs = []
for o in doc.Objects:
    if not hasattr(o, "Shape") or o.Shape.Volume <= 0:
        continue
    try:
        verts, facets = o.Shape.tessellate(0.5)
    except Exception:
        continue
    tris = []
    for f in facets:
        if len(f) == 3:
            tris.append([[round(verts[i].x, 3), round(verts[i].y, 3), round(verts[i].z, 3)] for i in f])
        elif len(f) == 4:
            a, b, c, d = [[round(verts[i].x, 3), round(verts[i].y, 3), round(verts[i].z, 3)] for i in f]
            tris.append([a, b, c]); tris.append([a, c, d])
    objs.append({"name": o.Label, "color": color(o.Label), "tris": tris})

with open(os.path.join(HERE, "salida", "mesh.json"), "w", encoding="utf-8") as f:
    json.dump(objs, f)
print("objetos:", len(objs), "triangulos:", sum(len(o["tris"]) for o in objs))
