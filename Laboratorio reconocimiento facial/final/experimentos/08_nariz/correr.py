"""Experimento 8. ¿Importa alinear con la base de la nariz en vez de la punta?

La plantilla ArcFace de los extractores usa la punta de la nariz. ML Kit, el detector de la app, no
la entrega: da NOSE_BASE, la base de la nariz, y la app la usa en ese lugar (FaceDetector.kt).
ML Kit no da los dos puntos, así que el efecto se mide con MediaPipe Face Landmarker, que sí da
ambos (malla de 478 puntos: 1 = punta, 2 = base). Mismo flujo que el resto (alineación estándar,
MobileFaceNet TFLite fp16 RGB), protocolo oficial de LFW y CFP-FP; solo cambia el punto de la nariz.
Salida: resultados/08_nariz.json
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
import extractores as ex
from detectores import NARIZ_BASE, NARIZ_PUNTA, FaceLandmarker
from rutas import RESULTADOS
from verificacion import evaluar

salida = []
for etq, nariz in (("landmarker_punta", NARIZ_PUNTA), ("landmarker_base", NARIZ_BASE)):
    det = FaceLandmarker(nariz=nariz)
    for protocolo in ("LFW", "CFP-FP"):
        res, _ = evaluar(protocolo, det, etq, ex.mobilefacenet_app(rgb=True), "TFLite fp16 RGB")
        res["nariz"] = "punta" if nariz == NARIZ_PUNTA else "base"
        salida.append(res)
        print(f"{protocolo:7s} nariz={res['nariz']:5s} exactitud={res['exactitud_10f']:.4f} "
              f"TAR@FAR=0,1%={res['tar@far=0.001']:.4f} IC={res['tar@far=0.001_ic95']}", flush=True)

(RESULTADOS / "08_nariz.json").write_text(json.dumps(salida, indent=2, ensure_ascii=False), encoding="utf-8")
