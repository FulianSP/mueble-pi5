# -*- coding: utf-8 -*-
"""Render isometrico de la v2 con z-buffer (sin artefactos de pintor)."""
import os
import json
import numpy as np
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "salida", "mesh.json"), encoding="utf-8") as f:
    objs = json.load(f)

# ---------------------------------------------------------------- camara
AZ, EL = np.radians(32.0), np.radians(18.0)
d = np.array([np.cos(EL) * np.sin(AZ), np.sin(EL), np.cos(EL) * np.cos(AZ)])
d /= np.linalg.norm(d)
r = np.cross([0.0, 1.0, 0.0], d); r /= np.linalg.norm(r)
u = np.cross(d, r); u /= np.linalg.norm(u)
L = np.array([-0.35, 0.85, 0.40]); L /= np.linalg.norm(L)
H = (L + d) / np.linalg.norm(L + d)

# ---------------------------------------------------------------- geometria
tris, cols = [], []
for o in objs:
    base = np.array(o["color"], float)
    for t in o["tris"]:
        a, b, c = (np.array(p, float) for p in t)
        n = np.cross(b - a, c - a)
        ln = np.linalg.norm(n)
        if ln < 1e-9:
            continue
        n /= ln
        if n @ d <= 0:                       # cara trasera
            continue
        sh = 0.46 + 0.52 * max(0.0, n @ L) + 0.14 * max(0.0, n @ H) ** 6
        col = np.clip(base * sh, 0, 1)
        tris.append((a, b, c, n))
        cols.append(col)

P = np.array([[p[0] @ r, p[0] @ u, p[0] @ d] for p in tris])  # placeholder
scr = np.zeros((len(tris), 3, 3))
for i, (a, b, c, n) in enumerate(tris):
    for j, p in enumerate((a, b, c)):
        scr[i, j] = (p @ r, p @ u, p @ d)

# ---------------------------------------------------------------- lienzo
SS = 2
Wp, Hp = 1500 * SS, 1150 * SS
mn = scr[:, :, :2].reshape(-1, 2).min(axis=0)
mx = scr[:, :, :2].reshape(-1, 2).max(axis=0)
span = (mx - mn).max()
marg = 0.05 * span
scale = min((Wp - 2 * marg) / (mx[0] - mn[0]), (Hp - 2 * marg) / (mx[1] - mn[1]))

px = (scr[:, :, 0] - mn[0]) * scale + (Wp - (mx[0] - mn[0]) * scale) / 2
py = Hp - ((scr[:, :, 1] - mn[1]) * scale + (Hp - (mx[1] - mn[1]) * scale) / 2)
pz = scr[:, :, 2]

zbuf = np.full((Hp, Wp), -1e18, dtype=np.float32)
cbuf = np.zeros((Hp, Wp, 3), dtype=np.float32)
BG = np.array([0.960, 0.949, 0.925], dtype=np.float32)
cbuf[:] = BG

for i in range(len(tris)):
    xs, ys, zs = px[i], py[i], pz[i]
    x0, x1 = int(max(0, np.floor(xs.min()))), int(min(Wp - 1, np.ceil(xs.max())))
    y0, y1 = int(max(0, np.floor(ys.min()))), int(min(Hp - 1, np.ceil(ys.max())))
    if x1 < x0 or y1 < y0:
        continue
    xv = np.arange(x0, x1 + 1) + 0.5
    yv = np.arange(y0, y1 + 1) + 0.5
    X, Y = np.meshgrid(xv, yv)

    def edge(ax, ay, bx, by):
        return (bx - ax) * (Y - ay) - (by - ay) * (X - ax)

    e0 = edge(xs[1], ys[1], xs[2], ys[2])
    e1 = edge(xs[2], ys[2], xs[0], ys[0])
    e2 = edge(xs[0], ys[0], xs[1], ys[1])
    area = e0 + e1 + e2
    if abs(area).max() < 1e-9:
        continue
    inside = ((e0 >= 0) & (e1 >= 0) & (e2 >= 0)) | ((e0 <= 0) & (e1 <= 0) & (e2 <= 0))
    if not inside.any():
        continue
    w0 = e0 / area
    w1 = e1 / area
    w2 = e2 / area
    Z = w0 * zs[0] + w1 * zs[1] + w2 * zs[2]
    zi = Z[inside]
    yi, xi = np.nonzero(inside)
    yi = yi + y0
    xi = xi + x0
    m = zi > zbuf[yi, xi]
    if not m.any():
        continue
    yi, xi, zi = yi[m], xi[m], zi[m]
    zbuf[yi, xi] = zi
    cbuf[yi, xi] = cols[i]

img = Image.fromarray((np.clip(cbuf, 0, 1).reshape(Hp // SS, SS, Wp // SS, SS, 3).mean(axis=(1, 3)) * 255).astype(np.uint8))
img = img.resize((1500, 1150), Image.LANCZOS)

# sombra suave bajo el mueble
alpha = (np.abs(cbuf - BG).sum(axis=2) > 0.02).reshape(Hp // SS, SS, Wp // SS, SS).mean(axis=(1, 3))
mask = Image.fromarray((alpha * 255).astype(np.uint8)).resize((1500, 1150), Image.LANCZOS)
blur = mask.filter(ImageFilter.GaussianBlur(26))
sh = Image.new("RGB", (1500, 1150), (0, 0, 0))
shadow = Image.composite(sh, img, blur.point(lambda v: int(v * 0.35)))
out = Image.blend(img, shadow, 0.0)  # placeholder, sombra ya compuesta

# composicion final: sombra proyectada desplazada
shift = blur.transform((1500, 1150), Image.AFFINE, (1, 0, 0, 0, 1, -18))
img = Image.composite(Image.new("RGB", (1500, 1150), (60, 55, 45)),
                      img, shift.point(lambda v: int(v * 0.28)))

path = os.path.join(HERE, "salida", "preview-atelier.png")
img.save(path)
print("render:", path, "| triangulos:", len(tris))
