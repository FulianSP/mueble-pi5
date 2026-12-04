# PiConsole 6 — Edición Cápsula (v4)

Cuarta versión del mueble/reproductor. La v1 era una torre, la v2 una consola inclinada y la v3 una barra horizontal de 820 mm. La v4 busca lo contrario: **una cápsula compacta, curva y transportable**, con la pantalla de 7" embutida en la tapa y un asa de cuero en la trasera. Mantiene el mismo compromiso acústico: **2 × 7,55 L netos por cámara y Fb ≈ 55 Hz**.

Todas las cotas están en **milímetros**.

![Vista de la v4](salida/preview-capsula.png)

---

## 1. La idea

La v4 no es una v3 más pequeña: cambia el tipo de objeto. Pasa de barra de salón a **maletín de sobremesa** que se puede mover con una mano.

1. **Planta curva de verdad.** El cuerpo no es una caja con las esquinas redondeadas: la planta es un rectángulo de 540 × 236 con radios de **R80** en las cuatro esquinas, construido con una **banda de contrachapado flexible de 2 × 8 mm** curvada sobre plantilla. No hay cantos rectos a la vista.
2. **Tapa y base con labio.** Tapa y base miden 544 × 240 (R82): vuelan 2 mm sobre la banda, de modo que la junta queda en sombra y la silueta se lee como una cápsula. El canto es redondeado, no biselado.
3. **La pantalla sube a la tapa.** El Touch Display 2 va plano y embutido en la tapa, con un bisel de nogal que vuela 2,6 mm. Todo el frontal queda libre para los seis altavoces y el frente acolchado.
4. **Se lleva.** Un asa de cuero de 90 × 4 mm en un rebaje trasero de 110 × 36 × 8 mm, con dos herrajes de latón. Cuatro topes de goma enrasados en la base no añaden altura.

La referencia es el lenguaje de los radiocasetes de los 70 y las maletas de campaña: un objeto cerrado, suave y agarrable, no una caja de altavoces disfrazada.

---

## 2. Diferencias con las versiones anteriores

| | v1 · Prisma | v2 · Atelier | v3 · Horizonte | **v4 · Cápsula** |
|---|---|---|---|---|
| Cuerpo | 560 × 340 × 210 | 524 × 340 × 255/205 | 820 × 220 × 240 | **540 × 262 × 236** |
| Fondo total | 340 | 340 | 253 | **255** |
| Altura total | 210 | 340 | 340 | **278** (con asa) |
| Planta | recta | recta | recta | **curva R80** |
| Frontal | recto | inclinado 8,37° | recto, apaisado | **acolchado, R64** |
| Pantalla | vertical | vertical | 7" apaisada | **7" en la tapa** |
| Volumen | 2 × 7,55 L | 2 × 7,56 L | 2 × 7,56 L | **2 × 7,55 L** |
| Peso | 10,2 kg vacío | ≈ 14 kg | ≈ 16 kg | **≈ 11 kg montado** |

La v1 sigue en la raíz del repositorio, la v2 en [`v2/`](../v2/) y la v3 en [`v3/`](../v3/). Ninguna se ha modificado.

La envolvente de la v4 es de **38,3 L** (540 × 278 × 255) frente a los 57,6 L de la v3: un **34 % menos de huella** en planta para el mismo volumen acústico.

---

## 3. Especificaciones

| Dato | Valor |
|---|---|
| Dimensiones exteriores del cuerpo | **540 × 262 × 236 mm** (ancho × alto × fondo) |
| Fondo total con frente | **255 mm** (frente acolchado de 14 + 5 mm) |
| Altura total con asa | **278 mm** |
| Envolvente | **540 × 278 × 255 mm** (≈ 38,3 L) |
| Interior de aire | 508 × 226 × 186 mm |
| Volumen bruto | 9,393 L por cámara |
| Volumen neto | **7,550 L por cámara** |
| Bass-reflex | 1 puerto **Ø40 × 136 mm** por cámara, en la trasera, a 24 mm de la base |
| Afinación | **Fb ≈ 55 Hz** |
| Vías | Grave 12 cm · Medio 8 cm · Agudo 5 cm, 3 vías pasivas |
| Medio | Caja sellada de PVC **Ø115 × 88,7 mm** |
| Amplificación | DigiAMP+ 2 × 35 W |
| Procesado | Raspberry Pi 5 8 GB + CamillaDSP |
| Pantalla | Touch Display 2, **7"**, módulo 192,96 × 110,76 × 8,6 mm |
| Ventana del bisel | 166 × 98 mm (R20) |
| Peso aproximado | **≈ 11 kg** montado |

Ejes del modelo: **X** = ancho (0 en el centro), **Y** = alto (0 en la cara inferior del cuerpo), **Z** = fondo (0 en la cara trasera; +Z hacia el frontal).

---

## 4. Contenido del paquete

```
PiConsole6-Capsula-planos.pdf   8 hojas A3: portada, vistas, trasera, sección,
                                despiece, tapa/pantalla, detalles y lista/montaje
PiConsole6-Capsula.step         Ensamblaje 3D en STEP
PiConsole6-Capsula.FCStd        Modelo paramétrico de FreeCAD
dxf/                            16 DXF R12 listos para corte
plano-01..08.png                Las mismas 8 hojas en PNG
preview-capsula.png             Render principal
preview-capsula-trasera.png     Render de la trasera
preview-capsula-despiece.png    Render del despiece
LEEME.md                        Este documento
```

Los DXF usan capas separadas: `CORTE`, `TALADRO`, `POCKET` y `GRABADO` (más `COTA` y `TEXTO` en la plantilla).

---

## 5. Lista de corte

| Cód. | Pieza | Cant. | Material | Medidas | Mecanizados |
|---|---|---:|---|---|---|
| B01 | Banda exterior | 1 | Contrachapado flexible 8 | 1389 × 226 | curva R80, inglete trasero |
| B02 | Banda interior | 1 | Contrachapado flexible 8 | 1364 × 226 | curva R72, inglete trasero |
| T01 | Tapa | 1 | Contrachapado de roble 18 | 544 × 240 | pocket 250 × 170 × 12; asa; mando |
| T02 | Base | 1 | Contrachapado de roble 18 | 544 × 240 | 4 rebajes Ø32; taladros |
| B03 | Bafle | 1 | MDF 18 | 508 × 226 | 6 cortes de altavoz; 8 taladros |
| B04 | Rejilla | 1 | MDF 12 | 500 × 210 | 6 pasos mayores; 8 taladros |
| B05 | Frente textil | 1 | Lino + fieltro 14 | 504 × 214 | patrón; margen de grapado |
| B06 | Divisorio A | 1 | MDF 18 | 73 × 226 | — |
| B07 | Divisorio B | 1 | MDF 18 | 113 × 144 | — |
| B08 | Bahía techo | 1 | MDF 18 | 256 × 113 | — |
| B09 | Bahía frente | 1 | MDF 18 | 256 × 82 | — |
| B10 | Bahía lateral | 2 | MDF 18 | 113 × 82 | — |
| B11 | Puerta | 1 | MDF 18 | 200 × 64 | ventilador Ø38, jack Ø24, rejilla |
| B12 | Bisel pantalla | 1 | Nogal 6 | 244 × 164 | ventana 166 × 98 R20 |
| B13 | Junta pantalla | 1 | Espuma EPDM 3 | 244 × 164 | marco interior 193 × 111 |
| B14 | Plantilla altavoces | 1 | MDF 6 | 540 × 260 | 1:1, comprobar antes de cortar |

No incluidos en la lista de corte:

- **Banda de contrachapado**: 2 tiras de 8 mm; se encolan y curvan juntas sobre plantilla.
- **2 tubos de PVC Ø40 × 136** (puertos) y **2 tubos Ø115 × 88,7** (cajas de medios, cerradas por detrás).
- **Asa**: correa de cuero de 90 × 4 mm y 2 herrajes de latón de 100 × 4 × 5 mm.
- **4 topes de goma Ø32 × 3 mm** encolados en los rebajes de la base.
- **Mando**: encoder Ø36 × 10 mm y aro de latón Ø40 × 2 mm.
- **Junta de goma** perimetral de la puerta, tornillería M4 y cableado.

Todo cabe en **1 tablero de MDF de 2440 × 1220**, **1 tablero de roble de 2440 × 610** y un retal de nogal de 300 × 200.

---

## 6. Antes de cortar: medir los altavoces

Los diámetros siguen siendo **valores de referencia**. Antes de mecanizar el bafle, mide cada altavoz:

1. Ø exterior de la pestaña.
2. Ø del agujero de corte.
3. Profundidad total (imán incluido).
4. Separación de los taladros de fijación.

Valores usados (canal derecho; el izquierdo es simétrico):

| Vía | Ø exterior | Ø corte | Profundidad | Centro (X; Y) |
|---|---:|---:|---:|---|
| Grave 12 cm | 122 | 105 | 58 | (+130; 81) |
| Medio 8 cm | 88 | 72 | 38 | (+85; 186) |
| Agudo 5 cm | 58 | 46 | 28 | (+160; 186) |

Si cambian, edita `WOOF`, `MID` y `TWE` en `parametros.py` y vuelve a generar el modelo, los DXF y los planos. La plantilla **B14** sirve para comprobar los tres diámetros a escala 1:1 antes de cortar.

> **Caras de mecanizado:** B03 (bafle) con la cara exterior hacia arriba; T01 con la cara vista hacia arriba; B06/B07/B08/B09/B10 y B11 con la cara interior hacia arriba.

---

## 7. Montaje paso a paso

1. **Curvar la banda.** Encolar B01 y B02 con cola de contacto o epoxi, curvar juntas sobre una plantilla de R80 y dejar secar 24 h. La banda debe quedar con la fibra en vertical y el inglete en la trasera, centrado.
2. **Caja.** Pegar la banda a la base T02 con cola y tornillos desde dentro (12 × M4). Comprobar escuadra y que la banda asiente en todo el perímetro. Sellar la junta interior con silicona neutra.
3. **Bahía.** Montar B08, B09 y B10 formando la caja de 220 × 64 × 95, encolada a la base y a la banda. La puerta B11 cierra por detrás con junta de goma.
4. **Divisores.** Pegar B06 (delante de la bahía, de suelo a tapa) y B07 (encima de la bahía). Forman la L que separa las dos cámaras y rodea la electrónica. Sellar las juntas: las cámaras solo deben comunicar por su puerto.
5. **Bafle y frente.** Pegar B03 entre banda, base y tapa. Montar los puertos y las cajas de medios desde dentro antes de cerrar. Atornillar B04 (rejilla) al bafle con separadores de 4 mm.
6. **Electrónica.** Bandeja en la bahía, a 20 mm del fondo: Pi 5, DigiAMP+ y cableado. Probar antes de cerrar la tapa.
7. **Tapa y pantalla.** Colocar la junta B13 en el fondo del pocket, el módulo dentro y el bisel B12 encima. El bisel vuela 2,6 mm sobre la tapa. Pasar el cable DSI por el taladro de 12 × 10 mm.
8. **Asa y mando.** Atornillar los herrajes al rebaje trasero y enhebrar la correa de cuero. Montar el encoder bajo la tapa con su aro de latón.
9. **Frente textil.** Grapar el lino sobre B05 por detrás, con el fieltro hacia el altavoz, y encajar el conjunto a presión en el reborde del bafle.
10. **Ajuste.** Pegar los topes de goma, nivelar y comprobar la afinación con un barrido de 20 a 200 Hz.

### Detalles críticos

- **Estanqueidad:** cada cámara debe ser estanca salvo por su puerto. La silicona neutra en todas las juntas es lo que hace reales los 7,55 L.
- **Banda:** no lijes en exceso la cara interior; es la que sella contra base y tapa. La banda trabaja a flexión: no la fuerces en seco.
- **Caja del medio:** el altavoz de 8 cm queda dentro del tubo de PVC Ø115 × 88,7, cerrado por detrás. Es una cámara sellada de 0,92 L; no la rellenes de espuma.
- **Puerto:** queda a 24 mm de la base, en la trasera. Deja al menos 100 mm de aire libre hasta la pared.
- **Pantalla:** el módulo mide 192,96 × 110,76 × 8,6 mm. El pocket es de 250 × 170 × 12 mm (R24); el módulo apoya en el fondo y queda 3,4 mm por debajo de la cara de la tapa. El bisel (244 × 164 × 6, R36) apoya sobre el módulo y vuela 2,6 mm.
- **Asa:** la correa sube 16 mm sobre la tapa. No cargues el mueble del asa con la tapa sin cerrar: los herrajes van atornillados a la tapa, no a la banda.

---

## 8. El frente acolchado

El frente es un sándwich de tres capas, sin imanes ni biseles vistos:

| Capa | Material | Espesor | Función |
|---|---|---:|---|
| B04 | MDF 12 | 12 | Rejilla estructural; los pasos son mayores que el altavoz |
| B05 | Fieltro + lino | 14 | Fieltro acústico y tela tensada, grapada por detrás |
| Relleno | Guata de poliéster | 5 | Abombado central de 480 × 190 mm |

La rejilla se atornilla al bafle con separadores de 4 mm para que el tejido no toque las suspensiones. El paño se grapa por detrás de B05 y el conjunto se encaja a presión en el reborde del bafle: se puede retirar para limpiar o cambiar de color sin herramientas.

El abombado de 5 mm es lo que da la lectura mullida del frente; no es un adorno: separa el lino de la rejilla y evita que vibre contra el MDF.

---

## 9. Tapa, pantalla, asa y mando

- **Tapa T01:** contrachapado de roble de 18 mm, 544 × 240 con R82. Lleva el pocket de la pantalla, el rebaje del asa, el alojamiento del mando y el paso del cable DSI. Se atornilla a la banda con 12 tornillos M4 y junta de 2 mm.
- **Pantalla:** módulo Touch Display 2 de 7" en horizontal, 192,96 × 110,76 × 8,6 mm. Pocket de 250 × 170 × 12 mm con R24. Bisel de nogal de 244 × 164 × 6 mm con ventana de 166 × 98 mm (R20), que apoya en el módulo y vuela 2,6 mm. Junta de espuma B13 entre módulo y bisel.
- **Asa:** correa de cuero de 90 × 4 mm en arco sobre un rebaje de 110 × 36 × 8 mm abierto al borde trasero. Dos herrajes de latón de 100 × 4 × 5 mm, atornillados con M4. La correa sobresale 16 mm.
- **Mando:** encoder Ø36 × 10 mm a 200 mm del centro, sobre la tapa, con aro de latón Ø40 × 2 mm. Taladro de Ø10 para el eje y dimple de Ø44 para el dedo.
- **Patas:** cuatro topes de goma Ø32 × 3 mm encolados en rebajes de la cara inferior. Quedan enrasados: no añaden altura ni cambian la envolvente.

---

## 10. Bahía y puerta trasera

La electrónica va en una bahía **baja y centrada en la trasera**, de 220 × 64 × 95 mm interiores, con paredes de 18 mm. Se accede por una puerta de 200 × 64 mm (B11) con:

- Rejilla de ventilación de 3 mm y ventilador de 38 mm.
- Jack de alimentación de 24 mm.
- Junta de goma perimetral y 4 tornillos M4.

La bahía queda por debajo del eje de los woofers y no resta volumen útil a las cámaras: los divisores en L la rodean. El techo de la bahía (B08) y su frente (B09) cierran el conjunto; el espacio sobre ella se usa para el cableado y el encoder.

---

## 11. Conexionado

```
Fuente 19 V 3,5 A ──► Jack ──► DigiAMP+ ──► Altavoces (filtro pasivo)
                                   │
                                   ├── 5,1 V por header ──► Raspberry Pi 5
                                   │                          │
                                   │                          ├── DSI ──► Touch Display 2
                                   │                          └── I²S ──► DigiAMP+
                                   └── 5 V ──► ventilador (MOSFET desde GPIO)
```

- **No alimentes la Pi por USB-C y por el header a la vez.** El DigiAMP+ le da 5,1 V por el header.
- El ventilador va conmutado por un MOSFET desde un GPIO; masa común a la carcasa.
- La pantalla se alimenta desde la Pi y se conecta por el cable DSI. Pasa el cable por el taladro de la tapa antes de cerrarla.
- Respeta la polaridad de los altavoces: el positivo está marcado en el cono o en la pestaña.

---

## 12. Filtro y puesta a punto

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

## 13. Regenerar el proyecto

Requiere Python 3, matplotlib y FreeCAD (probado con 1.1.4).

```bash
python3 dxfgen.py
~/.local/bin/freecadcmd modelo_freecad.py
~/.local/bin/freecadcmd export_mesh.py
python3 render_views.py
python3 planos.py
```

El modelo, los DXF y los planos se generan desde `parametros.py`. La comprobación de interferencias está en `check_interf.py`.

### Compatibilidad de archivos

- El PDF se exporta a **PDF 1.4** con las fuentes embebidas y se comprueba con Ghostscript (`-dPDFSTOPONERROR`). Las 8 páginas son A3 y el texto es extraíble.
- Además del PDF, cada hoja está disponible como **PNG a 125 dpi** en `salida/plano-01..08.png`.
- Los DXF son **R12** con unidades en milímetros (`$INSUNITS = 4`), para que los abran tanto FreeCAD como cualquier programa de CNC.
- El ZIP del pedido se construye con `zip -r -X -9` y se verifica con `unzip -t`; no usa compresión exótica ni rutas absolutas.

---

## 14. Estado

Diseño de aficionado, no validado con mediciones acústicas reales. Los altavoces siguen siendo estimaciones de referencia: **mídelos antes de cortar**. Los valores del filtro son un punto de partida y deben ajustarse con medición.
