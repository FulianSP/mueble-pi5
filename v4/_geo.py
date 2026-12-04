# -*- coding: utf-8 -*-
"""Primitivas robustas para el modelo v4 (sin fillets fragiles)."""
import math
import Part
from FreeCAD import Vector as V


def _rpts(w, h, r, n=24):
    """Puntos de un rectangulo redondeado centrado en (0,0), plano XY."""
    if r <= 0:
        return [V(-w / 2, -h / 2, 0), V(w / 2, -h / 2, 0),
                V(w / 2, h / 2, 0), V(-w / 2, h / 2, 0)]
    r = min(r, w / 2 - 1e-3, h / 2 - 1e-3)
    cs = [(w / 2 - r, h / 2 - r, 0.0),
          (-w / 2 + r, h / 2 - r, 90.0),
          (-w / 2 + r, -h / 2 + r, 180.0),
          (w / 2 - r, -h / 2 + r, 270.0)]
    pts = []
    for cx, cy, a0 in cs:
        for i in range(n + 1):
            a = math.radians(a0 + 90.0 * i / n)
            pts.append(V(cx + r * math.cos(a), cy + r * math.sin(a), 0.0))
    return pts


def prism_xy(w, h, t, r, cx=0.0, cy=0.0, z=0.0):
    """Prisma de seccion redondeada en XY, extruido +Z."""
    pts = _rpts(w, h, r)
    face = Part.Face(Part.makePolygon(pts + [pts[0]]))
    s = face.extrude(V(0, 0, t))
    return s.translate(V(cx, cy, z))


def prism_xz(w, d, t, r, cx=0.0, cz=0.0, y=0.0):
    """Prisma de seccion redondeada en XZ, extruido +Y."""
    pts = [V(p.x, 0.0, p.y) for p in _rpts(w, d, r)]
    face = Part.Face(Part.makePolygon(pts + [pts[0]]))
    s = face.extrude(V(0, t, 0))
    return s.translate(V(cx, y, cz))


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
