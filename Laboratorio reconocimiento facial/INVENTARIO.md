# Inventario — Laboratorio reconocimiento facial

## Limpieza del 2026-11-03 (manda sobre lo de abajo)

- `02_laboratorio/`, `archivo/` y `03_app_android/` (vacía) ya no están aquí. Se comprimieron en
  `C:\Users\diego\Documents\respaldo_laboratorio_viejo_2026-11-03.zip` (2,13 GB, 34 475 archivos,
  verificado con CRC antes de borrar). Para recuperarlos, descomprimir ese zip en esta carpeta.
- `04_datasets/wider_face/WIDER_train` y `WIDER_test` se borraron (3,2 GB): el laboratorio solo usa
  `WIDER_val`. Se descargan de nuevo del sitio oficial de WIDER FACE si hicieran falta.
- `final/.cache`: se borraron los recortes y embeddings de MediaPipe Face Landmarker y los de nombres
  antiguos (5,4 GB). Todo lo que leen los scripts actuales se conservó; lo borrado se regenera
  corriendo el experimento correspondiente.
- El laboratorio vigente es `final/`. `01_libro/`, `05_modelos/` y `06_referencias/` siguen aquí.

Revisado el 2026-10-25 y reorganizado ese mismo día. Solo se movieron cosas, no se borró nada
(se contaron 186 359 archivos antes y después).

## Estructura actual

```
Laboratorio reconocimiento facial/
├── 01_libro/            tabla de contenido, manual de estilo, anteproyecto, docs de alineación
├── 02_laboratorio/      laboratorio principal (may–jun 2026), antes "xxxxx/laboratorio_deteccion" (y antes "deteccion/")
│   └── historico/
│       ├── detector/    benchmark de detectores (abr 2026)
│       └── TG/          pipeline "Fase A" SCRFD + MobileFaceNet (abr 2026)
├── 03_app_android/      VACÍA: falta traer aquí el repo de la app
├── 04_datasets/
│   ├── lfw/             LFW (antes detector/data/lfw_raw)
│   └── wider_face/      WIDER FACE (antes detector/datos_2)
├── 05_modelos/          copia de los modelos finales (onnx + tflite)
├── 06_referencias/      referencias/, curso vision artificial/, investigacion/
└── archivo/
    ├── validacion/              spike inicial de extractores (abr 2026)
    ├── pipeline_anterior_tg/    copia vieja de TG + face_pipeline_eval
    ├── duplicados/              notebooks/ (copia exacta)
    └── zips/                    xxxxx.zip (1,1 GB, respaldo)
```

**Ojo, rutas rotas a propósito:** `historico/detector` y `historico/TG` buscaban LFW/WIDER en
`data/lfw_raw` y `datos_2/`. Si alguna vez hay que volver a correrlos, apúntalos a `04_datasets/`.
Los docs de `01_libro/` hablan de `deteccion/`, que hoy es `02_laboratorio/`.

## Línea de tiempo

| Periodo | Carpeta | Qué fue |
|---|---|---|
| abr-2026 (6–13) | `archivo/validacion/` | Spike: 4 extractores (buffalo_sc, EdgeFace-XS, MixFaceNet, MobileFaceNet). Diario en `docs/diario_spike.md`. |
| abr-2026 (20–21) | `02_laboratorio/historico/TG/` | Fase A, umbrales adaptativos. Fuente de verdad: `rework/validacion_fase_a_mejorado.ipynb`. |
| abr-2026 (27–28) | `02_laboratorio/historico/detector/` | SCRFD vs BlazeFace vs Haar en LFW + WIDER. Reporte: `results/reporte_final_deteccion.pdf`. |
| may–jun 2026 | `02_laboratorio/` | 9 iteraciones de selección de extractor (execute → execute_v2 → evaluacion → execute_v3) + conversión a TFLite. |
| sep-2026 (6) | `01_libro/` | Documentos para escribir la tesis. |

## Por dónde empezar

1. **`01_libro/alineacion_libro_vs_laboratorio.md`**: reconstruye toda la historia del
   laboratorio, dice qué capítulo alimenta cada resultado y cierra con un checklist (§18).
2. `01_libro/alineacion_libro_vs_codigo.md`: lo mismo para la app Android.
3. `01_libro/Tabla de contenido.md`, `Manual_de_Estilo_y_Criterio_Academico.md`, `anteproyecto_ultima_version.pdf`.
4. Selección de extractor. **Pendiente decidir cuál es la corrida canónica** (§2 del doc de alineación):
   - `02_laboratorio/evaluacion/`: la más rigurosa (split congelado), pero P3b no guardó números a disco.
   - `02_laboratorio/execute_v3/output/`: la más reciente (MobileFaceNet, T=0.8551); deja abierta una pregunta de balanceo.
   - `02_laboratorio/informe_avance/`: la versión **ya entregada a los directores** (MobileFaceNet).
5. Detección (estable): `02_laboratorio/historico/detector/results/` + tabla §5 del doc de alineación.
6. `02_laboratorio/conversion_tflite/modelos_tflite/`: modelos convertidos para Android.

## Duplicados que quedan (confirmados por MD5)

- `05_modelos/` = copias de `historico/TG/modelos/`, `historico/detector/modelos/` y `conversion_tflite/modelos_tflite/`.
- `archivo/duplicados/notebooks/` (el notebook de conversión).
- `archivo/pipeline_anterior_tg/validate/` ≈ `historico/TG/`.
- `archivo/zips/xxxxx.zip` = respaldo de lo que hoy es `01_libro/` + `02_laboratorio/` + `archivo/pipeline_anterior_tg/`.

## Limpieza hecha (2026-10-25)

Enviado a la **Papelera de reciclaje** (se puede restaurar desde ahí): `datos_2_wider_face.zip`,
`archivo/validacion/venv/`, `historico/TG/env_validacion/`, `archivo/duplicados/lfw_raw_de_TG/`,
`pipeline_anterior_tg/validate/archive/lfw-funneled(.tgz)` y 22 carpetas `.ipynb_checkpoints/` y
`__pycache__/`. La carpeta pasó de 186 359 a 79 993 archivos.

Revisados y **conservados**:
- `02_laboratorio/execute_v3/docs/sdsd.md`: es el seguimiento del proyecto (marzo–junio). Conviene cambiarle el nombre.
- `02_laboratorio/execute_v3/docs/Untitled.md`: el prompt con el que se construyó execute_v3 (lo cita el doc de alineación).
- `execute_v3/03_calibracion copy.ipynb`: no es igual al original (es un borrador anterior, sin salidas).
- `02_laboratorio/archivo1111.pdf`: no se pudo saber qué tiene sin abrirlo; revísalo a mano.
- `archivo/zips/xxxxx.zip`: respaldo, se conserva por decisión propia.

## Lo que falta aquí

- **Dataset CFP-FP** (los docs lo ubican en `datasets/cfp-dataset/`).
- **La app Android** → `03_app_android/`.
