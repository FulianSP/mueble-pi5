# -*- coding: utf-8 -*-
"""
PiConsole 6 - Edicion Horizonte (v3)
Parametros maestros. Todas las cotas en milimetros.

Sistema de ejes:
  X = ancho, 0 en el centro.
  Y = alto, 0 en la cara inferior del cuerpo (zocalo y patas en negativo).
  Z = fondo, 0 en la cara trasera; +Z hacia el frontal.

La v3 es una consola baja y ancha: pantalla de 7" en horizontal en el centro
del frontal, dos camaras acusticas en los extremos y una bahia central.
"""
import math

# --------------------------------------------------------------------------
# MATERIAL
# --------------------------------------------------------------------------
T        = 18.0     # MDF / tablero principal
T_BRACE  = 12.0     # refuerzos
T_TOP    = 18.0     # tapa de roble
T_PLINTH = 20.0     # zocalo de roble
T_GRILLE = 12.0     # panel frontal decorativo
T_FABRIC = 1.0      # tejido tensado

# --------------------------------------------------------------------------
# CUERPO
# --------------------------------------------------------------------------
W  = 820.0          # ancho exterior
H  = 220.0          # alto exterior (sin zocalo)
D  = 240.0          # fondo del cuerpo (sin el panel frontal)
D_FRONT = 253.0     # fondo total: cuerpo + rejilla 12 + tejido 1

IW = W - 2 * T      # 784
IH = H - 2 * T      # 184
ID = D - 2 * T      # 204

CH_W  = 259.0       # ancho interior de cada camara
CTR_W = 230.0       # bahia central
assert abs(2 * CH_W + 2 * T + CTR_W - IW) < 1e-9, "reparto horizontal incorrecto"

X_L = -IW / 2 + CH_W / 2          # -262,5 centro de la camara izquierda
X_R = +IW / 2 - CH_W / 2          # +262,5
X_DIV_L = -IW / 2 + CH_W          # -133 cara interior del divisorio izquierdo
X_DIV_R = +IW / 2 - CH_W - T      # +115 cara exterior del divisorio derecho

# columna de altavoces: grave al extremo, medios y agudos hacia el centro
X_WOOF = 323.0
X_MID  = 196.0
X_WOOF_L, X_WOOF_R = -X_WOOF, X_WOOF
X_MID_L,  X_MID_R  = -X_MID,  X_MID

# --------------------------------------------------------------------------
# ALTAVOCES (referencia; medir los reales)
# --------------------------------------------------------------------------
WOOF = dict(name="Grave 12 cm", od=122.0, cut=105.0, depth=58.0, y=112.0, hole=136.0)
MID  = dict(name="Medio 8 cm",  od=88.0,  cut=72.0,  depth=38.0, y=144.0, hole=96.0)
TWE  = dict(name="Agudo 5 cm",  od=58.0,  cut=46.0,  depth=28.0, y=52.0,  hole=66.0)

# --------------------------------------------------------------------------
# PANTALLA (Touch Display 2 en horizontal)
# --------------------------------------------------------------------------
SCR_W, SCR_H, SCR_D = 192.96, 110.76, 8.6     # modulo completo
ACT_W, ACT_H = 154.94, 86.45                   # area activa
SCR_CY = 110.0
WIN_W, WIN_H = 172.0, 102.0                     # ventana del bisel
BEZ_W, BEZ_H, BEZ_T = 220.0, 140.0, 13.0       # bisel de roble
BEZ_REB_W, BEZ_REB_H, BEZ_REB_D = 196.0, 114.0, 6.0
COVER_W, COVER_H, COVER_T = 200.0, 118.0, 3.0
MAG_D, MAG_T = 10.0, 3.0

# --------------------------------------------------------------------------
# REJILLA / VELO
# --------------------------------------------------------------------------
GR_W, GR_H, GR_T = W, 184.0, T_GRILLE
GR_Y0 = T
GAP_W, GAP_H = 224.0, 144.0                    # hueco central del bisel
FAB_W, FAB_H = 800.0, 164.0
MAG_GRILLE = 8
MAG_BEZEL = 4

# --------------------------------------------------------------------------
# PUERTO BASS-REFLEX
# --------------------------------------------------------------------------
PORT_D = 40.0
PORT_Y = 42.0
PORT_TUBE = 135.0

# --------------------------------------------------------------------------
# ELECTRONICA
# --------------------------------------------------------------------------
PI_L, PI_W, PI_H = 85.0, 58.0, 1.6
HAT_L, HAT_W = 65.0, 58.0
TRAY_Y = 26.0
DOOR_W, DOOR_H = 140.0, 170.0
DOOR_OPEN_W, DOOR_OPEN_H = 110.0, 140.0
DOOR_OPEN_Y = 40.0
FAN_D = 40.0
FAN_Y = 155.0
JACK_X, JACK_Y, JACK_D = 35.0, 65.0, 12.0
SW_X, SW_Y, SW_W, SW_H = 35.0, 105.0, 19.0, 13.0

# --------------------------------------------------------------------------
# ZOCALO / PATAS / MANDO / LED
# --------------------------------------------------------------------------
PLINTH_W, PLINTH_D, PLINTH_H = 784.0, 204.0, 20.0
PLINTH_Z = (D - PLINTH_D) / 2          # 18
FOOT_D, FOOT_H = 40.0, 10.0
LEG_H = 105.0
FOOT_X, FOOT_Z = 340.0, 48.0
KNOB_D, KNOB_H = 42.0, 18.0
KNOB_X, KNOB_Z = 0.0, 200.0

# --------------------------------------------------------------------------
# VOLUMENES Y AFINACION
# --------------------------------------------------------------------------
A_CH = CH_W * IH * ID / 1e6            # litros brutos
V_CH_GROSS = A_CH

MID_CUP_D, MID_CUP_L = 110.0, 100.0
V_CUP = math.pi * (MID_CUP_D / 2) ** 2 * MID_CUP_L / 1e6
V_WOOF = 0.55
V_MID = 0.20
V_TWE = 0.10
V_PORT = math.pi * (PORT_D / 2) ** 2 * PORT_TUBE / 1e6
V_BRACE = CH_W * T_BRACE * 60.0 / 1e6
V_NET = V_CH_GROSS - V_CUP - V_WOOF - V_MID - V_TWE - V_PORT - V_BRACE

FB = 55.0
PORT_L_CALC = (23562.5 * (PORT_D / 10) ** 2) / (FB ** 2 * V_NET) - 0.732 * (PORT_D / 10)
PORT_L_CALC *= 10.0
PORT_L = round(PORT_L_CALC)

# --------------------------------------------------------------------------
# RESUMEN
# --------------------------------------------------------------------------
def resumen():
    out = []
    out.append("=" * 64)
    out.append(" PiConsole 6 - Edicion Horizonte (v3)")
    out.append("=" * 64)
    out.append(f" Exterior cuerpo .... {W:.0f} x {H:.0f} x {D:.0f} mm")
    out.append(f" Fondo con frente ... {D_FRONT:.0f} mm")
    out.append(f" Interior ........... {IW:.0f} x {IH:.0f} x {ID:.0f} mm")
    out.append(f" Camaras ............ 2 x {CH_W:.0f} mm | central {CTR_W:.0f} mm")
    out.append(f" Volumen bruto ...... {V_CH_GROSS:.3f} L")
    out.append(f" Volumen neto ....... {V_NET:.3f} L")
    out.append(f" Puerto ............. Ø{PORT_D:.0f} x {PORT_L:.0f} mm -> Fb {FB:.0f} Hz")
    out.append(f" Caja de medios ..... PVC Ø{MID_CUP_D:.0f} x {MID_CUP_L:.0f} mm")
    out.append(f" Pantalla ........... {SCR_W:.1f} x {SCR_H:.1f} mm (horizontal)")
    out.append(f" Bisel .............. {BEZ_W:.0f} x {BEZ_H:.0f} | ventana {WIN_W:.0f} x {WIN_H:.0f}")
    out.append(f" Patas .............. 4 x D{46:.0f}->D{28:.0f} x {LEG_H:.0f} mm + regaton 15 mm")
    out.append(" Altura total ....... 340 mm (358 mm con el mando)")
    out.append("=" * 64)
    return "\n".join(out)


if __name__ == "__main__":
    print(resumen())
    print(f" X_L={X_L}  X_DIV_L={X_DIV_L}  X_DIV_R={X_DIV_R}")
    print(f" PORT_L_CALC={PORT_L_CALC:.2f}  V_NET={V_NET:.4f}")
