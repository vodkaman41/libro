"""Experimento 1c. ML Kit en WIDER FACE validación, con las mismas reglas que los otros detectores.

ML Kit funciona solo en Android, así que el autor lo corrió en el teléfono con una prueba
instrumentada (misma configuración que FaceDetector.kt de la app, salvo setMinFaceSize(0.10), el
valor por defecto de ML Kit, para que corra libre como los demás). La prueba dejó un CSV por modo en
resultados/: mlkit_wider_accurate.csv (el modo de la app) y mlkit_wider_fast.csv.

Este script los convierte al formato de las predicciones del experimento 1 (lista alineada con
wider.cargar(), un array (n, 5) por foto con x1, y1, x2, y2, puntaje) y los guarda en .cache, para
que rostros_grandes.py los evalúe igual que a SCRFD, BlazeFace y Haar Cascade. ML Kit no entrega
puntaje, así que todas sus detecciones llevan 1,0 y se usa su decisión por defecto, como Haar.
"""
import csv
import pickle
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
import numpy as np

import wider
from rutas import CACHE, RESULTADOS

MODOS = {"ML Kit accurate": "mlkit_wider_accurate.csv", "ML Kit fast": "mlkit_wider_fast.csv"}

datos = wider.cargar()
raiz = wider.IMAGENES
for nombre, archivo in MODOS.items():
    cajas = defaultdict(list)
    with open(RESULTADOS / archivo, encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            cajas[fila["imagen"]].append([float(fila[k]) for k in ("x1", "y1", "x2", "y2")] + [1.0])
    preds = [np.array(cajas.get(ruta.relative_to(raiz).as_posix(), []), dtype=float).reshape(-1, 5)
             for ruta, _, _ in datos]
    (CACHE / f"wider_{nombre.replace(' ', '_')}.pkl").write_bytes(pickle.dumps(preds))
    print(f"{nombre}: {sum(len(p) for p in preds)} detecciones en {sum(len(p) > 0 for p in preds)} fotos")
