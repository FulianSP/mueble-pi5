# -*- coding: utf-8 -*-
"""Renders de presentacion de la v2: frontal, trasera y despiece."""
import os
import math
import numpy as np
import render_lib as R

HERE = os.path.dirname(os.path.abspath(__file__))
objs = R.load()
OUT = os.path.join(HERE, "salida")

# ---------------------------------------------------------------- principal
R.render(objs, os.path.join(OUT, "preview-atelier.png"), az=32, el=18)

# ---------------------------------------------------------------- trasera
R.render(objs, os.path.join(OUT, "preview-trasera.png"), az=212, el=16)

# ---------------------------------------------------------------- despiece
TILT = math.radians(8.366)
NZ, NY = math.cos(TILT), math.sin(TILT)


def front(n):
    return (0.0, n * NY, n * NZ)


def up(n):
    return (0.0, n, 0.0)


def back(n):
    return (0.0, 0.0, -n)


off = {
    "Tejido": front(120),
    "Rejilla": front(92),
    "Bisel": front(64),
    "Pantalla": front(40),
    "Puerto Izq": back(70),
    "Puerto Der": back(70),
    "Tapa trasera": back(120),
    "Trasero": back(55),
    "Tapa": up(95),
    "Zocalo": up(-110),
    "Pata -200/65": up(-150), "Pata +200/65": up(-150),
    "Pata -200/190": up(-150), "Pata +200/190": up(-150),
    "Lateral Izq": (-70, 0, 0),
    "Lateral Der": (70, 0, 0),
    "Divisorio Izq": (-25, 0, 0),
    "Divisorio Der": (25, 0, 0),
    "Grave 12 cm Izq": front(-55), "Grave 12 cm Der": front(-55),
    "Medio 8 cm Izq": front(-80), "Medio 8 cm Der": front(-80),
    "Agudo 5 cm Izq": front(-40), "Agudo 5 cm Der": front(-40),
    "Kubo medios Izq": back(30), "Kubo medios Der": back(30),
    "Bandeja": up(-25), "Raspberry Pi 5": up(-25), "DigiAMP+": up(-25),
}
R.render(objs, os.path.join(OUT, "preview-despiece.png"), az=38, el=24,
         offsets=off, size=(1600, 1200))
print("renders listos")
