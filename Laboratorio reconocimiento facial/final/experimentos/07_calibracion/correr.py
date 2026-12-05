"""Experimento 7. Calibración de la decisión del flujo básico (src/flujo.py).

Regla fijada ANTES de ver resultados:
  Entre todas las combinaciones de umbral y margen, se descartan las que dejan que un extraño
  reciba un nombre (FPIR) más del 1 % de las veces, ya sea en LFW o en CUALQUIER grupo de FairFace.
  Entre las que quedan se elige la que más registrados reconoce con su nombre (TPIR).
  Empate: la de menor FPIR en el peor grupo.

Datos separados: las identidades de LFW y las fotos de FairFace se parten en dos mitades al azar
(semilla 0). La regla se aplica en la mitad de calibración y las cifras que se reportan salen de la
mitad de prueba.

Además, en la mitad de prueba y con la configuración elegida: curva de errores según el umbral,
fotos de registro (1, 3 o 5) y efecto del límite de giro del filtro de pose en CFP-FP y LFW.
Usa los recortes y embeddings en caché de los experimentos 4 y 5.
Salida: resultados/07_calibracion.json
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
import numpy as np
import pandas as pd

import flujo
import metricas as m
from datos import PROTOCOLOS
from identificacion import fpir_extranos, simular
from recortes import recortar
from rutas import FAIRFACE, LFW, RESULTADOS
from verificacion import embeddings

FPIR_MAX = 0.01
UMBRALES = np.round(np.arange(0.40, 1.001, 0.01), 2).tolist()
# 20 % y 25 % se agregaron el 2026-10-29: con hasta 15 % el elegido quedaba en el borde de la lista.
MARGENES = [0.0, 0.05, 0.10, 0.15, 0.20, 0.25]
ORIGINALES = {"Original, Equilibrada": (0.84, 0.10), "Original, Estricta": (0.70, 0.10)}
ADULTOS = {"20-29", "30-39", "40-49", "50-59", "60-69", "more than 70"}

det = flujo.detector()
etq = f"{flujo.ETQ_DETECTOR}_{flujo.METODO}_{flujo.ETQ_EXTRACTOR}"
rng = np.random.default_rng(0)

lfw_img = sorted(LFW.glob("*/*.jpg"))
lfw_persona = np.array([p.parent.name for p in lfw_img])
personas = rng.permutation(np.unique(lfw_persona))
mitad_cal = np.isin(lfw_persona, personas[: len(personas) // 2])
rec, ok, extra = recortar(lfw_img, det, f"LFWtodo_{flujo.ETQ_DETECTOR}", flujo.METODO)
emb = embeddings(rec, flujo.extractor(), f"LFWtodo_{etq}")
valido = ok & np.array([flujo.pasa_filtro(e) for e in extra])

ff = pd.read_csv(FAIRFACE / "fairface_label_val.csv")
ff_cal = rng.random(len(ff)) < 0.5
rec_f, ok_f, _ = recortar([FAIRFACE / f for f in ff["file"]], det, f"FairFaceVal_{flujo.ETQ_DETECTOR}", flujo.METODO)
emb_f = embeddings(rec_f, flujo.extractor(), f"FairFaceVal_{etq}")
adulto = ff["age"].isin(ADULTOS).to_numpy() & ok_f
grupos = sorted(ff["race"].unique())


def evaluar(mitad_lfw, mitad_ff, umbrales, margen, fotos=3):
    ide = simular(emb[mitad_lfw], lfw_persona[mitad_lfw], umbrales, valido=valido[mitad_lfw],
                  margen=margen, fotos_registro=fotos)
    por_grupo = {g: fpir_extranos(emb_f[adulto & mitad_ff & (ff["race"] == g).to_numpy()], umbrales, margen=margen)
                 for g in grupos}
    return {u: {**ide[u], "fpir_por_grupo": {g: por_grupo[g][u] for g in grupos},
                "fpir_peor_grupo": max(por_grupo[g][u] for g in grupos)} for u in ide}


candidatos = []
for margen in MARGENES:
    for u, r in evaluar(mitad_cal, ff_cal, UMBRALES, margen).items():
        if r["fpir"] <= FPIR_MAX and r["fpir_peor_grupo"] <= FPIR_MAX:
            candidatos.append((r["tpir"], -r["fpir_peor_grupo"], u, margen))
_, _, u_rec, m_rec = max(candidatos)
print(f"Elegida: umbral={u_rec} margen={m_rec}", flush=True)

# Exploración por margen: el mejor umbral que cumple la regla para cada margen (elegido en la mitad
# de calibración) y su resultado en la mitad de prueba. Muestra qué aporta el margen.
por_margen = {}
for margen in MARGENES:
    cand_m = [c for c in candidatos if c[3] == margen]
    if not cand_m:
        por_margen[str(margen)] = None
        continue
    _, _, u_m, _ = max(cand_m)
    r = evaluar(~mitad_cal, ~ff_cal, [u_m], margen)[round(u_m, 4)]
    por_margen[str(margen)] = {"umbral": u_m, "tpir": r["tpir"], "fnir": r["fnir"], "fpir": r["fpir"],
                               "fpir_peor_grupo": r["fpir_peor_grupo"]}
    print(f"   margen={margen:.2f} umbral={u_m} TPIR={r['tpir']:.4f} peor grupo={r['fpir_peor_grupo']:.4f}", flush=True)

configs = {"Elegida": (u_rec, m_rec), **ORIGINALES}
prueba = {c: evaluar(~mitad_cal, ~ff_cal, [u], mg)[round(u, 4)] | {"umbral": u, "margen": mg}
          for c, (u, mg) in configs.items()}
for c, r in prueba.items():
    print(f"   {c:24s} TPIR={r['tpir']:.4f} FNIR={r['fnir']:.4f} FPIR={r['fpir']:.4f} peor grupo={r['fpir_peor_grupo']:.4f}", flush=True)

curva = {str(u): {k: v for k, v in r.items() if k != "fpir_por_grupo"}
         for u, r in evaluar(~mitad_cal, ~ff_cal, UMBRALES, m_rec).items()}
fotos = {k: simular(emb[~mitad_cal], lfw_persona[~mitad_cal], [u_rec], valido=valido[~mitad_cal],
                    margen=m_rec, fotos_registro=k)[round(u_rec, 4)] for k in (1, 3, 5)}

pose = {}
for prot in flujo.PROTOCOLOS:  # con ML Kit solo LFW (CFP-FP no se corrió en el teléfono)
    imgs, pares = PROTOCOLOS[prot]()
    r_p, ok_p, ex_p = recortar(imgs, det, f"{prot}_{flujo.ETQ_DETECTOR}", flujo.METODO)
    e_p = embeddings(r_p, flujo.extractor(), f"{prot}_{etq}")
    a, b, s = pares["a"].to_numpy(), pares["b"].to_numpy(), pares["mismo"].to_numpy()
    d = m.distancias(e_p[a], e_p[b])
    pose[prot] = {}
    for lim in (15, 20, 30, 45, 90):
        pasa = np.array([flujo.pasa_filtro(e, lim) for e in ex_p]) & ok_p
        keep = pasa[a] & pasa[b]
        far, tar = m.tasas_en_umbral(d[keep], s[keep], u_rec) if keep[s].any() and keep[~s].any() else (None, None)
        pose[prot][lim] = {"pares_que_quedan": float(keep.mean()), "far": far, "tar": tar}

salida = {"flujo": flujo.NOMBRE, "regla": f"max TPIR con FPIR <= {FPIR_MAX:.0%} en LFW y en cada grupo de FairFace",
          "umbrales_probados": UMBRALES, "margenes_probados": MARGENES, "n_candidatos_que_cumplen": len(candidatos),
          "elegida": {"umbral": u_rec, "margen": m_rec}, "por_margen": por_margen, "prueba": prueba, "curva_prueba": curva,
          "fotos_registro": fotos, "limite_yaw": pose}
(RESULTADOS / "07_calibracion.json").write_text(json.dumps(salida, indent=2, ensure_ascii=False), encoding="utf-8")
