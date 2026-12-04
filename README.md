# PiConsole 6 — mueble/reproductor para Raspberry Pi 5

Caja acústica de sobremesa compacta para **Raspberry Pi 5 8 GB + HAT DigiAMP+ + pantalla oficial Touch Display 2** y **6 altavoces en 3 vías** (2 × 12 cm, 2 × 8 cm, 2 × 5 cm).

Diseño paramétrico en FreeCAD, planos A3 para carpintero y DXF listos para corte por CNC.

![Vista isométrica](docs/preview-portada.png)

## Versiones

| | **v1 · Prisma** | **v2 · Edición Atelier** | **v3 · Horizonte** | **v4 · Cápsula** |
|---|---|---|---|---|
| Cuerpo | 560 × 340 × 210 mm, frontal recto | **524 × 340 × 255/205 mm**, frontal inclinado 8,37° | **820 × 220 × 240 mm**, frontal recto apaisado | **540 × 262 × 236 mm**, planta curva R80 |
| Volumen | 2 × 7,55 L netos, Fb 55 Hz | 2 × 7,56 L netos, Fb 55 Hz | 2 × 7,56 L netos, Fb 55 Hz | 2 × 7,55 L netos, Fb 55 Hz |
| Frente | rejilla fija y bisel atornillado | **velo textil magnético** con tres pieles | **lino tensado sobre marco de roble** + 2 pieles | **frente acolchado de lino** |
| Base | patas vistas | **zócalo flotante con LED** y patas de latón | **4 patas torneadas de roble** + regatón de latón | **topes de goma enrasados** |
| Pantalla | vertical | vertical | **7" apaisada** | **7" embutida en la tapa** |
| Archivos | raíz del repositorio | carpeta [`v2/`](v2/) | carpeta [`v3/`](v3/) | carpeta [`v4/`](v4/) |

La v1 se mantiene intacta. La v2 es una reinterpretación completa —no un cambio de acabado— y tiene su propia documentación en **[v2/LEEME.md](v2/LEEME.md)**. La v3 vuelve a cambiar el lenguaje: baja, ancha y con el frente de lino; su guía está en **[v3/LEEME.md](v3/LEEME.md)**. La v4 es la versión transportable: una cápsula curva con banda de contrachapado, pantalla en la tapa y asa de cuero; su guía está en **[v4/LEEME.md](v4/LEEME.md)**.

> **Compatibilidad de archivos:** los PDF se han regenerado a **PDF 1.4** con fuentes embebidas y los ZIP se han reconstruido con `zip -X`; se verifican con Ghostscript, `pdftotext` y `unzip -t`. Si algún visor antiguo no abre un PDF, cada hoja tiene su **PNG equivalente** en la carpeta `planos-png/` o `salida/plano-01..08.png`.

### v2 · Edición Atelier

![PiConsole 6 Edición Atelier](v2/salida/preview-atelier.png)

Consola baja con el frontal inclinado para orientar los altavoces y romper las paredes paralelas, frente de tela tensada sobre un marco magnético, bisel de pantalla en roble, zócalo flotante con luz cálida y mando de volumen en la tapa.

- Planos A3 (8 hojas): [`v2/salida/PiConsole6-Atelier-planos.pdf`](v2/salida/PiConsole6-Atelier-planos.pdf)
- Modelo 3D STEP: [`v2/salida/PiConsole6-Atelier.step`](v2/salida/PiConsole6-Atelier.step)
- DXF de corte (16 piezas): [`v2/salida/dxf/`](v2/salida/dxf/)

### v3 · Edición Horizonte

![PiConsole 6 Edición Horizonte](v3/salida/preview-horizonte.png)

La consola se tumba: 820 mm de ancho, 220 de alto y la pantalla de 7" en horizontal. El frente es un paño de lino tensado sobre un marco de roble con tres pieles intercambiables; el cuerpo se lacó en gris cálido y se separa del suelo con cuatro patas torneadas de roble y regatón de latón. Mantiene las dos cámaras de 7,56 L netos y la afinación de 55 Hz.

- Planos A3 (8 hojas): [`v3/salida/PiConsole6-Horizonte-planos.pdf`](v3/salida/PiConsole6-Horizonte-planos.pdf)
- Modelo 3D STEP: [`v3/salida/PiConsole6-Horizonte.step`](v3/salida/PiConsole6-Horizonte.step)
- DXF de corte (16 piezas): [`v3/salida/dxf/`](v3/salida/dxf/)
- Guía de montaje: [`v3/LEEME.md`](v3/LEEME.md)

### v4 · Edición Cápsula

![PiConsole 6 Edición Cápsula](v4/salida/preview-capsula.png)

La consola se convierte en una cápsula: 540 × 262 × 236 mm con planta curva R80, banda de contrachapado flexible de 2 × 8 mm, tapa y base con labio de 2 mm y frente acolchado de lino. La pantalla de 7" va embutida en la tapa y el asa de cuero, en un rebaje trasero, la hace transportable. Mantiene las dos cámaras de 7,55 L netos y la afinación de 55 Hz en una envolvente un 34 % menor que la v3.

- Planos A3 (8 hojas): [`v4/salida/PiConsole6-Capsula-planos.pdf`](v4/salida/PiConsole6-Capsula-planos.pdf)
- Modelo 3D STEP: [`v4/salida/PiConsole6-Capsula.step`](v4/salida/PiConsole6-Capsula.step)
- DXF de corte (16 piezas): [`v4/salida/dxf/`](v4/salida/dxf/)
- Guía de montaje: [`v4/LEEME.md`](v4/LEEME.md)

> Los diámetros de los altavoces son estimaciones de referencia. **Mídelos antes de cortar** y regenera el modelo y los DXF.

---

Los apartados siguientes describen la **v1**.

## Especificaciones

| Dato | Valor |
|---|---|
| Dimensiones exteriores | 560 × 340 × 210 mm |
| Material | MDF 18 mm (refuerzos de 12 mm) |
| Cámaras acústicas | 2 × 179 mm de ancho, 7,55 L netos cada una |
| Bass-reflex | 1 puerto Ø40 × 136 mm por cámara, Fb ≈ 55 Hz |
| Vías | Grave 12 cm · Medio 8 cm · Agudo 5 cm |
| Medio | Caja sellada de PVC Ø110 × 100 mm |
| Electrónica | Raspberry Pi 5 8 GB + DigiAMP+ en compartimento central ventilado |
| Pantalla | Touch Display 2 en vertical, bisel Z01 |
| Peso | 10,2 kg vacío · 14,2 kg montado |

## Contenido de la v1

```
PiConsole6-planos.pdf   8 hojas A3: portada, alzados, secciones, despiece, detalles, conexionado
PiConsole6.step         Ensamblaje 3D STEP
PiConsole6.FCStd        Modelo paramétrico de FreeCAD
dxf/                    11 DXF R12 listos para corte
lista_corte.csv         Lista de corte para el carpintero
componentes.csv         Lista de compra
LEEME.md                Guía de montaje, conexionado, filtro y puesta en marcha
```

Scripts:

- `parametros.py` — parámetros maestros y cálculos acústicos.
- `modelo_freecad.py` — genera el modelo 3D y exporta STEP/FCStd.
- `planos.py` — genera el PDF de 8 hojas con matplotlib.
- `dxfgen.py` — genera los DXF por pieza.
- `check_interf.py` — comprobación de interferencias entre piezas.

## Regenerar todo

Requiere Python 3, matplotlib y FreeCAD (probado con FreeCAD 1.1.4).

```bash
python3 dxfgen.py
~/.local/bin/freecadcmd modelo_freecad.py
python3 planos.py
```

## Antes de cortar

Los diámetros de los altavoces son **valores de referencia**. Verifica en tus altavoces:

1. `cut` — diámetro del agujero de corte.
2. `od` — diámetro exterior de la pestaña.
3. `depth` — profundidad del altavoz (imán incluido).

Si cambian, edita `parametros.py` (`WOOF`, `MID`, `TWE`) y regenera.

> **Caras de mecanizado:** F01 (frontal) con la cara exterior hacia arriba; F02 (trasero) con la cara interior hacia arriba.

## Montaje y puesta en marcha

La guía completa está en **[LEEME.md](LEEME.md)**: orden de montaje, sellado, conexionado, filtro pasivo de 3 vías y configuración de CamillaDSP.

## Estado

Diseño de aficionado, no validado con mediciones acústicas reales. Los valores del filtro son un punto de partida para altavoces de 8 Ω y deben ajustarse con medición (REW + micrófono).
