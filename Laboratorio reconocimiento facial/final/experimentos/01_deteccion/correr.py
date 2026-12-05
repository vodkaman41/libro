"""Experimento 1. Comparación de detectores.

a) LFW (las 7 701 fotos del protocolo oficial, una persona centrada): % de fotos en que el detector encuentra el rostro
   central con su umbral de trabajo (0,5). Mide el caso fácil, parecido a una foto de frente.
b) WIDER FACE validación (3 226 fotos, escenas reales): AP oficial por dificultad Easy/Medium/Hard.
   Aquí los detectores corren con umbral bajo (0,02) para trazar la curva completa.

Face Landmarker solo entra en (a): en (b) su detector interno es el mismo BlazeFace short-range.
Salida: resultados/01_deteccion.json y 01_deteccion_curvas.npz
"""
import json
import pickle
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
import cv2
import numpy as np
from tqdm import tqdm

import wider
from datos import lfw
from detectores import SCRFD, BlazeFace, FaceLandmarker, Haar
from rutas import CACHE, RESULTADOS


def central(dets, h, w):
    """¿Alguna detección contiene el centro de la foto? (en LFW la persona está centrada)."""
    return any(d.caja[0] <= w / 2 <= d.caja[2] and d.caja[1] <= h / 2 <= d.caja[3] for d in dets)


resultados = {"lfw": [], "wider": []}

# a) LFW
imagenes, _ = lfw()
for det in (SCRFD(0.5), BlazeFace("short_range", 0.5), BlazeFace("full_range", 0.5), Haar(), FaceLandmarker()):
    halladas = sum(central(det(img := cv2.imread(str(p))), *img.shape[:2]) for p in tqdm(imagenes, desc=f"LFW {det.nombre}"))
    resultados["lfw"].append({"detector": det.nombre, "imagenes": len(imagenes), "detectadas": int(halladas),
                              "tasa": halladas / len(imagenes)})
    print(resultados["lfw"][-1])

# b) WIDER FACE
datos = wider.cargar()
curvas = {}
for det in (SCRFD(0.02), BlazeFace("short_range", 0.02), BlazeFace("full_range", 0.02), Haar()):
    cache = CACHE / f"wider_{det.nombre.replace(' ', '_')}.pkl"
    if cache.exists():
        preds = pickle.loads(cache.read_bytes())
    else:
        preds = []
        for ruta, _, _ in tqdm(datos, desc=f"WIDER {det.nombre}"):
            ds = det(cv2.imread(str(ruta)))
            preds.append(np.array([[*d.caja, d.puntaje] for d in ds]).reshape(-1, 5))
        cache.write_bytes(pickle.dumps(preds))
    fila = {"detector": det.nombre}
    for dif in ("easy", "medium", "hard"):
        a, p, r = wider.ap(preds, datos, dif)
        fila[f"ap_{dif}"] = a
        curvas[f"{det.nombre}|{dif}|precision"], curvas[f"{det.nombre}|{dif}|recall"] = p, r
    resultados["wider"].append(fila)
    print(fila)

(RESULTADOS / "01_deteccion.json").write_text(json.dumps(resultados, indent=2, ensure_ascii=False), encoding="utf-8")
np.savez_compressed(RESULTADOS / "01_deteccion_curvas.npz", **curvas)
