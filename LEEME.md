# PiConsole 6 — reproductor de sobremesa

Caja acústica compacta de sobremesa para **Raspberry Pi 5 8 GB + HAT DigiAMP+ + pantalla oficial Touch Display 2** y **6 altavoces en 3 vías** (2 × 12 cm, 2 × 8 cm, 2 × 5 cm).

Este documento acompaña a los planos, al modelo 3D y a los DXF de corte. Todas las cotas están en **milímetros**.

---

## 1. Resumen del diseño

| Dato | Valor |
|---|---|
| Dimensiones exteriores | **560 × 340 × 210 mm** (ancho × alto × fondo) |
| Material | MDF de 18 mm; refuerzos de 12 mm |
| Cámaras acústicas | 2 × 179 mm de ancho, **7,55 L netos** cada una |
| Compartimento central | 130 mm de ancho, ventilado, para la electrónica |
| Bass-reflex | 1 puerto Ø40 × 136 mm por cámara, **Fb ≈ 55 Hz** |
| Vías | 3 por canal: grave 12 cm, medio 8 cm, agudo 5 cm |
| Medio | Caja sellada de PVC Ø110 × 100 mm |
| Amplificación | DigiAMP+ 2 × 35 W |
| Procesado | Raspberry Pi 5 8 GB + CamillaDSP |
| Pantalla | Touch Display 2 en vertical, bisel Z01 |
| Peso aproximado | 10,2 kg vacío · 14,2 kg montado |

Ejes del modelo: **X** = ancho (0 en el centro), **Y** = alto (0 en la base), **Z** = fondo (0 en la cara frontal).

---

## 2. Contenido del paquete

```
PiConsole6-planos.pdf      Juego de 8 hojas A3 (portada, alzados, secciones, despiece, detalles, conexionado)
PiConsole6.step            Ensamblaje 3D en STEP (para revisión o mecanizado 3D)
PiConsole6.FCStd           Modelo paramétrico de FreeCAD
dxf/                       11 DXF R12 listos para corte (F01, F02, L01, L02, T01, B01, D01, D02, R01, R02, Z01)
lista_corte.csv            Lista de corte para el carpintero
componentes.csv            Lista de componentes comerciales
LEEME.md                   Este documento
```

Los DXF usan las capas `CORTE`, `TALADRO` y `TEXTO`. Se pueden enviar tal cual a un servicio de corte por CNC.

> **Caras de mecanizado**
> - **F01 (frontal):** mecanizar con la **cara exterior hacia arriba**.
> - **F02 (trasero):** mecanizar con la **cara interior hacia arriba** (así lo muestra la hoja 3).

---

## 3. Lista de corte

| Cód. | Pieza | Cant. | Largo | Ancho | Esp. | Mecanizados |
|---|---|---:|---:|---:|---:|---|
| F01 | Frontal | 1 | 560 | 340 | 18 | Ventana 122 × 190,5; 6 alojamientos; 6 taladros M4 |
| F02 | Trasero | 1 | 560 | 340 | 18 | 2 puertos Ø40; boca I/O 82 × 18; jack; interruptor; ventilador; 16 taladros |
| L01 | Lateral izq. | 1 | 340 | 174 | 18 | — |
| L02 | Lateral der. | 1 | 340 | 174 | 18 | — |
| T01 | Tapa | 1 | 524 | 174 | 18 | — |
| B01 | Base | 1 | 524 | 174 | 18 | 5 ranuras de ventilación |
| D01 | Divisorio izq. | 1 | 304 | 174 | 18 | Pasacables Ø14 |
| D02 | Divisorio der. | 1 | 304 | 174 | 18 | Pasacables Ø14 |
| R01 | Refuerzo izq. | 1 | 179 | 174 | **12** | Ventana Ø120 |
| R02 | Refuerzo der. | 1 | 179 | 174 | **12** | Ventana Ø120 |
| Z01 | Bisel | 1 | 160 | 230 | 18 | Ventana 112 × 180; 6 taladros Ø4,5 |

Superficie de piezas: **0,82 m²** de MDF 18 mm + **0,06 m²** de MDF 12 mm. Cabe en una plancha de 2440 × 1220 mm con el despiece propuesto en la hoja 6.

---

## 4. Antes de cortar: verificar los altavoces

Los diámetros de los planos son **valores de referencia**. Antes de mecanizar, mide cada altavoz:

1. **Ø exterior** de la pestaña (el que apoya en la madera).
2. **Ø de corte** (el agujero que hay que hacer).
3. **Profundidad total** (imán incluido).
4. **Radio de la pestaña** y separación de los taladros de fijación.

Valores usados en el proyecto:

| Vía | Ø exterior | Ø de corte | Profundidad | Centro (X; Y) |
|---|---:|---:|---:|---|
| Grave 12 cm | 122 | 105 | 58 | (∓172,5; 111) |
| Medio 8 cm | 88 | 72 | 38 | (∓202,0; 245) |
| Agudo 5 cm | 58 | 46 | 28 | (∓122,0; 245) |

Si tus altavoces difieren, cambia los valores en `parametros.py` (`WOOF`, `MID`, `TWE`) y vuelve a generar el modelo y los DXF. Los tres parámetros que más afectan son **`cut`** (Ø de corte), **`od`** (Ø exterior) y **`depth`** (profundidad).

---

## 5. Montaje paso a paso

1. **Cortar y mecanizar** todas las piezas según los DXF.
2. **Encolar laterales L01/L02** a la base B01 y a la tapa T01. Escuadrar y comprobar diagonales.
3. **Encolar divisores D01/D02 y refuerzos R01/R02.** Los refuerzos van a **174 mm de la base** (cara inferior), centrados en cada cámara. Sellar todas las juntas con masilla de poliuretano.
4. **Preparar el frontal F01:** encolar los tubos de PVC Ø110 × 100 de los medios por detrás de los alojamientos de 8 cm, con su extremo posterior cerrado con una tapa. Instalar los 6 insertos M4 del bisel (Ø6 × 9 mm).
5. **Encolar el frontal F01** al conjunto. Comprobar que los tubos de medios quedan centrados detrás de sus agujeros.
6. **Montar los altavoces** con junta de espuma y sellar el perímetro con masilla butílica.
7. **Montar el puerto bass-reflex** en la tapa trasera F02, desde el exterior, con su brida y una junta fina.
8. **Cablear** y colocar espuma acústica de 20 mm en las paredes de las cámaras (sin tapar el puerto ni los altavoces).
9. **Fijar la pantalla** centrada en la ventana, con espuma de 10 mm por detrás, y atornillar el bisel Z01 con 6 tornillos M4.
10. **Cerrar la tapa trasera F02** con junta de espuma perimetral de 3 × 10 mm y 16 tornillos M4 sobre insertos.
11. **Colocar las 4 patas** y hacer una prueba de estanqueidad: soplar suavemente por el puerto con la caja cerrada; no debe salir aire por las juntas.

### Detalles críticos

- **Estanqueidad:** las cámaras deben ser estancas salvo por el puerto. Sella las juntas interiores con masilla de poliuretano y la tapa trasera con junta de espuma.
- **Refuerzos:** el Ø120 es una ventana de aligeramiento; mantiene el refuerzo como un anillo estructural.
- **Tubo del medio:** el altavoz de 8 cm queda dentro del tubo; el tubo forma una cámara sellada de unos 0,8 L. No lo rellenes de espuma.
- **Pantalla:** la ventana del frontal es de 122 × 190,5 mm; la pantalla mide 120,24 × 189,32 mm, así que entra con holgura. El bisel (ventana 112 × 180) la sujeta por el borde. La espuma trasera evita que retroceda.
- **Bisel:** el borde interior de la ventana lleva un chaflán de 45° para no reflejar luz sobre la pantalla.

---

## 6. Conexionado

```
Fuente 19 V 3,5 A ──► Interruptor ──► DigiAMP+ ──► Altavoces (filtro pasivo)
                                      │
                                      ├── 5,1 V por header ──► Raspberry Pi 5
                                      │                         │
                                      │                         ├── DSI ──► Touch Display 2
                                      │                         └── I2S ──► DigiAMP+
                                      └── 5 V ──► Ventilador 40 mm
```

- **No alimentes la Pi por USB-C y por el header a la vez.** El DigiAMP+ ya le da 5,1 V por el header.
- La pantalla se alimenta desde la Pi (5 V) y se conecta por el cable DSI.
- El ventilador de 40 mm va a 5 V; si hace ruido, baja a 3,3 V o usa un ventilador de baja sonoridad.
- Respeta la polaridad de los altavoces: el positivo está marcado en el cono o en la pestaña.

---

## 7. Filtro pasivo de 3 vías

Valores de partida para altavoces de **8 Ω nominales**, 2.º orden Butterworth, corte a **550 Hz** y **4,5 kHz**:

| Vía | Función | Componentes |
|---|---|---|
| Grave | Paso bajo 550 Hz | L 3,3 mH en serie · C 27 µF en paralelo |
| Medio | Paso alto 550 Hz | C 27 µF en serie · L 3,3 mH en paralelo |
| Medio | Paso bajo 4,5 kHz | L 0,39 mH en serie · C 3,3 µF en paralelo |
| Agudo | Paso alto 4,5 kHz | C 3,3 µF en serie · L 0,39 mH en paralelo |
| Medio | Atenuación −3 dB | L-pad: 1,8 Ω serie / 22 Ω paralelo |
| Agudo | Atenuación −4 dB | L-pad: 2,7 Ω serie / 18 Ω paralelo |

- Bobinas de aire para medio y agudo; la de 3,3 mH del grave puede ser con núcleo de ferrita.
- Condensadores de polipropileno de 250 V; resistencias de 10 W separadas de la madera.
- **Ajusta los valores con medición** (REW + micrófono de medida). Los cortes y las atenuaciones dependen de la sensibilidad real de cada altavoz.
- Si tus altavoces son de 4 Ω, los valores cambian; no uses esta tabla tal cual.

---

## 8. Puesta en marcha del software (Raspberry Pi 5)

1. Instala **Raspberry Pi OS Lite 64-bit** y actualiza.
2. Activa el DAC I2S del DigiAMP+ siguiendo la documentación de la HAT (driver compatible tipo HiFiBerry DAC+ / `hifiberry-dac`).
3. Instala **CamillaDSP** y su configuración de arranque. Usa CamillaDSP para:
   - ecualizar la respuesta de sala,
   - corregir el realce del bass-reflex,
   - aplicar un paso alto por debajo de Fb (protege el grave).
4. Instala un reproductor: **moOde**, **Volumio**, **Mopidy** o **Squeezelite**, según prefieras.
5. Ajusta el volumen máximo en CamillaDSP para no saturar el DigiAMP+.

---

## 9. Si cambias los altavoces o la afinación

Los parámetros maestros están en `parametros.py`. Los más sensibles:

- `WOOF["cut"]`, `WOOF["od"]`, `WOOF["depth"]`, `WOOF["y"]`
- `MID["cut"]`, `MID["od"]`, `MID["depth"]`, `MID["y"]`, `MID["dx"]`
- `TWE["cut"]`, `TWE["od"]`, `TWE["depth"]`, `TWE["y"]`, `TWE["dx"]`
- `PORT_D`, `PORT_L` (longitud del puerto) y `FB` (frecuencia de afinación)

Para regenerar todo:

```bash
cd MueblePi5
python3 dxfgen.py                 # DXF
~/.local/bin/freecadcmd modelo_freecad.py   # STEP + FCStd
python3 planos.py                 # PDF
```

Si cambias el volumen neto o el diámetro del puerto, el cálculo de `PORT_L` se actualiza solo en `parametros.py`.

---

## 10. Advertencias

- El **MDF produce polvo fino**: corta y lija con mascarilla y aspiración.
- La **instalación eléctrica** (230 V) debe hacerla una persona cualificada. La fuente de 19 V es de baja tensión, pero el interruptor y el cable de red no.
- **Prueba el encaje de la pantalla y de los altavoces antes de encolar.** Es más fácil ajustar un agujero que desmontar una caja encolada.
- Los planos son un **punto de partida de diseño**; verifica todas las cotas con tus componentes reales antes de cortar.
