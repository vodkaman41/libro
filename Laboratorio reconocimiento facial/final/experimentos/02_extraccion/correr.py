"""Experimento 2. Comparación de extractores con protocolo oficial.

Recortes de referencia hechos con SCRFD-500M (el mismo para los tres modelos), así la única
variable es el extractor. Salida: resultados/02_extraccion.json y curvas en 02_extraccion_curvas.npz
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
import numpy as np

from detectores import SCRFD
from extractores import EXTRACTORES_LAB
from rutas import RESULTADOS
from verificacion import evaluar

filas, curvas = [], {}
detector = SCRFD()
for protocolo in ("LFW", "CFP-FP"):
    for nombre, fabrica in EXTRACTORES_LAB.items():
        res, c = evaluar(protocolo, detector, "scrfd", fabrica(), nombre)
        filas.append(res)
        curvas.update({f"{protocolo}|{nombre}|{k}": v for k, v in c.items()})
        print(f"{protocolo:7s} {nombre:16s} exactitud={res['exactitud_10f']:.4f} TAR@FAR=1e-3={res['tar@far=0.001']:.4f} sin_rostro={res['imagenes_sin_rostro']}")

(RESULTADOS / "02_extraccion.json").write_text(json.dumps(filas, indent=2, ensure_ascii=False), encoding="utf-8")
np.savez_compressed(RESULTADOS / "02_extraccion_curvas.npz", **curvas)
