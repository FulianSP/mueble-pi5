# -*- coding: utf-8 -*-
"""
PiConsole 6 - Edicion Atelier (v2)
Parametros maestros. Todas las cotas en milimetros.

Sistema de ejes:
  X = ancho, 0 en el centro.
  Y = alto, 0 en la cara inferior del cuerpo (el plinth va por debajo, en negativo).
  Z = fondo, 0 en la cara trasera; +Z hacia el frontal.

El frontal esta inclinado 8,37 grados: el plano exterior pasa por
  (y=0, z=DB)  y  (y=H, z=DT)
"""
import math

# --------------------------------------------------------------------------
# MATERIAL
# --------------------------------------------------------------------------
T       = 18.0      # MDF / tablero principal
T_BRACE = 12.0      # refuerzos
T_OAK   = 18.0      # tapa de roble
T_PLINTH = 20.0     # zocalo de roble

# --------------------------------------------------------------------------
# CUERPO
# --------------------------------------------------------------------------
W  = 524.0          # ancho exterior
H  = 340.0          # alto exterior (sin zocalo)
DB = 255.0          # fondo en la base
DT = 205.0          # fondo en la parte superior (por la inclinacion)
TILT = math.atan((DB - DT) / H)          # 8,366 grados
COS, SIN = math.cos(TILT), math.sin(TILT)
OFF = T / COS                             # desplazamiento vertical de la cara interior

IW = W - 2 * T                            # 488
IH = H - 2 * T                            # 304 (de y=18 a y=322)
# altura del frontal: llega hasta la cara inferior de la tapa (y = H - T)
H_BAF = H - T                             # 322
SLOPE = math.hypot(H_BAF, DB - DT - T * math.tan(TILT))  # longitud real del frontal

CH_W  = 161.0       # ancho de cada camara acustica
CTR_W = 130.0       # compartimento central
assert abs(2 * CH_W + 2 * T + CTR_W - IW) < 1e-9, "reparto horizontal incorrecto"

X_L = -IW / 2 + CH_W / 2      # -163.5 centro camara izquierda
X_R = +IW / 2 - CH_W / 2      # +163.5
X_DIV_L = -IW / 2 + CH_W      # -83  cara interior del divisorio izquierdo
X_DIV_R = +IW / 2 - CH_W - T  # +65 (cara exterior del divisorio derecho)

# columna de altavoces (ligeramente hacia el exterior de cada camara)
X_DRV = 171.0
X_DRV_L, X_DRV_R = -X_DRV, X_DRV

# --------------------------------------------------------------------------
# PERFIL DEL FRONTAL
# --------------------------------------------------------------------------
def z_front(y):
    """Z de la cara exterior del frontal a la altura y."""
    return DB - (DB - DT) * y / H

def z_inner(y):
    """Z de la cara interior del frontal a la altura y."""
    return z_front(y) - OFF

def v_of_y(y):
    """Coordenada a lo largo del plano del frontal (para DXF)."""
    return y / COS

def y_of_v(v):
    return v * COS

# perfil exterior del lateral (z, y), de la base a la tapa
SIDE_OUT = [(T, T), (z_front(T), T), (z_front(H_BAF), H_BAF), (T, H_BAF)]
# perfil interior (z, y)
SIDE_IN  = [(T, T), (z_inner(T), T), (z_inner(H_BAF), H_BAF), (T, H_BAF)]
# lateral como pieza plana (ancho x alto); el ancho es la profundidad
SIDE_FLAT = [(0, 0), (z_front(T) - T, 0), (z_front(H_BAF) - T, H_BAF - T), (0, H_BAF - T)]

# --------------------------------------------------------------------------
# ALTAVOCES (referencia; medir los reales)
# --------------------------------------------------------------------------
WOOF = dict(name="Grave 12 cm", od=122.0, cut=105.0, depth=58.0, y=85.0)
MID  = dict(name="Medio 8 cm",  od=88.0,  cut=72.0,  depth=38.0, y=200.0)
TWE  = dict(name="Agudo 5 cm",  od=58.0,  cut=46.0,  depth=28.0, y=278.0)

# --------------------------------------------------------------------------
# PANTALLA
# --------------------------------------------------------------------------
SCR_W, SCR_H, SCR_D = 120.24, 189.32, 14.92
SCR_CY = 170.0
OPEN_W, OPEN_H = 122.0, 190.5            # ventana en el frontal (medida en el plano)
BEZ_OW, BEZ_OH = 170.0, 240.0            # marco exterior (en el plano)
BEZ_IW, BEZ_IH = 112.0, 180.0
BEZ_T = 18.0
MAG_D, MAG_T = 10.0, 3.0                 # imanes Ø10 x 3
MAG_X = 248.5                            # eje de los imanes de rejilla

# --------------------------------------------------------------------------
# PUERTO BASS-REFLEX
# --------------------------------------------------------------------------
PORT_D = 40.0
PORT_Y = 48.0
PORT_TUBE = 136.0

# --------------------------------------------------------------------------
# ELECTRONICA
# --------------------------------------------------------------------------
PI_L, PI_W, PI_H = 85.0, 58.0, 1.6
HAT_L, HAT_W = 65.0, 58.0
STACK_H = 34.0
TRAY_Y = 40.0
DOOR_W, DOOR_H = 140.0, 290.0
DOOR_OPEN_W, DOOR_OPEN_H = 110.0, 260.0
DOOR_OPEN_Y = 40.0
FAN_D = 40.0
FAN_Y = 268.0
JACK_X, JACK_Y, JACK_D = 55.0, 85.0, 12.0
SW_X, SW_Y, SW_W, SW_H = 55.0, 110.0, 19.0, 13.0

# --------------------------------------------------------------------------
# ZOCALO / PATA / LED
# --------------------------------------------------------------------------
PLINTH_W, PLINTH_D, PLINTH_H = 496.0, 222.0, 20.0
PLINTH_Z = (DB - PLINTH_D) / 2            # 27.5, centrado en profundidad
FOOT_D, FOOT_H = 30.0, 10.0
FOOT_X, FOOT_Z = 210.0, 72.0
KNOB_D, KNOB_H = 42.0, 18.0
KNOB_Y = 100.0                            # z del eje del mando

# --------------------------------------------------------------------------
# VOLUMENES Y AFINACION
# --------------------------------------------------------------------------
def chamber_area():
    """Area del perfil interior de una camara (mm2), integrando el fondo."""
    y0, y1 = T, H_BAF
    d0 = z_inner(y0) - T
    d1 = z_inner(y1) - T
    return 0.5 * (d0 + d1) * (y1 - y0)

A_CH = chamber_area()
V_CH_GROSS = CH_W * A_CH / 1e6
V_CUP = math.pi * 55.0 ** 2 * 100.0 / 1e6
V_WOOF = 0.55
V_BRACE = 0.25
V_PORT = math.pi * (PORT_D / 2) ** 2 * PORT_TUBE / 1e6
V_NET = V_CH_GROSS - V_CUP - V_WOOF - V_BRACE - V_PORT

FB = 55.0
PORT_L_CALC = (23562.5 * (PORT_D / 10) ** 2) / (FB ** 2 * V_NET) - 0.732 * (PORT_D / 10)
PORT_L_CALC *= 10.0
PORT_L = round(PORT_L_CALC)

MID_CUP_D, MID_CUP_L = 110.0, 100.0
MAG_GRILLE = 8
MAG_BEZEL = 6

# --------------------------------------------------------------------------
# RESUMEN
# --------------------------------------------------------------------------
def resumen():
    out = []
    out.append("=" * 64)
    out.append(" PiConsole 6 - Edicion Atelier (v2)")
    out.append("=" * 64)
    out.append(f" Exterior cuerpo .... {W:.0f} x {H:.0f} x {DB:.0f}/{DT:.0f} mm")
    out.append(f" Inclinacion ........ {math.degrees(TILT):.2f} grados")
    out.append(f" Interior ........... {IW:.0f} x {IH:.0f} mm")
    out.append(f" Camaras ............ 2 x {CH_W:.0f} mm | central {CTR_W:.0f} mm")
    out.append(f" Volumen bruto ...... {V_CH_GROSS:.3f} L")
    out.append(f" Volumen neto ....... {V_NET:.3f} L")
    out.append(f" Puerto ............. Ø{PORT_D:.0f} x {PORT_L:.0f} mm -> Fb {FB:.0f} Hz")
    out.append(f" Caja de medios ..... PVC Ø{MID_CUP_D:.0f} x {MID_CUP_L:.0f} mm")
    out.append(f" Frontal ............ {W:.0f} x {SLOPE:.1f} mm (desarrollo)")
    out.append(f" Zocalo ............. {PLINTH_W:.0f} x {PLINTH_D:.0f} x {PLINTH_H:.0f} mm")
    out.append("=" * 64)
    return "\n".join(out)


if __name__ == "__main__":
    print(resumen())
    print(f" z_front(0)={z_front(0):.2f}  z_front(322)={z_front(322):.2f}")
    print(f" z_inner(18)={z_inner(18):.2f}  z_inner(322)={z_inner(322):.2f}")
    print(f" SLOPE={SLOPE:.2f}  H_BAF={H_BAF}")
