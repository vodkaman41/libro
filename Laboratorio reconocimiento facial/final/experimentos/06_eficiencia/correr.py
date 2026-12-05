"""Experimento 6. Eficiencia de detectores y extractores.

Para cada modelo: tamaño del archivo, número de parámetros (cuando el formato lo permite) y latencia
por imagen en la CPU del PC con UN solo hilo (mediana y percentil 90 de 200 corridas, tras 20 de
calentamiento). La latencia del PC no es la del teléfono, pero sirve para comparar modelos entre sí.

Detectores: sobre 200 fotos de LFW (250×250) y 200 de WIDER FACE (fotos grandes, ~1024 px).
Extractores: sobre recortes alineados de 112×112.
Salida: resultados/06_eficiencia.json
"""
import json
import os
import platform
import sys
import time
from pathlib import Path

os.environ["OMP_NUM_THREADS"] = "1"
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
import cv2
import numpy as np
import onnx
import onnxruntime as ort

import extractores as ex
import wider
from datos import lfw
from detectores import SCRFD, BlazeFace, FaceLandmarker, Haar
from rutas import MODELOS, RESULTADOS

cv2.setNumThreads(1)
CALENTAMIENTO, CORRIDAS = 20, 200


def cronometrar(fn, entradas):
    for x in entradas[:CALENTAMIENTO]:
        fn(x)
    t = []
    for x in entradas[:CORRIDAS]:
        t0 = time.perf_counter(); fn(x); t.append((time.perf_counter() - t0) * 1000)
    return {"mediana_ms": float(np.median(t)), "p90_ms": float(np.percentile(t, 90))}


def parametros_onnx(archivo):
    return int(sum(np.prod(i.dims) for i in onnx.load(str(MODELOS / archivo)).graph.initializer))


def un_hilo(extractor):
    """Rehace la sesión de onnxruntime con un solo hilo."""
    if hasattr(extractor, "sesion"):
        opc = ort.SessionOptions(); opc.intra_op_num_threads = 1; opc.inter_op_num_threads = 1; opc.log_severity_level = 3
        extractor.sesion = ort.InferenceSession(extractor.sesion._model_path, opc, providers=["CPUExecutionProvider"])
    return extractor


rng = np.random.default_rng(0)
imgs_lfw, _ = lfw()
lfw_muestra = [cv2.imread(str(imgs_lfw[i])) for i in rng.choice(len(imgs_lfw), CORRIDAS, replace=False)]
datos_w = wider.cargar()
wider_muestra = [cv2.imread(str(datos_w[i][0])) for i in rng.choice(len(datos_w), CORRIDAS, replace=False)]

salida = {"cpu": platform.processor(), "hilos": 1, "detectores": [], "extractores": []}

archivos_det = {"SCRFD-500M": "scrfd_500m.onnx", "BlazeFace short-range": "blaze_face_short_range.tflite",
                "BlazeFace full-range": "blaze_face_full_range.tflite", "Face Landmarker": "face_landmarker.task"}
for det in (SCRFD(), BlazeFace("short_range"), BlazeFace("full_range"), Haar(), FaceLandmarker()):
    if isinstance(det, SCRFD):
        opc = ort.SessionOptions(); opc.intra_op_num_threads = 1; opc.inter_op_num_threads = 1
        det.s = ort.InferenceSession(str(MODELOS / "scrfd_500m.onnx"), opc, providers=["CPUExecutionProvider"])
    archivo = archivos_det.get(det.nombre)
    fila = {"detector": det.nombre,
            "tamano_mb": (MODELOS / archivo).stat().st_size / 2**20 if archivo else
            Path(cv2.data.haarcascades, "haarcascade_frontalface_default.xml").stat().st_size / 2**20,
            "parametros": parametros_onnx(archivo) if archivo and archivo.endswith(".onnx") else None,
            "lfw": cronometrar(det, lfw_muestra), "wider": cronometrar(det, wider_muestra)}
    salida["detectores"].append(fila); print(fila)

recortes = np.stack([cv2.resize(x, (112, 112)) for x in lfw_muestra])
fabricas = {"MobileFaceNet": (ex.mobilefacenet, "mobilefacenet_w600k_mbf.onnx"),
            "EdgeFace-XS": (ex.edgeface_xs, "edgeface_xs.onnx"),
            "GhostFaceNet V1": (ex.ghostfacenet, "ghostfacenet_v1.onnx"),
            "MobileFaceNet app (TFLite fp16)": (lambda: ex.mobilefacenet_app(rgb=True), "mobilefacenet_app_float16.tflite")}
for nombre, (fab, archivo) in fabricas.items():
    e = un_hilo(fab())
    if hasattr(e, "interp"):
        import tensorflow as tf
        e.interp = tf.lite.Interpreter(model_path=str(MODELOS / archivo), num_threads=1); e.interp.allocate_tensors()
    fila = {"extractor": nombre, "tamano_mb": (MODELOS / archivo).stat().st_size / 2**20,
            "parametros": parametros_onnx(archivo) if archivo.endswith(".onnx") else None,
            "latencia": cronometrar(lambda x: e(x[None]), recortes)}
    salida["extractores"].append(fila); print(fila)

(RESULTADOS / "06_eficiencia.json").write_text(json.dumps(salida, indent=2, ensure_ascii=False), encoding="utf-8")
