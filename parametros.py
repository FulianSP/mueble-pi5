# -*- coding: utf-8 -*-
"""
Parámetros maestros del reproductor de sobremesa "PiConsole 6".

Todas las cotas en milímetros.
Ejes:  X = ancho (0 en el centro),  Y = alto (0 en la base),  Z = fondo (0 en el frontal).
"""
import math

# --------------------------------------------------------------------------
# MATERIAL
# --------------------------------------------------------------------------
T       = 18.0     # espesor MDF principal
T_BRACE = 12.0     # espesor refuerzo interior

# --------------------------------------------------------------------------
# CAJA
# --------------------------------------------------------------------------
W, H, D = 560.0, 340.0, 210.0
IW, IH, ID = W - 2 * T, H - 2 * T, D - 2 * T      # 524 x 304 x 174

CH_W  = 179.0      # ancho de cada cámara acústica
CTR_W = 130.0      # ancho del compartimento central
assert abs(2 * CH_W + 2 * T + CTR_W - IW) < 1e-9, "reparto horizontal incorrecto"

X_L = -IW / 2 + CH_W / 2        # -172.5  centro cámara izquierda
X_R = +IW / 2 - CH_W / 2        # +172.5  centro cámara derecha

# --------------------------------------------------------------------------
# ALTAVOCES  (medidas de referencia; ajustar a los drivers reales)
# --------------------------------------------------------------------------
WOOF = dict(name="Grave 12 cm", od=122.0, cut=105.0, depth=58.0, y=111.0)
MID  = dict(name="Medio 8 cm",  od=88.0,  cut=72.0,  depth=38.0, y=245.0, dx=-29.5)
TWE  = dict(name="Agudo 5 cm",  od=58.0,  cut=46.0,  depth=28.0, y=245.0, dx=+50.5)

# --------------------------------------------------------------------------
# PANTALLA  Raspberry Pi Touch Display 2
# --------------------------------------------------------------------------
SCR_W, SCR_H, SCR_D = 120.24, 189.32, 14.92
SCR_CY = 170.0
OPEN_W, OPEN_H = 122.0, 190.5          # ventana en el frontal
BEZ_OW, BEZ_OH = 160.0, 230.0          # marco exterior
BEZ_IW, BEZ_IH = 112.0, 180.0          # ventana del marco
BEZ_T = 18.0
SCR_HOLES_X, SCR_HOLES_Y = 168.55, 98.21   # referencia de anclajes del display

# --------------------------------------------------------------------------
# PUERTO BASS-REFLEX
# --------------------------------------------------------------------------
PORT_D = 40.0
PORT_L = 135.0
PORT_Y = 48.0

# --------------------------------------------------------------------------
# ELECTRÓNICA
# --------------------------------------------------------------------------
PI_L, PI_W, PI_H = 85.0, 58.0, 1.6
HAT_L, HAT_W = 65.0, 58.0
STACK_H = 34.0
TRAY_Y = 30.0                 # cara superior de la bandeja del Pi

# Conexiones en la tapa trasera
JACK_X, JACK_Y, JACK_D = 55.0, 40.0, 12.0
SW_X, SW_Y, SW_W, SW_H = 55.0, 65.5, 19.0, 13.0

# --------------------------------------------------------------------------
# VOLÚMENES Y AFINACIÓN
# --------------------------------------------------------------------------
V_CH_GROSS = CH_W * IH * ID / 1e6                     # litros
V_CUP_DIS  = math.pi * (110.0 / 2) ** 2 * 100.0 / 1e6 # tubo PVC Ø110 x 100
V_WOOF     = 0.55
V_BRACE    = 0.25
V_PORT     = math.pi * (PORT_D / 2) ** 2 * PORT_L / 1e6
V_NET      = V_CH_GROSS - V_CUP_DIS - V_WOOF - V_BRACE - V_PORT

FB = 55.0      # Hz objetivo
# Longitud de puerto (una brida), D en cm, Vb en L -> L en cm
PORT_L_CALC = (23562.5 * (PORT_D / 10) ** 2) / (FB ** 2 * V_NET) - 0.732 * (PORT_D / 10)
PORT_L_CALC *= 10.0   # a mm
PORT_L = round(PORT_L_CALC)

# Caja de medios: tubo PVC Ø110
MID_CUP_D, MID_CUP_L = 110.0, 100.0

# --------------------------------------------------------------------------
# TORNILLERÍA / HERRAJES
# --------------------------------------------------------------------------
FOOT_D, FOOT_H = 25.0, 8.0
FOOT_INSET = 40.0
SCREW_BEZEL = 8          # M4 x 30
SCREW_REAR  = 14         # M4 x 25 con insertos roscados


def resumen():
    out = []
    out.append("=" * 58)
    out.append(" PiConsole 6  -  resumen de diseño")
    out.append("=" * 58)
    out.append(f" Exterior .......... {W:.0f} x {H:.0f} x {D:.0f} mm")
    out.append(f" Interior .......... {IW:.0f} x {IH:.0f} x {ID:.0f} mm")
    out.append(f" Cámaras ........... 2 x {CH_W:.0f} mm  |  central {CTR_W:.0f} mm")
    out.append(f" Volumen bruto cámara ... {V_CH_GROSS:.2f} L")
    out.append(f" Volumen neto cámara .... {V_NET:.2f} L")
    out.append(f" Puerto Ø{PORT_D:.0f} x {PORT_L_CALC:.0f} mm  ->  Fb {FB:.0f} Hz")
    out.append(f" Caja de medios ..... PVC Ø{MID_CUP_D:.0f} x {MID_CUP_L:.0f} mm")
    out.append("=" * 58)
    return "\n".join(out)


if __name__ == "__main__":
    print(resumen())
