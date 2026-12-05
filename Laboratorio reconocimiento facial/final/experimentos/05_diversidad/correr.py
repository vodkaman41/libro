"""Experimento 5. Revisión del flujo básico por grupo demográfico (FairFace y LFW con atributos).

a) Detección por grupo (FairFace validación, 10 954 fotos, 7 grupos): % de fotos con rostro y con
   los 5 puntos, y % que además pasa el filtro de pose y ojos.
b) Falsas aceptaciones por grupo (FairFace validación, adultos de 20 años o más): todos los pares de
   personas distintas dentro de cada grupo, con los umbrales que trae la app y con un umbral común
   que da FAR = 0,1 % en el total.
c) Falsos rechazos por grupo (LFW + atributos de Kumar et al.): pares de la misma persona (hasta 10
   fotos por persona), agrupados por el grupo mayoritario de sus fotos.
La configuración final se elige en el experimento 7, que usa el peor grupo de FairFace en su regla.
Salida: resultados/05_diversidad.json
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
import numpy as np
import pandas as pd

import flujo
from datos import grupo_lfw
from identificacion import UMBRALES_APP
from recortes import recortar
from rutas import FAIRFACE, LFW, RESULTADOS
from verificacion import embeddings

ADULTOS = {"20-29", "30-39", "40-49", "50-59", "60-69", "more than 70"}
det = flujo.detector()
etq = f"{flujo.ETQ_DETECTOR}_{flujo.METODO}_{flujo.ETQ_EXTRACTOR}"

ff = pd.read_csv(FAIRFACE / "fairface_label_val.csv")
rec, ok, extra = recortar([FAIRFACE / f for f in ff["file"]], det, f"FairFaceVal_{flujo.ETQ_DETECTOR}", flujo.METODO)
filtro = np.array([flujo.pasa_filtro(e) for e in extra])
tabla = pd.DataFrame({"grupo": ff["race"], "genero": ff["gender"], "ok": ok, "filtro": filtro})
salida = {"flujo": flujo.NOMBRE, "deteccion": {
    "por_grupo": tabla.groupby("grupo")[["ok", "filtro"]].mean().to_dict("index"),
    "por_genero": tabla.groupby("genero")[["ok", "filtro"]].mean().to_dict("index"),
    "n_por_grupo": tabla.groupby("grupo").size().to_dict()}}

emb = embeddings(rec, flujo.extractor(), f"FairFaceVal_{etq}")
adulto = ff["age"].isin(ADULTOS).to_numpy() & ok
dist = {}
for g in sorted(ff["race"].unique()):
    e = emb[adulto & (ff["race"] == g).to_numpy()]
    dist[g] = (1 - e @ e.T)[np.triu_indices(len(e), 1)]
u_comun = float(np.quantile(np.concatenate(list(dist.values())), 1e-3))
salida["falsas_aceptaciones"] = {"umbral_far_0.1%_total": u_comun, "por_grupo": {
    g: {"pares": int(len(d)), **{f"far_{p}": float((d <= u).mean()) for p, u in UMBRALES_APP.items()},
        "far_umbral_comun": float((d <= u_comun).mean())} for g, d in dist.items()}}

lfw_img = sorted(LFW.glob("*/*.jpg"))
lfw_persona = np.array([p.parent.name for p in lfw_img])
g_img = grupo_lfw()
g_persona = (pd.DataFrame({"p": lfw_persona, "g": [g_img.get(p) for p in lfw_img]}).dropna()
             .groupby("p")["g"].agg(lambda s: s.mode().iloc[0]).to_dict())
rec_l, ok_l, _ = recortar(lfw_img, det, f"LFWtodo_{flujo.ETQ_DETECTOR}", flujo.METODO)
emb_l = embeddings(rec_l, flujo.extractor(), f"LFWtodo_{etq}")
filas = {}
for g in ("White", "Black", "Asian", "Indian"):
    dists = []
    for p in [p for p, gg in g_persona.items() if gg == g]:
        idx = np.where((lfw_persona == p) & ok_l)[0][:10]  # máximo 10 fotos por persona
        if len(idx) >= 2:
            e = emb_l[idx]
            dists.append((1 - e @ e.T)[np.triu_indices(len(idx), 1)])
    d = np.concatenate(dists) if dists else np.array([])
    filas[g] = {"personas": len(dists), "pares": int(len(d)),
                **{f"tar_{p}": float((d <= u).mean()) if len(d) else None for p, u in UMBRALES_APP.items()},
                "tar_umbral_comun": float((d <= u_comun).mean()) if len(d) else None}
salida["falsos_rechazos"] = filas
print(json.dumps(salida, indent=1, ensure_ascii=False)[:2500])

(RESULTADOS / "05_diversidad.json").write_text(json.dumps(salida, indent=2, ensure_ascii=False), encoding="utf-8")
