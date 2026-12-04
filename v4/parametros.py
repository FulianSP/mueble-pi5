# -*- coding: utf-8 -*-
"""
PiConsole 6 - Edicion Capsula (v4)
Parametros maestros. Todas las cotas en milimetros.

Ejes:
  X = ancho, 0 en el centro.
  Y = alto, 0 en la cara inferior del cuerpo (patas en negativo).
  Z = fondo, 0 en la cara trasera; +Z hacia el frontal.

Capsula baja: banda de contrachapado curvada en planta (R80), tapa y base
con labio de 2 mm, frente acolchado, pantalla de 7" embutida en la tapa y
asa de cuero en un rebaje trasero.
"""
import math

# --------------------------------------------------------------------------
# MATERIAL
# --------------------------------------------------------------------------
T        = 18.0     # tapa, base, bafle
T_BAND   = 16.0     # banda perimetral: 2 x 8 mm contrachapado flexible
T_GRILLE = 12.0     # marco perforado del frente
T_FABRIC = 14.0     # frente acolchado (fieltro + tejido)
T_BEZEL  = 6.0      # bisel de la pantalla
T_BACK   = 3.0      # trasera del modulo de pantalla

R_OUT    = 80.0     # radio de planta del cuerpo
R_IN     = 64.0     # radio interior de la banda
R_PANEL  = 60.0     # radio de bafle, rejilla y frente
R_RING   = 82.0     # radio de tapa y base

# --------------------------------------------------------------------------
# CUERPO
# --------------------------------------------------------------------------
W  = 540.0          # ancho exterior
H  = 262.0          # alto exterior del cuerpo
D  = 236.0          # fondo exterior del cuerpo
D_FRONT = 255.0     # fondo total con el frente acolchado (236 + 14 + 5)

IW = W - 2 * T_BAND     # 508
IH = H - 2 * T          # 226
ID = D - 2 * T_BAND     # 204
ID_AIR = ID - T         # 186, fondo de aire hasta el bafle

W_RING, D_RING = W + 4, D + 4
BAND_H = H - 2 * T      # 226

# posiciones en Z
Z_BAND   = 0.0
Z_BAF    = D - T_BAND - T      # 202
Z_GRILLE = D - T_BAND          # 220
Z_FABRIC = D                   # 236
Z_PORT0  = T_BAND              # 16

# --------------------------------------------------------------------------
# ALTAVOCES (referencia; medir los reales antes de cortar)
# --------------------------------------------------------------------------
WOOF = dict(name="Grave 12 cm", od=122.0, cut=105.0, hole=124.0, depth=58.0, y=81.0)
MID  = dict(name="Medio 8 cm",  od=88.0,  cut=72.0,  hole=90.0,  depth=38.0, y=186.0)
TWE  = dict(name="Agudo 5 cm",  od=58.0,  cut=46.0,  hole=60.0,  depth=28.0, y=186.0)

X_WOOF = 130.0
X_MID  = 85.0
MID_CUP_X = 70.0      # cubeta desplazada hacia dentro para librar el tweeter
X_TWE  = 160.0

# caja sellada del medio: tubo de PVC (longitud resuelta mas abajo)
MID_CUP_D = 115.0

# --------------------------------------------------------------------------
# PANTALLA (Touch Display 2 en horizontal, embutida en la tapa)
# --------------------------------------------------------------------------
SCR_W, SCR_H, SCR_D = 192.96, 110.76, 8.6
ACT_W, ACT_H = 154.94, 86.45
SCR_CX, SCR_CZ = 0.0, 125.0

POCKET_W, POCKET_H, POCKET_D = 250.0, 170.0, 12.0
POCKET_R = 24.0
POCKET_Z = SCR_CZ - POCKET_H / 2          # 40
BEZ_W, BEZ_H, BEZ_T = 244.0, 164.0, T_BEZEL
WIN_W, WIN_H, WIN_R = 166.0, 98.0, 20.0
BEZ_R = 36.0

# --------------------------------------------------------------------------
# FRENTE TEXTIL Y REJILLA
# --------------------------------------------------------------------------
GR_W, GR_H = 500.0, 210.0
OPEN_W, OPEN_H, OPEN_R = 500.0, 210.0, 64.0

# --------------------------------------------------------------------------
# PUERTO BASS-REFLEX
# --------------------------------------------------------------------------
PORT_D = 40.0
PORT_X = 210.0
PORT_Y = 42.0

# --------------------------------------------------------------------------
# BAHIA DE ELECTRONICA (abajo-atras, acceso por puerta trasera)
# --------------------------------------------------------------------------
BAY_W, BAY_H, BAY_D = 220.0, 64.0, 95.0
BAY_Y = T                              # 18
BAY_Z = T_BAND                         # 16
BAY_WALL = 18.0
BAY_OUT_W = BAY_W + 2 * BAY_WALL       # 256
BAY_OUT_H = BAY_H + BAY_WALL           # 82
BAY_OUT_D = BAY_D + BAY_WALL           # 113
BAY_OUT_Y = BAY_Y                      # 18

DOOR_W, DOOR_H, DOOR_T = 200.0, 64.0, 14.0
DOOR_R = 12.0
FAN_D = 38.0
JACK_D = 24.0

PI_L, PI_W, PI_H = 85.0, 58.0, 1.6
HAT_L, HAT_W, HAT_H = 65.0, 58.0, 12.0

# --------------------------------------------------------------------------
# DIVISORIO (en L: delante y encima de la bahia)
# --------------------------------------------------------------------------
X_DIV = 9.0
Z_DIV = BAY_Z + BAY_OUT_D              # 129
DIV_A_Z0, DIV_A_Z1 = Z_DIV, Z_BAF      # 129..202
DIV_B_Y0 = BAY_OUT_Y + BAY_OUT_H       # 100
DIV_B_Z0, DIV_B_Z1 = BAY_Z, Z_DIV      # 16..129

# --------------------------------------------------------------------------
# ASA, MANDO, PATAS
# --------------------------------------------------------------------------
HANDLE_W, HANDLE_D, HANDLE_REC = 110.0, 36.0, 8.0
HANDLE_Z = 16.0
STRAP_R, STRAP_MINOR, STRAP_RISE = 16.0, 3.0, 10.0

KNOB_D, KNOB_H = 36.0, 10.0
KNOB_X, KNOB_Z = 200.0, 150.0

FOOT_D, FOOT_H = 32.0, 3.0
FOOT_X, FOOT_Z = 220.0, 40.0

LED_Z = 228.0

# --------------------------------------------------------------------------
# VOLUMENES Y AFINACION
# --------------------------------------------------------------------------
A_IN = IW * ID_AIR - (4 - math.pi) * R_IN ** 2
V_TOTAL = A_IN * IH / 1e6

V_BAY_MAT = (BAY_OUT_W * BAY_OUT_H * BAY_OUT_D
             - BAY_W * BAY_H * BAY_D) / 1e6
V_DIV = ((2 * X_DIV) * (H - 2 * T) * (DIV_A_Z1 - DIV_A_Z0)
         + (2 * X_DIV) * (H - T - DIV_B_Y0) * (DIV_B_Z1 - DIV_B_Z0)) / 1e6
V_BRACE = 0.15

V_CH_GROSS = (V_TOTAL - V_BAY_MAT - V_DIV - V_BRACE) / 2

V_PORT_TUBE = 136.0
V_WOOF = 0.55
V_TWE = 0.10
V_WIRE = 0.10
V_NET_TARGET = 7.55
FB = 55.0

# resolver la longitud de la caja del medio para clavar el volumen neto
def _solver():
    l_cup = 90.0
    for _ in range(12):
        v_cup = math.pi * (MID_CUP_D / 2) ** 2 * l_cup / 1e6
        v_port = math.pi * (PORT_D / 2) ** 2 * V_PORT_TUBE / 1e6
        v_net = V_CH_GROSS - (v_cup + V_WOOF + V_TWE + v_port + V_WIRE)
        if abs(v_net - V_NET_TARGET) < 1e-5:
            break
        l_cup += (v_net - V_NET_TARGET) * 1e6 / (math.pi * (MID_CUP_D / 2) ** 2)
    return l_cup

MID_CUP_L = round(_solver(), 1)
V_CUP = math.pi * (MID_CUP_D / 2) ** 2 * MID_CUP_L / 1e6
V_PORT = math.pi * (PORT_D / 2) ** 2 * V_PORT_TUBE / 1e6
V_DRIVER = V_CUP + V_WOOF + V_TWE + V_PORT + V_WIRE
V_NET = V_CH_GROSS - V_DRIVER

# puerto para Fb 55 Hz con el volumen neto real
PORT_L_CALC = (23562.5 * (PORT_D / 10) ** 2) / (FB ** 2 * V_NET) - 0.732 * (PORT_D / 10)
PORT_L_CALC *= 10.0
PORT_L = round(PORT_L_CALC)

# --------------------------------------------------------------------------
# RESUMEN
# --------------------------------------------------------------------------
def resumen():
    out = []
    out.append("=" * 64)
    out.append(" PiConsole 6 - Edicion Capsula (v4)")
    out.append("=" * 64)
    out.append(f" Exterior cuerpo .... {W:.0f} x {H:.0f} x {D:.0f} mm")
    out.append(f" Fondo con frente ... {D_FRONT:.0f} mm")
    out.append(f" Interior aire ...... {IW:.0f} x {IH:.0f} x {ID_AIR:.0f} mm")
    out.append(f" Volumen bruto ...... {V_CH_GROSS:.3f} L por camara")
    out.append(f" Volumen neto ....... {V_NET:.3f} L por camara")
    out.append(f" Puerto ............. Ø{PORT_D:.0f} x {PORT_L:.0f} mm -> Fb {FB:.0f} Hz")
    out.append(f" Caja de medios ..... PVC Ø{MID_CUP_D:.0f} x {MID_CUP_L:.1f} mm")
    out.append(f" Pantalla ........... {SCR_W:.1f} x {SCR_H:.1f} mm, embutida")
    out.append(f" Bisel .............. {BEZ_W:.0f} x {BEZ_H:.0f} | ventana {WIN_W:.0f} x {WIN_H:.0f}")
    out.append(f" Patas .............. 4 x Ø{FOOT_D:.0f} x {FOOT_H:.0f} mm")
    out.append(f" Altura total ....... {H + 16:.0f} mm (con asa)")
    out.append(f" Envolvente ......... {W:.0f} x {H + 16:.0f} x {D_FRONT:.0f} mm")
    out.append("=" * 64)
    return "\n".join(out)


if __name__ == "__main__":
    print(resumen())
    print(f" A_IN={A_IN:.0f} mm2  V_TOTAL={V_TOTAL:.3f} L")
    print(f" V_BAY_MAT={V_BAY_MAT:.3f}  V_DIV={V_DIV:.3f}  V_CH_GROSS={V_CH_GROSS:.3f}")
    print(f" V_DRIVER={V_DRIVER:.3f}  V_NET={V_NET:.4f}  PORT_L={PORT_L_CALC:.2f}")
