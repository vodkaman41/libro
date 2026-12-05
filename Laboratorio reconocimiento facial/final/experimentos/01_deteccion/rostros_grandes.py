"""Experimento 1b. ¿Basta un detector ligero para el caso de uso de la app?

La app solo procesa rostros que ocupan al menos el 20 % del ancho de la imagen
(FRACCION_MINIMA_ROSTRO = 0,20 en ConfiguracionProducto.kt, pasada a setMinFaceSize de ML Kit).
Aquí se recalcula, en WIDER FACE validación, contando solo los rostros de al menos 10 % y 20 % del
ancho de la foto (los más pequeños se ignoran, no cuentan ni como acierto ni como error):
  - AP oficial (IoU >= 0,5) y la curva de precisión-recall;
  - precisión, recall y F1 en el umbral de trabajo de cada detector (0,5 para SCRFD y BlazeFace;
    Haar Cascade no tiene puntaje calibrado y se usa con su decisión por defecto).
Son las métricas de detección más usadas en los antecedentes y en las tesis del mismo director.

Reutiliza las predicciones del experimento 1 (.cache/wider_*.pkl).
Salida: resultados/01b_rostros_grandes.json y 01b_rostros_grandes_curvas.npz
"""
import json
import pickle
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
import numpy as np
from PIL import Image

import wider
from rutas import CACHE, RESULTADOS

UMBRAL_TRABAJO = {"SCRFD-500M": 0.5, "BlazeFace short-range": 0.5, "BlazeFace full-range": 0.5, "Haar Cascade": -np.inf}
# ML Kit (experimento 1c, mlkit.py) no tiene puntaje: decisión por defecto, como Haar Cascade.
UMBRAL_TRABAJO.update({"ML Kit accurate": -np.inf, "ML Kit fast": -np.inf})

datos = wider.cargar()
anchos = [Image.open(r).size[0] for r, _, _ in datos]
salida, curvas = [], {}
for nombre, u in UMBRAL_TRABAJO.items():
    preds = pickle.loads((CACHE / f"wider_{nombre.replace(' ', '_')}.pkl").read_bytes())
    fila = {"detector": nombre, "umbral_trabajo": None if np.isinf(u) else u}
    for f in (0.10, 0.20):
        ap, prec, rec = wider.ap(preds, datos, "hard", fraccion_min=f, anchos=anchos)
        fila[f"ap_rostros_>={f:.0%}"] = ap
        fila[f"en_umbral_>={f:.0%}"] = wider.pr_en_umbral(preds, datos, u, fraccion_min=f, anchos=anchos)
        curvas[f"{nombre}|{f:.0%}|precision"], curvas[f"{nombre}|{f:.0%}|recall"] = prec, rec
    fila["en_umbral_todos"] = wider.pr_en_umbral(preds, datos, u)
    salida.append(fila); print(json.dumps(fila, ensure_ascii=False), flush=True)

(RESULTADOS / "01b_rostros_grandes.json").write_text(json.dumps(salida, indent=2, ensure_ascii=False), encoding="utf-8")
np.savez_compressed(RESULTADOS / "01b_rostros_grandes_curvas.npz", **curvas)
