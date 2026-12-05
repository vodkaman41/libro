# Decisiones del laboratorio

Generado por `experimentos/decisiones.py`. No editar a mano.

## Detector

### Paso 1. Requisitos de la app

| Detector | Sin INTERNET | 5 puntos | Ángulos de cabeza | Ojos abiertos | ID de seguimiento | Cumple todo |
|---|---|---|---|---|---|---|
| SCRFD-500M | sí | sí | no | no | no | **no** |
| BlazeFace short-range | sí | no | no | no | no | **no** |
| BlazeFace full-range | sí | no | no | no | no | **no** |
| Haar Cascade | sí | no | no | no | no | **no** |
| Face Landmarker | sí | sí | sí | sí | no | **no** |
| ML Kit (app) | sí | sí | sí | sí | sí | **sí** |

### Paso 2. Precisión y eficiencia de los que se pueden medir en el PC

| Detector | LFW detectados | WIDER Fácil/Media/Difícil | WIDER rostros ≥ 20 % del ancho | Tamaño | Latencia LFW / WIDER (1 hilo) |
|---|---|---|---|---|---|
| SCRFD-500M | 99,6 % | 91 / 88 / 69 | 98,2 % | 2,41 MB | 19,2 / 19,6 ms |
| BlazeFace short-range | 100,0 % | 16 / 9 / 4 | 89,6 % | 0,22 MB | 1,6 / 5,1 ms |
| BlazeFace full-range | 97,4 % | 44 / 25 / 10 | 80,2 % | 1,03 MB | 5,1 / 9,7 ms |
| Haar Cascade | 99,2 % | 43 / 37 / 18 | 60,7 % | 0,89 MB | 34,2 / 553,0 ms |
| Face Landmarker | 99,3 % | no aplica | — | 3,58 MB | 13,8 / 12,3 ms |

**Decisión.** ML Kit es el único que cumple los cinco requisitos. Desde el 2026-10-29 los experimentos 4, 5 y 7 usan sus detecciones reales en el teléfono (resultados/mlkit_*.csv), que reemplazaron a Face Landmarker como referencia.

## Extractor

| Extractor | LFW exactitud | CFP-FP exactitud | CFP-FP TAR a FAR 0,1 % (IC 95 %) | Tamaño | Latencia (1 hilo) | Ejecutable en el teléfono |
|---|---|---|---|---|---|---|
| MobileFaceNet | 99,53 % | 97,74 % | 92,3 % (89,9 % a 94,5 %) | 13,0 MB | 15,0 ms | sí, Convertido y verificado (exp. 3) |
| EdgeFace-XS | 99,73 % | 97,21 % | 91,8 % (90,4 % a 93,3 %) | 7,0 MB | 5,3 ms | no, onnx2tf falló al convertirlo (mayo de 2026) |
| GhostFaceNet V1 | 99,73 % | 97,61 % | 91,5 % (90,2 % a 93,7 %) | 8,1 MB | 31,4 ms | sí, en principio, Modelo Keras, convertible con TensorFlow; no se probó |

**Decisión.** MobileFaceNet. Entre los ejecutables en el teléfono es el de mayor TAR en CFP-FP. EdgeFace-XS, GhostFaceNet V1 cae(n) dentro de su intervalo de confianza, así que la precisión es equivalente; EdgeFace-XS sería la opción más liviana si se lograra convertir.

## Configuración de decisión del flujo básico

Regla: max TPIR con FPIR <= 1% en LFW y en cada grupo de FairFace. Cifras en la mitad de prueba.

| Configuración | Umbral | Margen | Registrado reconocido (TPIR) | Registrado como desconocido | Otro nombre | Extraño con nombre (FPIR) | FPIR peor grupo |
|---|---|---|---|---|---|---|---|
| Elegida | 0,67 | 20 % | 99,7 % | 0,3 % | 0,00 % | 0,02 % | 0,62 % |
| Original, Equilibrada | 0,84 | 10 % | 100,0 % | 0,0 % | 0,00 % | 5,89 % | 14,27 % |
| Original, Estricta | 0,70 | 10 % | 99,8 % | 0,2 % | 0,00 % | 0,05 % | 2,44 % |

Fotos de registro (configuración elegida): 1 → TPIR 98,5 %, FPIR 0,01 %, 3 → TPIR 99,7 %, FPIR 0,02 %, 5 → TPIR 99,9 %, FPIR 0,01 %

## Sesgo por grupo demográfico (FairFace, falsas aceptaciones dentro de cada grupo)

| Umbral | FAR mínimo (grupo) | FAR máximo (grupo) | Razón máx./mín. | Desviación estándar entre grupos |
|---|---|---|---|---|
| 0,84 | 3,45 % (White) | 9,98 % (Southeast Asian) | 2,9 | 2,27 % |
| 0,70 | 0,05 % (White) | 0,30 % (Southeast Asian) | 5,8 | 0,08 % |
| común (0,685) | 0,04 % (White) | 0,19 % (Southeast Asian) | 4,7 | 0,05 % |

Con la configuración elegida (exp. 7, mitad de prueba): FPIR de 0,44 % (East Asian) a 0,62 % (Southeast Asian), razón 1,4, desviación estándar 0,06 %
