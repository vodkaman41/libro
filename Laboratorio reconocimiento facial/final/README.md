# Laboratorio de reconocimiento facial (versión final)

Esta carpeta reemplaza, para efectos del libro, todas las corridas anteriores de
`02_laboratorio/`. Esas quedan como historia y no se citan como resultados.

**Pregunta que responde.** ¿Qué detector y qué extractor llevar a un teléfono que funciona sin
INTERNET, qué tan bien funciona el pipeline que quedó en la app y si funciona igual para personas
de distintos grupos?

## Experimentos

| # | Carpeta | Qué compara | Datos | Capítulo |
|---|---|---|---|---|
| 1 | `experimentos/01_deteccion` | SCRFD-500M, BlazeFace short-range y full-range, Haar, Face Landmarker | LFW, WIDER FACE val (AP oficial Easy/Medium/Hard) | 3, selección de componentes |
| 2 | `experimentos/02_extraccion` | MobileFaceNet, EdgeFace-XS, GhostFaceNet V1 con los mismos recortes SCRFD | LFW y CFP-FP, protocolo oficial de 10 folds | 3, selección de componentes |
| 3 | `experimentos/03_modelo_app` | ONNX original frente al `.tflite` float16 de la app, con canales RGB y BGR | LFW, CFP-FP | 3 y 4 |
| 4 | `experimentos/04_pipeline_app` | Pipeline de la app reproducido (Face Landmarker → alineación → filtro de pose → MobileFaceNet de la app) | LFW, CFP-FP, identificación abierta simulada en LFW | 4, pruebas cuantitativas |
| 1b | `experimentos/01_deteccion/rostros_grandes.py` | AP de WIDER contando solo rostros de al menos 10 % y 20 % del ancho (el mínimo de la app) | WIDER FACE val | 3, selección de componentes |
| 5 | `experimentos/05_diversidad` | Detección, falsas aceptaciones y falsos rechazos por grupo | FairFace val, LFW + atributos | 4, pruebas y discusión |
| 6 | `experimentos/06_eficiencia` | Tamaño, parámetros y latencia en CPU (un hilo) de detectores y extractores | LFW, WIDER | 3, selección de componentes |
| 7 | `experimentos/07_calibracion` | Umbral, margen, fotos de registro y límite de giro, con regla escrita y datos separados | LFW, FairFace, CFP-FP | 3 (configuración) y 4 |

Cada experimento escribe `resultados/0X_*.json` (números oficiales) y, cuando aplica,
`resultados/0X_*_curvas.npz` (datos para las figuras). Después:

| Script | Qué hace |
|---|---|
| `experimentos/decisiones.py` | Aplica las reglas de selección (detector, extractor, configuración) y escribe `resultados/decisiones.md` |
| `experimentos/figuras.py` | Figuras de resultados en `figuras/` (PDF para LaTeX y PNG) |
| `experimentos/casos.py` | Casos ilustrativos (ejemplos concretos con fotos de LFW y WIDER) en `figuras/caso_*` |
| `resultados.ipynb` | Notebook de lectura: muestra todas las tablas y figuras, no calcula nada |

Orden de ejecución: 01, 01b, 02, 03, 04, 05, 06, 07, luego `decisiones.py`, `figuras.py` y
`casos.py`. El 06 debe correr con la máquina sin otra carga, para que la latencia sea válida.

## Cómo reproducir

```powershell
py -3.11 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -I experimentos\01_deteccion\correr.py   # y así con 02 a 05
.venv\Scripts\python -I experimentos\figuras.py
```

También se puede correr en Docker con las mismas versiones (instrucciones dentro del `Dockerfile`).

Los datasets se leen de `../04_datasets/` (ver `datasets/README.md`). Los recortes y embeddings
se guardan en `.cache/`. Si se borra, se recalcula todo.

## Decisiones de método

- **Una sola métrica de distancia**, la de la app: distancia coseno = 1 − coseno. Misma persona si
  la distancia es menor o igual al umbral.
- **Protocolos oficiales** de LFW (`pairs.txt`) y CFP-FP (`Protocol/Split/FP`), sin pares inventados.
- **Recortes de referencia con SCRFD** para comparar extractores, porque da los 5 puntos que espera
  la plantilla ArcFace (nariz en la punta). Así la única variable es el extractor.
- **Face Landmarker como sustituto de ML Kit** en el PC (ver `modelos/ORIGEN.md`). Se toma la nariz
  en la base, como NOSE_BASE de ML Kit, para reproducir lo que hace la app.
- **Reglas de decisión escritas antes de ver resultados** (en `decisiones.py` y en el exp. 7), y
  calibración con datos separados: se elige en una mitad de las identidades y se reporta en la otra.
- **Sin Otsu ni otros umbrales por forma del histograma.** El umbral se fija por el error que se
  tolera (FPIR), como hacen NIST e ISO/IEC 19795.
- **Fallos de detección.** En los protocolos 1:1 la imagen sin rostro se reemplaza por su centro
  para no perder pares, y se reporta cuántas fueron. En la identificación simulada (exp. 4) esas
  imágenes no se usan como consulta, como haría la app.

## Archivos

```
final/
├── README.md              este archivo
├── requirements.txt       versiones exactas
├── modelos/               modelos usados + ORIGEN.md (fuente, versión, licencia, hash)
├── datasets/README.md     ficha de cada dataset
├── src/                   código común (rutas, detectores, alineación, extractores, métricas…)
├── experimentos/          un script por experimento + figuras.py
├── resultados/            JSON/CSV oficiales y logs
└── figuras/               figuras para el libro
```
