# PiConsole 6 — Edición Atelier (v2)

Segunda versión del mueble/reproductor: la misma electrónica y el mismo compromiso acústico que la v1, pero con una geometría y un lenguaje distintos. Ya no es un prisma recto: es una **consola inclinada** con el frente cubierto por un **velo textil enmarcado**, un **zócalo flotante con luz cálida** y un **bisel de pantalla en roble**.

Todas las cotas están en **milímetros**.

![Vista de la v2](salida/preview-atelier.png)

---

## 1. La idea

La v1 resolvía el problema con un prisma recto: limpio, fácil de cortar, con el frontal plano. La v2 parte de tres decisiones que cambian el objeto, no solo su acabado:

1. **El frontal se inclina 8,37°.** Los altavoces suben y se orientan ligeramente hacia el oyente; las paredes interiores dejan de ser paralelas, lo que rompe las resonancias estacionarias del fondo de la cámara. El frente es un panel plano montado sobre el canto inclinado: se mecaniza igual que en la v1, pero la caja se lee como una consola baja.
2. **El frente es un velo, no una rejilla.** Un marco de MDF con dos aberturas para los altavoces se cubre con una piel tensada y se sujeta por imanes. Hay tres pieles intercambiables (textil, listones de roble y chapa perforada) y se cambian sin herramientas.
3. **El mueble flota.** Un zócalo de roble retranqueado 14 mm separa el cuerpo del suelo y esconde una tira LED de 2700 K. Las patas son de latón. La sombra y la línea de luz sustituyen a los pies vistos.

Referencias de lenguaje, no de forma: Braun SK4/audio 308, B&O Beosound A9 y Beovision Contour, Devialet Phantom, Teenage Engineering OB-4, Nothing, JBL L100, Sony LSPX-S2, Apple iMac G4 y Marshall. De ellos se toman principios —la retícula, el contraste de materiales, el frente textil, la luz indirecta— sin copiar ninguna silueta.

---

## 2. Diferencias con la v1

| | v1 · Prisma | v2 · Atelier |
|---|---|---|
| Cuerpo | 560 × 340 × 210 mm, frontal recto | **524 × 340 × 255/205 mm**, frontal inclinado 8,37° |
| Volumen neto | 7,55 L por cámara | **7,56 L por cámara** (misma afinación) |
| Frente | Rejilla fija y bisel atornillado | **Velo textil magnético** + bisel enrasado |
| Pieles | Una | **Tres intercambiables** |
| Base | Patas vistas | **Zócalo flotante con LED + patas de latón** |
| Control | — | **Mando de volumen en la tapa** |
| Trasera | Tapa atornillada | **Puerta de servicio en roble** con jack, interruptor y ventilador |
| Materiales | MDF negro | MDF negro + **roble, latón y textil** |
| Peso | 10,2 kg vacío | ≈ 14 kg montado |

La v1 sigue disponible en la raíz del repositorio y no se ha modificado.

---

## 3. Ficha técnica

| Dato | Valor |
|---|---|
| Dimensiones del cuerpo | **524 × 340 × 255 (base) / 205 (tapa) mm** |
| Altura total | **370 mm** (cuerpo 340 + zócalo 20 + patas 10) |
| Inclinación del frontal | **8,37°** |
| Cámaras acústicas | 2 × **161 mm** de ancho; central de **130 mm** |
| Volumen bruto / neto | 9,486 L / **7,564 L** por cámara |
| Bass-reflex | 1 puerto **Ø40 × 135 mm** por cámara, **Fb 55 Hz** |
| Vías | 3 por canal: grave 12 cm · medio 8 cm · agudo 5 cm |
| Cámara de medios | Tubo de PVC **Ø110 × 100 mm** cerrado (0,95 L) |
| Amplificación | DigiAMP+ 2 × 35 W |
| Procesado | Raspberry Pi 5 8 GB + CamillaDSP |
| Pantalla | Touch Display 2 de 7" en vertical |
| Materiales | MDF 18 lacado negro mate · roble 18/20 · latón · acero 1,5 |
| Peso estimado | ≈ 14 kg montado |

Ejes del modelo: **X** = ancho (0 en el centro), **Y** = alto (0 en la base del cuerpo, el zócalo va en negativo), **Z** = fondo (0 en la cara trasera, crece hacia el frontal).

---

## 4. Contenido del paquete

```
salida/PiConsole6-Atelier-planos.pdf   8 hojas A3 (portada, alzado/perfil, planta, secciones,
                                       despiece, frontal magnético, zócalo/conexionado, pieles/montaje)
salida/PiConsole6-Atelier.step         Ensamblaje 3D en STEP
salida/PiConsole6-Atelier.FCStd        Modelo paramétrico de FreeCAD
salida/preview-atelier.png             Render frontal
salida/preview-trasera.png             Render trasero
salida/preview-despiece.png            Render de despiece
salida/dxf/                            16 DXF R12 listos para corte
LEEME.md                               Este documento
```

Scripts:

- `parametros.py` — parámetros maestros, geometría inclinada y cálculos acústicos.
- `modelo_freecad.py` — genera el modelo 3D y exporta STEP/FCStd.
- `planos.py` — genera el PDF de 8 hojas con matplotlib.
- `dxfgen.py` — genera los 16 DXF por pieza y la hoja de contacto.
- `render_lib.py`, `render_views.py`, `render_iso.py` — renders.
- `check_interf.py` — comprobación de interferencias (0 en la versión actual).

Los DXF usan capas separadas: `CORTE`, `TALADRO`, `POCKET` y `GRABADO`.

---

## 5. Lista de corte

| Cód. | Pieza | Cant. | Material | Medidas | Mecanizados |
|---|---|---:|---|---|---|
| L01/L02 | Lateral | 2 | MDF 18 | 216,4 / 189,7 × 304 | Canto inclinado |
| D01/D02 | Divisorio | 2 | MDF 18 | 216,4 / 189,7 × 304 | Canto inclinado |
| B01 | Base | 1 | MDF 18 | 524 × 219 | — |
| T01 | Tapa | 1 | Roble 18 | 524 × 212 | Ranuras de ventilación |
| F01 | Frontal | 1 | MDF 18 | 524 × 325,5 | Ventana 122 × 190,5; 12 alojamientos de imán; 6 taladros M4 |
| R01 | Trasero | 1 | MDF 18 | 524 × 340 | Puerta 110 × 260; 2 × Ø40; ventilación |
| M01 | Puerta | 1 | Roble 18 | 140 × 290 | Jack, interruptor, rejilla de ventilador, 6 tornillos |
| G01 | Rejilla | 1 | MDF 18 | 524 × 319,5 | 2 aberturas 115 × 270; 8 imanes |
| G02 | Piel listones | 1 | Roble 18 | 524 × 319,5 | 11 listones de 26 mm |
| G03 | Piel perforada | 1 | Acero 1,5 | 524 × 319,5 | Ø3 cada 12 mm |
| Z01 | Bisel | 1 | Roble 18 | 170 × 240 | Ventana 112 × 180; 6 imanes |
| P01 | Zócalo | 1 | Roble 20 | 496 × 222 | Canal de LED perimetral |
| R02/R03 | Refuerzo | 2 | MDF 12 | 161 × 40 | — |

No incluidos en la lista de corte:

- 4 patas de latón Ø30 × 10 mm (torneadas).
- 6 imanes Ø10 × 3 en el bisel y 8 en la rejilla, con sus parejas alojadas en el frontal (28 en total).
- Tubos de PVC Ø40 × 135 (puertos) y Ø110 × 100 (medios).
- Tela acústica, junta de 2 mm, tira LED de 2700 K, mando encoder y fuente.

Todo cabe en **2 tableros de MDF de 2440 × 1220** y **1 tablero de roble de 2440 × 610** (más un recorte para el zócalo).

---

## 6. Antes de cortar: medir los altavoces

Los diámetros siguen siendo **valores de referencia**. Antes de mecanizar el frontal, mide cada altavoz:

1. Ø exterior de la pestaña.
2. Ø del agujero de corte.
3. Profundidad total (imán incluido).
4. Separación de los taladros de fijación.

Valores usados:

| Vía | Ø exterior | Ø corte | Profundidad | Centro (X; Y) |
|---|---:|---:|---:|---|
| Grave 12 cm | 122 | 105 | 58 | (∓171; 85) |
| Medio 8 cm | 88 | 72 | 38 | (∓171; 200) |
| Agudo 5 cm | 58 | 46 | 28 | (∓171; 278) |

Si cambian, edita `WOOF`, `MID` y `TWE` en `parametros.py` y vuelve a generar el modelo, los DXF y los planos. Los tres parámetros que más afectan son `cut`, `od` y `depth`.

> **Caras de mecanizado:** F01 con la cara exterior hacia arriba (el canto inclinado se mecaniza después); L01/L02 y D01/D02 con la cara interior hacia arriba.

---

## 7. Montaje paso a paso

1. **Cortar y mecanizar.** Según los DXF. Etiquetar cada pieza y comprobar que los alojamientos de imanes entran a presión suave.
2. **Armar la caja.** Base + laterales + divisores + trasero. Cola y tornillos; comprobar escuadra y diagonales. Sellar las juntas interiores con silicona neutra.
3. **Pegar el frontal.** Sobre el canto inclinado de laterales y divisores. Atornillar desde dentro y sellar todo el perímetro: las cámaras solo deben comunicar por el puerto.
4. **Montar puertos y tubos.** Pegar los tubos Ø40 × 135 desde el interior (la brida tapa el canto del MDF) y los tubos Ø110 × 100 de los medios por detrás de sus altavoces, con el extremo posterior cerrado.
5. **Electrónica.** Bandeja en la bahía central a 40 mm de la base: Pi 5, DigiAMP+, pantalla y cableado. Probar antes de cerrar.
6. **Tapa y zócalo.** Tapa de roble aceitada, zócalo con su canal de LED, patas de latón y mando. Alinear la visera de 22 mm sobre el frontal.
7. **Imanes y piel.** Pegar los imanes con epoxi, comprobar la polaridad con un imán testigo y dejar curar 24 h. Tensar la piel sobre G01 y ajustar el bisel.
8. **Ajuste final.** Nivelar las patas, comprobar Fb y respuesta, y fijar la puerta con su junta de 2 mm.

### Detalles críticos

- **Estanqueidad:** las cámaras deben ser estancas salvo por el puerto. La silicona neutra en todas las juntas es lo que hace que los 7,56 L sean reales.
- **Tubo del medio:** el altavoz de 8 cm queda dentro del tubo; el tubo forma una cámara sellada de 0,95 L. No lo rellenes de espuma.
- **Frontal:** la ventana de paso es de 122 × 190,5 mm; la pantalla mide 120,24 × 189,32 mm. El bisel (ventana 112 × 180) la sujeta por el borde y la espuma trasera evita que retroceda.
- **Inclinación:** el frontal se corta plano (325,5 mm de desarrollo) y se pega sobre el canto inclinado. No intentes inclinar el panel: la inclinación está en el canto de laterales y divisores.
- **Puerto:** queda a 48 mm de la base, en la trasera. Deja al menos 100 mm de aire libre hasta la pared.

---

## 8. El frente magnético

El frente es un sándwich desmontable de **18 + 18 + 1 mm**:

- **F01 (MDF 18):** el frontal estructural, con la ventana de la pantalla y los alojamientos de los altavoces.
- **G01 (MDF 18):** el marco de la rejilla, con dos aberturas de 115 × 270 mm y 8 imanes.
- **Piel (1 mm):** textil acústico tensado, o listones de roble, o chapa perforada.

El **bisel Z01** (roble 18, 170 × 240, ventana 112 × 180) ocupa el hueco central del marco, enrasado con la rejilla, y se sujeta con 6 imanes. La pantalla queda detrás, apoyada en espuma de 10 mm.

Las tres pieles comparten el mismo marco: se retiran tirando de un tirador de tela y se cambian sin herramientas.

---

## 9. Zócalo, mando y puerta

- **Zócalo P01:** roble 20 mm, 496 × 222, retranqueado 14 mm por cada lado y centrado en profundidad. Lleva un canal perimetral de 6 × 4 mm para la tira LED de 2700 K y un pasacables Ø12.
- **Patas:** 4 cilindros de latón Ø30 × 10 mm en (±210; 72 y 150).
- **Mando:** encoder con pulsador de Ø42 × 18 mm, aluminio con aro de latón, centrado en la tapa a 100 mm del borde trasero. Se conecta a GPIO.
- **Puerta M01:** roble 18, 140 × 290, desmontable con 6 tornillos M4 y junta de 2 mm. Lleva el jack de alimentación, el interruptor general y la rejilla del ventilador, alineados con el trasero.

---

## 10. Conexionado

```
Fuente 19 V 3,5 A ──► Interruptor ──► DigiAMP+ ──► Altavoces (filtro pasivo)
                                        │
                                        ├── 5,1 V por header ──► Raspberry Pi 5
                                        │                          │
                                        │                          ├── DSI ──► Touch Display 2
                                        │                          └── I²S ──► DigiAMP+
                                        └── 5 V ──► LED y ventilador (MOSFET desde GPIO)
```

- **No alimentes la Pi por USB-C y por el header a la vez.** El DigiAMP+ le da 5,1 V por el header.
- LED y ventilador van conmutados por un MOSFET desde un GPIO de la Pi; masa común a la carcasa.
- La pantalla se alimenta desde la Pi y se conecta por el cable DSI.
- Respeta la polaridad de los altavoces: el positivo está marcado en el cono o en la pestaña.

---

## 11. Filtro y puesta a punto

El DigiAMP+ tiene dos canales, así que el cruce de 3 vías es **pasivo** (igual que en la v1). Valores de partida para altavoces de **8 Ω**, 2.º orden Butterworth, corte a **550 Hz** y **4,5 kHz**:

| Vía | Función | Componentes |
|---|---|---|
| Grave | Paso bajo 550 Hz | L 3,3 mH en serie · C 27 µF en paralelo |
| Medio | Paso alto 550 Hz | C 27 µF en serie · L 3,3 mH en paralelo |
| Medio | Paso bajo 4,5 kHz | L 0,39 mH en serie · C 3,3 µF en paralelo |
| Agudo | Paso alto 4,5 kHz | C 3,3 µF en serie · L 0,39 mH en paralelo |
| Medio | Atenuación −3 dB | L-pad: 1,8 Ω serie / 22 Ω paralelo |
| Agudo | Atenuación −4 dB | L-pad: 2,7 Ω serie / 18 Ω paralelo |

En la Pi 5, CamillaDSP se usa para ecualizar la respuesta de sala, corregir el realce del bass-reflex y aplicar un paso alto por debajo de Fb. Ajusta los valores con medición (REW + micrófono): los cortes dependen de la sensibilidad real de cada altavoz.

**Verificación:** barrido de 20 a 200 Hz con el micrófono a 1 m; busca el mínimo de impedancia en 55 Hz para confirmar la afinación.

---

## 12. Regenerar el proyecto

Requiere Python 3, matplotlib y FreeCAD (probado con 1.1.4).

```bash
python3 dxfgen.py
~/.local/bin/freecadcmd modelo_freecad.py
~/.local/bin/freecadcmd export_mesh.py
python3 render_views.py
python3 planos.py
```

El modelo y los DXF se generan desde `parametros.py`; los planos toman los renders de `salida/`.

---

## 13. Estado

Diseño de aficionado, no validado con mediciones acústicas reales. Los altavoces siguen siendo estimaciones de referencia: **mídelos antes de cortar**. Los valores del filtro son un punto de partida y deben ajustarse con medición.
