"""Experimento 5b. Revisión por grupo de los tres extractores (FairFace validación).

FairFace no tiene varias fotografías por persona, así que solo permite medir falsas aceptaciones:
pares de dos personas distintas del MISMO grupo (solo adultos de 20 años o más). Para cada extractor
se fija un umbral común que acepta por error el 0,1 % de esos pares en el total de los grupos, y se
reporta qué proporción acepta en cada grupo. Así los tres extractores se comparan con el mismo nivel
de error global, y lo que cambia es qué tan parejo es ese error entre grupos.

Misma detección (SCRFD) y alineación estándar que el experimento 2.
Salida: resultados/05b_diversidad_extractores.json
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
import numpy as np
import pandas as pd

from detectores import SCRFD
from extractores import EXTRACTORES_LAB
from recortes import recortar
from rutas import FAIRFACE, RESULTADOS
from verificacion import embeddings

ADULTOS = {"20-29", "30-39", "40-49", "50-59", "60-69", "more than 70"}
FAR_GLOBAL = 1e-3

ff = pd.read_csv(FAIRFACE / "fairface_label_val.csv")
rec, ok, _ = recortar([FAIRFACE / f for f in ff["file"]], SCRFD(), "FairFaceVal_scrfd")
adulto = ff["age"].isin(ADULTOS).to_numpy() & ok
grupos = sorted(ff["race"].unique())
salida = {"far_global": FAR_GLOBAL, "deteccion_scrfd_por_grupo": {
    g: float(ok[(ff["race"] == g).to_numpy()].mean()) for g in grupos}, "extractores": {}}

for nombre, fabrica in EXTRACTORES_LAB.items():
    emb = embeddings(rec, fabrica(), f"FairFaceVal_scrfd_estandar_{nombre}")
    dist = {}
    for g in grupos:
        e = emb[adulto & (ff["race"] == g).to_numpy()]
        dist[g] = (1 - e @ e.T)[np.triu_indices(len(e), 1)]
    u = float(np.quantile(np.concatenate(list(dist.values())), FAR_GLOBAL))
    far = {g: float((d <= u).mean()) for g, d in dist.items()}
    salida["extractores"][nombre] = {"umbral": u, "far_por_grupo": far, "pares_por_grupo": {g: int(len(d)) for g, d in dist.items()},
                                     "razon_max_min": max(far.values()) / max(min(far.values()), 1e-12)}
    print(nombre, f"umbral={u:.3f}", {g: round(100 * v, 3) for g, v in far.items()},
          f"razón={salida['extractores'][nombre]['razon_max_min']:.1f}", flush=True)

(RESULTADOS / "05b_diversidad_extractores.json").write_text(json.dumps(salida, indent=2, ensure_ascii=False), encoding="utf-8")
