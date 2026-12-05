"""El flujo básico de reconocimiento facial que el laboratorio calibra (experimentos 4, 5 y 7).

Detector: ML Kit, el de la app, con las detecciones que el autor corrió en el teléfono sobre LFW y
FairFace (resultados/mlkit_lfw.csv y mlkit_fairface.csv). Da 5 puntos con la base de la nariz
(NOSE_BASE), la pose y la apertura de ojos. Hasta el 2026-10-29 el flujo usaba MediaPipe Face
Landmarker con la punta de la nariz como sustituto; esos resultados quedaron en resultados/*.landmarker.*.
CFP-FP no se corrió en el teléfono, así que con ML Kit las partes de CFP-FP de los experimentos 4 y 7
se omiten (PROTOCOLOS).
Alineación: estándar (mínimos cuadrados con los 5 puntos).
Extractor: el elegido en el experimento 2, en el formato que lleva el teléfono (TFLite float16),
con los canales en el orden que espera el modelo (R, G, B).

Filtro de calidad: los límites de PoseFilter.kt (giro < 30°, inclinación < 20°, rotación < 25°,
ojos abiertos ≥ 0,4).
"""
import extractores as ex
from detectores import MLKit
from rutas import FAIRFACE, LFW, RESULTADOS

NOMBRE = "Flujo básico"
ETQ_DETECTOR = "mlkit"
METODO = "estandar"
ETQ_EXTRACTOR = "TFLite fp16 RGB"
PROTOCOLOS = ("LFW",)
YAW, PITCH, ROLL, OJO_ABIERTO = 30, 20, 25, 0.4


def detector():
    return MLKit([(RESULTADOS / "mlkit_lfw.csv", LFW), (RESULTADOS / "mlkit_fairface.csv", FAIRFACE)])


def extractor():
    return ex.mobilefacenet_app(rgb=True)


def pasa_filtro(extra, yaw=YAW):
    if extra is None:
        return False
    y, p, r = extra["pose"]
    return abs(y) < yaw and abs(p) < PITCH and abs(r) < ROLL and 1 - max(extra["parpadeo"]) >= OJO_ABIERTO
