"""Experimento 3. El modelo que va al teléfono y dos errores de integración de la app.

a) Fidelidad de la conversión: el .tflite float16 de la app frente al ONNX original, sobre los mismos
   recortes (similitud coseno entre embeddings y exactitud con protocolo oficial).
b) Errores de integración encontrados en android/ (la app actual), medidos uno por uno sobre el
   flujo básico (recortes SCRFD, .tflite float16):
     - Orden de colores: TensorPreprocessing.kt entrega B, G, R; el modelo espera R, G, B.
     - Alineación: FaceAligner.kt usa estimateAffinePartial2D con RANSAC (3 px), que en perfiles
       descarta puntos; el estándar es mínimos cuadrados con los 5 puntos.
Salida: resultados/03_modelo_app.json
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
import numpy as np

import extractores as ex
from datos import PROTOCOLOS
from detectores import SCRFD
from recortes import recortar
from rutas import RESULTADOS
from verificacion import embeddings, evaluar

detector = SCRFD()
salida = {"fidelidad": {}, "integracion": []}

# a) Fidelidad ONNX frente a TFLite float16 (alineación estándar, RGB)
for protocolo in ("LFW", "CFP-FP"):
    imagenes, _ = PROTOCOLOS[protocolo]()
    rec, _, _ = recortar(imagenes, detector, f"{protocolo}_scrfd")
    e_onnx = embeddings(rec, ex.mobilefacenet(rgb=True), f"{protocolo}_scrfd_estandar_MobileFaceNet")
    e_tfl = embeddings(rec, ex.mobilefacenet_app(rgb=True), f"{protocolo}_scrfd_estandar_TFLite fp16 RGB")
    s = np.sum(e_onnx * e_tfl, axis=1)
    r_onnx, _ = evaluar(protocolo, detector, "scrfd", ex.mobilefacenet(rgb=True), "MobileFaceNet")
    r_tfl, _ = evaluar(protocolo, detector, "scrfd", ex.mobilefacenet_app(rgb=True), "TFLite fp16 RGB")
    salida["fidelidad"][protocolo] = {"coseno_min": float(s.min()), "coseno_medio": float(s.mean()),
                                     "exactitud_onnx": r_onnx["exactitud_10f"], "exactitud_tflite": r_tfl["exactitud_10f"]}
    print(protocolo, salida["fidelidad"][protocolo], flush=True)

# b) Errores de integración, uno por uno y juntos
casos = [("Flujo básico", "estandar", True), ("Orden de colores de la app", "estandar", False),
         ("Alineación de la app", "app", True), ("Los dos, como la app actual", "app", False)]
curvas = {}
for protocolo in ("LFW", "CFP-FP"):
    for nombre, metodo, rgb in casos:
        res, c = evaluar(protocolo, detector, "scrfd", ex.mobilefacenet_app(rgb=rgb),
                         f"TFLite fp16 {'RGB' if rgb else 'BGR'}", metodo)
        res["caso"] = nombre
        salida["integracion"].append(res)
        curvas.update({f"{protocolo}|{nombre}|{k}": v for k, v in c.items()})
        print(f"{protocolo:7s} {nombre:28s} exactitud={res['exactitud_10f']:.4f} TAR@FAR=1e-3={res['tar@far=0.001']:.4f}", flush=True)

(RESULTADOS / "03_modelo_app.json").write_text(json.dumps(salida, indent=2, ensure_ascii=False), encoding="utf-8")
np.savez_compressed(RESULTADOS / "03_modelo_app_curvas.npz", **curvas)
