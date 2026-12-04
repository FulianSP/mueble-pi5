# -*- coding: utf-8 -*-
"""Renders de presentacion de la v4: principal, trasera y despiece."""
import os
import numpy as np
import render_lib as R

HERE = os.path.dirname(os.path.abspath(__file__))
objs = R.load()
OUT = os.path.join(HERE, "salida")

# ---------------------------------------------------------------- principal
R.render(objs, os.path.join(OUT, "preview-capsula.png"), az=30, el=15,
         size=(1600, 1000))

# ---------------------------------------------------------------- trasera
R.render(objs, os.path.join(OUT, "preview-capsula-trasera.png"), az=210, el=14,
         size=(1600, 1000))

# ---------------------------------------------------------------- despiece
HIDE = {"Tejido", "Rejilla", "Bisel", "Pantalla", "Tapa", "Asa",
        "Mando", "Aro mando"}
corte = [o for o in objs if o["name"] not in HIDE]
R.render(corte, os.path.join(OUT, "preview-capsula-despiece.png"), az=-30, el=17,
         size=(1600, 1150))
print("renders listos")
