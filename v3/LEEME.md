# PiConsole 6 — Edición Horizonte (v3)

Tercera versión del mueble/reproductor. La v1 era una torre vertical y la v2 una consola inclinada; la v3 **se tumba**: una consola baja y ancha, con la pantalla de 7" en horizontal, el frente forrado de lino y cuatro patas torneadas de roble. La electrónica y el compromiso acústico son los mismos: **2 × 7,56 L netos por cámara y Fb ≈ 55 Hz**.

Todas las cotas están en **milímetros**.

![Vista de la v3](salida/preview-horizonte.png)

---

## 1. La idea

La v3 no es una variación de la v1 ni de la v2. Parte de tres decisiones de lenguaje:

1. **El mueble se tumba.** 820 mm de ancho y solo 220 de alto. La pantalla pasa al centro del frontal en formato apaisado y los dos canales quedan en los extremos, separados por una bahía central para la electrónica. Es una consola de salón, no una torre de escritorio.
2. **El frente es una piel, no una rejilla.** Un marco de roble de 820 × 184 sujeta un paño de lino tensado. Hay tres pieles intercambiables —lino crudo, listones de roble y chapa perforada— y se cambian sin herramientas, tirando de un tirador de tela. El bisel de la pantalla va enrasado en el mismo plano.
3. **El cuerpo se separa del suelo.** Cuatro patas torneadas de roble, con regatón de latón, levantan la caja 120 mm. El cuerpo se lacó en un gris cálido (tipo RAL 7032) para que la madera y el lino sean los protagonistas; nada de negro fúnebre.

Referencias de lenguaje, no de forma: Braun audio 308, B&O Beovision Contour, Dieter Rams, credencias danesas de los 60 y JBL L100. Se toman principios —la retícula, el contraste de materiales, el frente textil, la línea baja— sin copiar ninguna silueta.

---

## 2. Diferencias con la v1 y la v2

| | v1 · Prisma | v2 · Atelier | **v3 · Horizonte** |
|---|---|---|---|
| Cuerpo | 560 × 340 × 210 | 524 × 340 × 255/205 | **820 × 220 × 240** (fondo total 253) |
| Altura total | 210 + patas | 340 | **340** (358 con el mando) |
| Frontal | recto | inclinado 8,37° | **recto, apaisado** |
| Volumen | 2 × 7,55 L | 2 × 7,56 L | **2 × 7,56 L** |
| Frente | rejilla fija | velo textil inclinado | **lino tensado + 2 pieles alternativas** |
| Base | patas vistas | zócalo flotante + LED | **4 patas torneadas + regatón de latón** |
| Pantalla | vertical | vertical | **7" apaisada, 800 × 480** |
| Materiales | MDF negro | MDF negro + roble | **MDF gris cálido + roble + lino + latón** |
| Peso | 10,2 kg vacío | ≈ 14 kg | **≈ 16 kg montado** |

La v1 sigue en la raíz del repositorio y la v2 en [`v2/`](../v2/). Ninguna de las dos se ha modificado.

---

## 3. Especificaciones

| Dato | Valor |
|---|---|
| Dimensiones exteriores del cuerpo | **820 × 220 × 240 mm** (ancho × alto × fondo) |
| Fondo total con frente | **253 mm** (tapa 260 mm, vuela 7 mm) |
| Altura total | **340 mm**; 358 mm con el mando |
| Interior | 784 × 184 × 204 mm |
| Cámaras | 2 × 259 mm + bahía central de 230 mm |
| Volumen neto | **7,565 L por cámara** |
| Bass-reflex | 1 puerto **Ø40 × 135 mm** por cámara, en la trasera, a 42 mm de la base |
| Afinación | **Fb ≈ 55 Hz** |
| Vías | Grave 12 cm · Medio 8 cm · Agudo 5 cm, 3 vías pasivas |
| Medio | Caja sellada de PVC **Ø110 × 100 mm** (0,95 L) |
| Amplificación | DigiAMP+ 2 × 35 W |
| Procesado | Raspberry Pi 5 8 GB + CamillaDSP |
| Pantalla | Touch Display 2, **7" apaisada**, módulo 192,96 × 110,76 × 8,6 mm |
| Ventana del bisel | 172 × 102 mm |
| Peso aproximado | **≈ 16 kg** montado |

Ejes del modelo: **X** = ancho (0 en el centro), **Y** = alto (0 en la base del cuerpo; patas en negativo), **Z** = fondo (0 en la cara trasera; +Z hacia el frontal).

---

## 4. Contenido del paquete

```
PiConsole6-Horizonte-planos.pdf   8 hojas A3: portada, alzado/perfil, planta, secciones,
                                  despiece, frente, trasera/conexionado y pieles/montaje
PiConsole6-Horizonte.step         Ensamblaje 3D en STEP
PiConsole6-Horizonte.FCStd        Modelo paramétrico de FreeCAD
dxf/                              16 DXF R12 listos para corte + contacto.png
plano-01..08.png                  Las mismas 8 hojas en PNG (consulta rápida)
preview-horizonte.png             Render principal
preview-trasera.png               Render de la trasera
preview-despiece.png              Render del despiece
LEEME.md                          Este documento
```

Los DXF usan capas separadas: `CORTE`, `TALADRO`, `POCKET` y `GRABADO` (más `COTA` y `TEXTO` en la hoja de referencia).

---

## 5. Lista de corte

| Cód. | Pieza | Cant. | Material | Medidas | Mecanizados |
|---|---|---:|---|---|---|
| L01/L02 | Lateral | 2 | MDF 18 | 240 × 184 | Taladros de unión |
| B01 | Base | 1 | MDF 18 | 820 × 253 | 4 ranuras de ventilación; taladros |
| T01 | Tapa | 1 | Roble 18 | 830 × 260 | Ø8,4 del encoder; piloto de 46 mm |
| F01 | Bafle | 1 | MDF 18 | 784 × 184 | Ventana 196 × 114; 6 altavoces; 12 imanes |
| R01 | Trasero | 1 | MDF 18 | 784 × 184 | Puerta 110 × 140; 2 × Ø40; 6 tornillos |
| D01/D02 | Divisorio | 2 | MDF 18 | 204 × 184 | — |
| G01 | Rejilla | 1 | Roble 12 | 820 × 184 | 6 aberturas; hueco 224 × 144; 8 imanes |
| G02 | Piel listones | 1 | Roble 12 | 820 × 184 | 14 listones de 55 mm |
| G03 | Piel perforada | 1 | Acero 1,5 | 820 × 184 | Ø3 cada 12 mm |
| Z01 | Bisel | 1 | Roble 13 | 220 × 140 | Ventana 172 × 102; rebaje 196 × 114 × 6; 4 imanes |
| Z02 | Tapa pantalla | 1 | MDF 3 | 200 × 118 | Ranura de cables |
| M01 | Puerta | 1 | Roble 18 | 140 × 170 | Jack, interruptor, rejilla de ventilador, 6 tornillos |
| R02/R03 | Refuerzo | 2 | MDF 12 | 259 × 60 | — |

No incluidos en la lista de corte:

- **4 patas** de roble torneadas Ø46 → Ø28 × 105 mm.
- **4 regatones** de latón Ø28 × 15 mm.
- **24 imanes** Ø10 × 3 mm: 8 en la rejilla y 4 en el bisel, con sus 12 parejas alojadas en el bafle.
- **Tubos de PVC**: Ø40 × 135 (puertos) y Ø110 × 100 (medios).
- **Lino acústico**, junta de 2 mm, tira LED de 2700 K, encoder y fuente de 19 V.

Todo cabe en **1 tablero de MDF de 2440 × 1220**, **1 tablero de roble de 2440 × 610** y un retal de 12 mm.

---

## 6. Antes de cortar: medir los altavoces

Los diámetros siguen siendo **valores de referencia**. Antes de mecanizar el bafle, mide cada altavoz:

1. Ø exterior de la pestaña.
2. Ø del agujero de corte.
3. Profundidad total (imán incluido).
4. Separación de los taladros de fijación.

Valores usados (canal izquierdo; el derecho es simétrico):

| Vía | Ø exterior | Ø corte | Profundidad | Centro (X; Y) |
|---|---:|---:|---:|---|
| Grave 12 cm | 122 | 105 | 58 | (∓323; 112) |
| Medio 8 cm | 88 | 72 | 38 | (∓196; 144) |
| Agudo 5 cm | 58 | 46 | 28 | (∓196; 52) |

Si cambian, edita `WOOF`, `MID` y `TWE` en `parametros.py` y vuelve a generar el modelo, los DXF y los planos.

> **Caras de mecanizado:** F01 con la cara exterior hacia arriba; L01/L02, D01/D02 y R01 con la cara interior hacia arriba. G01 con la cara vista hacia arriba.

---

## 7. Montaje paso a paso

1. **Cortar y mecanizar.** Según los DXF. Etiquetar cada pieza y comprobar que los alojamientos de imanes entran a presión suave.
2. **Armar la caja.** Base + laterales + divisores + trasero. Cola y tornillos; comprobar escuadra y diagonales. Sellar las juntas interiores con silicona neutra.
3. **Pegar el bafle.** F01 entre laterales, base y trasero. Atornillar desde dentro y sellar todo el perímetro: las cámaras solo deben comunicar por el puerto.
4. **Montar puertos y tubos.** Pegar los tubos Ø40 × 135 desde el interior (la brida tapa el canto del MDF) y los tubos Ø110 × 100 de los medios por detrás de sus altavoces, con el extremo posterior cerrado.
5. **Electrónica.** Bandeja en la bahía central a 26 mm de la base: Pi 5, DigiAMP+, pantalla y cableado. Probar antes de cerrar.
6. **Tapa y patas.** Tapa de roble aceitada, patas con insertos roscados M8 desde el interior de la base y regatones de latón. Nivelar.
7. **Imanes y lino.** Pegar los imanes con epoxi, comprobar la polaridad con un imán testigo y dejar curar 24 h. Tensar el lino sobre G01 y ajustar el bisel.
8. **Ajuste final.** Nivelar las patas, comprobar Fb y respuesta, y fijar la puerta con su junta de 2 mm.

### Detalles críticos

- **Estanqueidad:** las cámaras deben ser estancas salvo por el puerto. La silicona neutra en todas las juntas es lo que hace que los 7,56 L sean reales.
- **Tubo del medio:** el altavoz de 8 cm queda dentro del tubo; el tubo forma una cámara sellada de 0,95 L. No lo rellenes de espuma.
- **Pantalla:** el módulo mide 192,96 × 110,76 × 8,6 mm. La ventana del bisel es de 172 × 102 mm; el rebaje trasero de 196 × 114 × 6 mm aloja el módulo. La espuma de 15 mm lo empuja contra el bisel y la placa Z02 lo sujeta desde atrás.
- **Puerto:** queda a 42 mm de la base, en la trasera. Deja al menos 100 mm de aire libre hasta la pared.
- **Patas:** insertos roscados M8 en la base, a 340 mm del centro y a 48/192 mm del fondo. El regatón de latón protege el suelo.

---

## 8. El frente de lino

El frente es un sándwich desmontable de **18 + 12 + 1 mm**:

- **F01 (MDF 18):** el bafle estructural, con la ventana de la pantalla y los alojamientos de los altavoces.
- **G01 (roble 12):** el marco de la rejilla, con las seis aberturas de los altavoces, el hueco central de 224 × 144 mm y 8 imanes.
- **Lino (1 mm):** tela acústica tensada sobre G01 y grapada por detrás.

El **bisel Z01** (roble 13, 220 × 140, ventana 172 × 102) ocupa el hueco central, enrasado con la rejilla, y se sujeta con 4 imanes. La pantalla queda detrás, apoyada en espuma de 15 mm.

Las tres pieles comparten el mismo marco:

| Piel | Material | Acabado |
|---|---|---|
| A · Lino crudo | tela acústica | tensada, grapada por detrás |
| B · Listones | roble 12 | 14 listones de 55 mm |
| C · Chapa perforada | acero 1,5 | Ø3 cada 12 mm |

Se retiran tirando de un tirador de tela y se cambian sin herramientas.

---

## 9. Patas, mando y puerta

- **Patas:** 4 conos de roble Ø46 → Ø28 × 105 mm, torneados, en (±340; 48 y 192). Regatón de latón Ø28 × 15 mm. Se fijan con insertos roscados M8 desde el interior de la base.
- **Mando:** encoder con pulsador de Ø42 × 18 mm, latón, centrado en la tapa a 200 mm del fondo. Se conecta a GPIO. La tapa lleva un alojamiento de Ø8,4 y un piloto de Ø46.
- **Puerta M01:** roble 18, 140 × 170, desmontable con 6 tornillos M4 y junta de 2 mm. Lleva el jack de alimentación, el interruptor general y la rejilla del ventilador de 40 mm, alineados con el trasero.
- **LED:** tira de 2700 K bajo la base, en el perímetro, con difusor. Se enciende con la consola.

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

El DigiAMP+ tiene dos canales, así que el cruce de 3 vías es **pasivo**. Valores de partida para altavoces de **8 Ω**, 2.º orden Butterworth, corte a **550 Hz** y **4,5 kHz**:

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

### Compatibilidad de archivos

- El PDF se exporta a **PDF 1.4** con las fuentes embebidas y se comprueba con Ghostscript (`-dPDFSTOPONERROR`). Las 8 páginas son A3 y el texto es extraíble.
- Además del PDF, cada hoja está disponible como **PNG a 125 dpi** en `salida/plano-01..08.png`.
- Los DXF son **R12** con unidades en milímetros (`$INSUNITS = 4`), para que los abran tanto FreeCAD como cualquier programa de CNC.
- El ZIP del pedido se construye con `zip -r -X -9` y se verifica con `unzip -t`; no usa compresión exótica ni rutas absolutas.

---

## 13. Estado

Diseño de aficionado, no validado con mediciones acústicas reales. Los altavoces siguen siendo estimaciones de referencia: **mídelos antes de cortar**. Los valores del filtro son un punto de partida y deben ajustarse con medición.
