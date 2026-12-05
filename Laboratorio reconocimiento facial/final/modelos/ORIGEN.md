# Origen de los modelos

Cada archivo de esta carpeta, de dónde salió y cómo se verificó. Los hashes son SHA-256 calculados
el 2026-10-25.

## Lo que usa la app (DimeQuién)

| Etapa | Componente | Origen |
|---|---|---|
| Detección | ML Kit Face Detection `com.google.mlkit:face-detection:16.1.7` | Variante **empaquetada**, el modelo va dentro del APK (unos 6,9 MB) y no se descarga nada. Google **no publica la arquitectura** (developers.google.com/ml-kit/vision/face-detection/android). Modo, puntos, clasificación y seguimiento activos (`FaceDetector.kt`) |
| Alineación | Plantilla ArcFace de 5 puntos, OpenCV 4.10.0, `estimateAffinePartial2D` + `warpAffine` a 112×112 | `FaceAligner.kt`. Usa ojos, **base** de la nariz (NOSE_BASE) y comisuras de ML Kit |
| Extracción | `mobilefacenet_app_float16.tflite` (copia de `android/.../assets/mobilefacenet.tflite`) | Cadena completa abajo |
| Decisión | Distancia coseno, umbral 0,84 (Equilibrada) o 0,70 (Estricta), margen 10 % frente al segundo | `ParametrosCalibracion.kt`, `IdentityMatcher.kt` |

### Cadena del extractor de la app

```
InsightFace, paquete buffalo_sc, archivo w600k_mbf.onnx
  arquitectura MobileFaceNet (MBF), entrenada con WebFace600K, repo deepinsight/insightface (MIT)
  descargado automáticamente por insightface.app.FaceAnalysis("buffalo_sc")
      │
      ├─ mobilefacenet_w600k_mbf.onnx             9CC6E4A7…EB4F  (evaluado en el laboratorio)
      └─ mobilefacenet_w600k_mbf_conversion.onnx  874BCBCE…B502  (entrada de la conversión)
           Los dos tienen los 138 tensores de pesos idénticos (diferencia máxima 0,0).
           Solo cambia la metadata (el primero declara "pytorch 1.8", el segundo nada).
      │
      ▼  02_laboratorio/conversion_tflite/01_descarga_y_conversion_tflite.ipynb
         onnx2tf 1.28.8 → SavedModel → TFLite float16
      ▼
mobilefacenet_app_float16.tflite   9C815BEC…D967  == assets/mobilefacenet.tflite de la app
```

La conversión solo dejó verificado el float32 (similitud 1,0 frente al ONNX). El float16 que usa
la app se verifica en el experimento 3.

**Orden de canales.** InsightFace pasa la imagen al modelo en RGB
(`insightface/model_zoo/arcface_onnx.py`, `get_feat`: `cv2.dnn.blobFromImages(..., swapRB=True)`,
verificado en el código fuente el 2026-10-25). La app (`TensorPreprocessing.kt`) escribe los
canales en orden B, G, R. El experimento 3 mide el efecto. Diferencia menor: InsightFace usa
(x − 127,5) / 127,5 y la app y este laboratorio usan (x − 127,5) / 128.

## Extractores comparados en el laboratorio

| Archivo | Modelo | Fuente exacta | Entrenamiento | Paper | Licencia | SHA-256 |
|---|---|---|---|---|---|---|
| `mobilefacenet_w600k_mbf.onnx` | MobileFaceNet (MBF) | InsightFace `buffalo_sc` | WebFace600K | Chen et al. 2018 (arquitectura); InsightFace (pesos) | Código MIT. **Pesos solo para investigación no comercial** ("ALL models are available for non-commercial research purposes only", model_zoo de InsightFace, verificado 2026-10-26) | `9CC6E4A75F0E2BF0B1AED94578F144D15175F357BDC05E815E5C4A02B319EB4F` |
| `edgeface_xs.onnx` | EdgeFace-XS (γ=0,6) | `torch.hub.load("otroshi/edgeface", "edgeface_xs_gamma_06")`, exportado a ONNX opset 11 | WebFace12M y WebFace4M, subconjuntos de WebFace260M (paper, §3.4 "Training details") | George et al. 2024, IEEE T-BIOM | BSD 3-Clause (repo) | `D5B52D32DDC4DA1246D1707788171B31517ABA007FE41DAAA8E1273E8A276CE0` |
| `ghostfacenet_v1.onnx` | GhostFaceNet V1, W1.3 S1, ArcFace | github.com/HamadYA/GhostFaceNets/releases/download/v1.2/GhostFaceNet_W1.3_S1_ArcFace.h5, convertido con tf2onnx opset 11 | MS1MV3 (tabla del README) | Alansari et al. 2023, IEEE Access 11 | MIT | `005E4EDBD9E7314B4D40E2589D5352A9A2C36C4259984D75F16F56A04C4F87C1` |

Datos que reporta cada autor (no son del laboratorio): EdgeFace-XS γ=0,6 tiene 1,77 M de
parámetros y 154 MFLOPs, LFW 99,73 %, CFP-FP 94,71 %. GhostFaceNetV1-1.3-1 (A) reporta LFW
99,73 % y CFP-FP 96,83 %.

Preprocesamiento (entrada 112×112):

| Modelo | Canales | Disposición | Normalización |
|---|---|---|---|
| MobileFaceNet | RGB | NCHW | (x − 127,5) / 128 |
| EdgeFace-XS | RGB | NCHW | (x / 255 − 0,5) / 0,5 |
| GhostFaceNet V1 | RGB | NHWC | (x − 127,5) / 128 |

## Detectores comparados en el laboratorio

| Archivo | Modelo | Fuente exacta | Paper | Salidas | SHA-256 |
|---|---|---|---|---|---|
| `scrfd_500m.onnx` | SCRFD-500M con puntos (`det_500m` de `buffalo_sc`) | InsightFace `buffalo_sc` | Guo et al. 2022, ICLR | Caja + 5 puntos (ojos, punta de nariz, comisuras) | `5E4447F50245BBD7966BD6C0FA52938C61474A04EC7DEF48753668A9D8B4EA3A` |
| `blaze_face_short_range.tflite` | BlazeFace short-range, float16, v1 | storage.googleapis.com/mediapipe-models/face_detector/blaze_face_short_range/float16/1/ | Bazarevsky et al. 2019, CVPR Workshop CV4ARVR | Caja + 6 puntos | `B4578F35940BF5A1A655214A1CCE5CAB13EBA73C1297CD78E1A04C2380B0152F` |
| `blaze_face_full_range.tflite` | BlazeFace full-range, float16 | storage.googleapis.com/mediapipe-models/face_detector/blaze_face_full_range/float16/latest/ | Igual | Caja + 6 puntos | `3698B18F063835BC609069EF052228FBE86D9C9A6DC8DCB7C7C2D69AED2B181B` |
| (paquete OpenCV) | Haar Cascade `haarcascade_frontalface_default.xml` | opencv-python 4.10.0.84 | Viola y Jones 2001 | Solo caja | — |

**Nota sobre BlazeFace full-range.** La API Tasks de MediaPipe 0.10.14 (`FaceDetector`) falla con
este archivo porque trae fijas las anclas de short-range. En el laboratorio se ejecuta con la API
clásica `mp.solutions.face_detection` (`model_selection=1`), que usa el modelo full-range incluido
en el paquete `mediapipe`. El `.tflite` descargado queda aquí solo como referencia.

## Sustituto de ML Kit en el PC

| Archivo | Modelo | Fuente exacta | SHA-256 |
|---|---|---|---|
| `face_landmarker.task` | MediaPipe Face Landmarker, float16, v1. Contiene BlazeFace short-range + FaceMesh-V2 (478 puntos 3D) + modelo de blendshapes (52) | storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/ | `64184E229B263107BC2B804C6625DB1341FF2BB731874B0BCC2FE6544E0BC9FF` |

**Por qué este y no BlazeFace solo.** Entrega lo mismo que la app toma de ML Kit: los 5 puntos de
la alineación, los ángulos de la cabeza (desde la matriz de transformación facial) y la apertura de
ojos (blendshapes `eyeBlinkLeft/Right`). No entrega un ID de seguimiento por rostro, lo que no
importa en el laboratorio porque se trabaja con fotos sueltas.

Puntos de la malla que se usan (`src/detectores.py`): centros de iris 468 y 473, comisuras 61 y
291, nariz 2 (base, como NOSE_BASE de ML Kit) o 1 (punta, como espera la plantilla ArcFace).
