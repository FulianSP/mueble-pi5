# -*- coding: utf-8 -*-
"""Motor de render z-buffer reutilizable para la v2."""
import os
import json
import numpy as np
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
BG = np.array([0.960, 0.949, 0.925], dtype=np.float32)


def load():
    with open(os.path.join(HERE, "salida", "mesh.json"), encoding="utf-8") as f:
        return json.load(f)


def render(objs, path, az=32.0, el=18.0, offsets=None, size=(1500, 1150),
           zoom=1.0, center=None, shadow=True):
    AZ, EL = np.radians(az), np.radians(el)
    d = np.array([np.cos(EL) * np.sin(AZ), np.sin(EL), np.cos(EL) * np.cos(AZ)])
    d /= np.linalg.norm(d)
    r = np.cross([0.0, 1.0, 0.0], d); r /= np.linalg.norm(r)
    u = np.cross(d, r); u /= np.linalg.norm(u)
    L = np.array([-0.35, 0.85, 0.40]); L /= np.linalg.norm(L)
    F = np.array([0.55, 0.25, 0.55]); F /= np.linalg.norm(F)
    Hv = (L + d) / np.linalg.norm(L + d)

    off = offsets or {}
    tris, cols = [], []
    for o in objs:
        base = np.array(o["color"], float)
        dv = np.array(off.get(o["name"], (0, 0, 0)), float)
        for t in o["tris"]:
            a, b, c = (np.array(p, float) + dv for p in t)
            n = np.cross(b - a, c - a)
            ln = np.linalg.norm(n)
            if ln < 1e-9:
                continue
            n /= ln
            if n @ d <= 0:
                continue
            sh = 0.56 + 0.46 * max(0.0, n @ L) + 0.10 * max(0.0, n @ F) + 0.12 * max(0.0, n @ Hv) ** 6
            tris.append((a, b, c))
            cols.append(np.clip(base * sh, 0, 1))
    if not tris:
        raise RuntimeError("sin geometria visible")

    W0, H0 = size
    SS = 2
    Wp, Hp = W0 * SS, H0 * SS
    scr = np.zeros((len(tris), 3, 3))
    for i, (a, b, c) in enumerate(tris):
        for j, p in enumerate((a, b, c)):
            scr[i, j] = (p @ r, p @ u, p @ d)

    mn = scr[:, :, :2].reshape(-1, 2).min(axis=0)
    mx = scr[:, :, :2].reshape(-1, 2).max(axis=0)
    if center is not None:
        c = np.array([center[0], center[1]])
        half = np.array([mx[0] - mn[0], mx[1] - mn[1]]) / 2 * zoom
        mn, mx = c - half, c + half
    span = (mx - mn).max()
    marg = 0.045 * span
    scale = min((Wp - 2 * marg) / (mx[0] - mn[0]), (Hp - 2 * marg) / (mx[1] - mn[1]))
    px = (scr[:, :, 0] - mn[0]) * scale + (Wp - (mx[0] - mn[0]) * scale) / 2
    py = Hp - ((scr[:, :, 1] - mn[1]) * scale + (Hp - (mx[1] - mn[1]) * scale) / 2)
    pz = scr[:, :, 2]

    zbuf = np.full((Hp, Wp), -1e18, dtype=np.float32)
    cbuf = np.zeros((Hp, Wp, 3), dtype=np.float32)
    cbuf[:] = BG

    for i in range(len(tris)):
        xs, ys, zs = px[i], py[i], pz[i]
        x0, x1 = int(max(0, np.floor(xs.min()))), int(min(Wp - 1, np.ceil(xs.max())))
        y0, y1 = int(max(0, np.floor(ys.min()))), int(min(Hp - 1, np.ceil(ys.max())))
        if x1 < x0 or y1 < y0:
            continue
        X, Y = np.meshgrid(np.arange(x0, x1 + 1) + 0.5, np.arange(y0, y1 + 1) + 0.5)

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
        Z = (e0 / area) * zs[0] + (e1 / area) * zs[1] + (e2 / area) * zs[2]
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

    small = (np.clip(cbuf, 0, 1).reshape(H0, SS, W0, SS, 3).mean(axis=(1, 3)) * 255).astype(np.uint8)
    img = Image.fromarray(small).resize((W0, H0), Image.LANCZOS)

    if shadow:
        alpha = (np.abs(cbuf - BG).sum(axis=2) > 0.02).reshape(H0, SS, W0, SS).mean(axis=(1, 3))
        mask = Image.fromarray((alpha * 255).astype(np.uint8)).resize((W0, H0), Image.LANCZOS)
        blur = mask.filter(ImageFilter.GaussianBlur(26))
        shift = blur.transform((W0, H0), Image.AFFINE, (1, 0, 0, 0, 1, -18))
        img = Image.composite(Image.new("RGB", (W0, H0), (60, 55, 45)), img,
                              shift.point(lambda v: int(v * 0.28)))

    img.save(path)
    return path
