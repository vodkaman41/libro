"""Experimento 9. MobileFaceNet original frente a MobileFaceNet ajustado con BUPT-Balancedface.

Los dos modelos en ONNX float32, con los mismos recortes, así la única diferencia son los pesos.
  a) Verificación (como el exp. 2): LFW y CFP-FP, protocolo oficial, recortes SCRFD. Además, la
     diferencia ajustado − original con intervalo bootstrap pareado (mismos pares remuestreados para
     los dos), para saber si un cambio es real o ruido.
  b) Grupos (como el exp. 5b): FairFace validación, adultos, pares de personas distintas dentro de
     cada grupo, umbral común con FAR global 0,1 %. FAR por grupo y razón peor/mejor.
  c) Calibración (como el exp. 7): flujo con ML Kit, misma regla (max TPIR con FPIR <= 1 % en LFW y
     en cada grupo de FairFace), mismas mitades (semilla 0), cifras de la mitad de prueba.
Salida: resultados/09_comparacion.json
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
import numpy as np
import pandas as pd

import flujo
import metricas as m
from detectores import SCRFD
from extractores import mobilefacenet, mobilefacenet_ajustado
from identificacion import fpir_extranos, simular
from recortes import recortar
from rutas import FAIRFACE, LFW, RESULTADOS
from verificacion import embeddings, evaluar

MODELOS = {"MobileFaceNet": mobilefacenet, "MobileFaceNet ajustado": mobilefacenet_ajustado}
ADULTOS = {"20-29", "30-39", "40-49", "50-59", "60-69", "more than 70"}
salida = {}


def bootstrap_diferencia(d0, d1, mismo, n=1000, semilla=0):
    """IC 95 % de (ajustado − original) en TAR@FAR 0,1 % y en exactitud con mejor umbral."""
    rng = np.random.default_rng(semilla)
    exa = lambda d, s: max(((d <= u) == s).mean() for u in np.quantile(d, np.linspace(0.3, 0.7, 81)))
    difs = {"tar@far=0.001": [], "exactitud": []}
    for _ in range(n):
        i = rng.integers(0, len(mismo), len(mismo))
        difs["tar@far=0.001"].append(m.tar_a_far(d1[i], mismo[i], 1e-3)[0] - m.tar_a_far(d0[i], mismo[i], 1e-3)[0])
        difs["exactitud"].append(exa(d1[i], mismo[i]) - exa(d0[i], mismo[i]))
    return {k: [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))] for k, v in difs.items()}


# a) Verificación ----------------------------------------------------------------------------------
det = SCRFD()
salida["verificacion"] = {}
for prot in ("LFW", "CFP-FP"):
    res, curvas = {}, {}
    for nombre, fabrica in MODELOS.items():
        r, c = evaluar(prot, det, "scrfd", fabrica(), nombre)
        res[nombre], curvas[nombre] = r, c
        print(f"{prot:7s} {nombre:24s} exactitud={r['exactitud_10f']:.4f} TAR@FAR=1e-3={r['tar@far=0.001']:.4f} "
              f"IC={[round(x, 4) for x in r['tar@far=0.001_ic95']]}", flush=True)
    c0, c1 = curvas["MobileFaceNet"], curvas["MobileFaceNet ajustado"]
    ic = bootstrap_diferencia(c0["dist"], c1["dist"], c0["mismo"])
    print(f"{prot:7s} diferencia ajustado-original IC95: {ic}", flush=True)
    salida["verificacion"][prot] = {"modelos": res, "diferencia_ic95": ic}

# b) Grupos de FairFace ---------------------------------------------------------------------------
ff = pd.read_csv(FAIRFACE / "fairface_label_val.csv")
rec_s, ok_s, _ = recortar([FAIRFACE / f for f in ff["file"]], det, "FairFaceVal_scrfd")
adulto_s = ff["age"].isin(ADULTOS).to_numpy() & ok_s
grupos = sorted(ff["race"].unique())
salida["fairface"] = {}
for nombre, fabrica in MODELOS.items():
    emb = embeddings(rec_s, fabrica(), f"FairFaceVal_scrfd_estandar_{nombre}")
    dist = {}
    for g in grupos:
        e = emb[adulto_s & (ff["race"] == g).to_numpy()]
        dist[g] = (1 - e @ e.T)[np.triu_indices(len(e), 1)]
    u = float(np.quantile(np.concatenate(list(dist.values())), 1e-3))
    far = {g: float((d <= u).mean()) for g, d in dist.items()}
    salida["fairface"][nombre] = {"umbral": u, "far_por_grupo": far,
                                  "razon_max_min": max(far.values()) / max(min(far.values()), 1e-12)}
    print(nombre, f"umbral={u:.3f}", {g: round(100 * v, 3) for g, v in far.items()},
          f"razón={salida['fairface'][nombre]['razon_max_min']:.1f}", flush=True)

# c) Calibración con el flujo de la app (ML Kit) ---------------------------------------------------
UMBRALES = np.round(np.arange(0.40, 1.001, 0.01), 2).tolist()
MARGENES = [0.0, 0.05, 0.10, 0.15, 0.20, 0.25]
rng = np.random.default_rng(0)  # mismas mitades que el exp. 7 (mismo orden de llamadas)
mk = flujo.detector()
lfw_img = sorted(LFW.glob("*/*.jpg"))
lfw_persona = np.array([p.parent.name for p in lfw_img])
personas = rng.permutation(np.unique(lfw_persona))
mitad_cal = np.isin(lfw_persona, personas[: len(personas) // 2])
rec_l, ok_l, extra_l = recortar(lfw_img, mk, "LFWtodo_mlkit", "estandar")
valido = ok_l & np.array([flujo.pasa_filtro(e) for e in extra_l])
ff_cal = rng.random(len(ff)) < 0.5
rec_f, ok_f, _ = recortar([FAIRFACE / f for f in ff["file"]], mk, "FairFaceVal_mlkit", "estandar")
adulto_f = ff["age"].isin(ADULTOS).to_numpy() & ok_f

salida["calibracion"] = {}
for nombre, fabrica in MODELOS.items():
    ext = fabrica()
    emb = embeddings(rec_l, ext, f"LFWtodo_mlkit_estandar_{nombre}")
    emb_f = embeddings(rec_f, ext, f"FairFaceVal_mlkit_estandar_{nombre}")

    def evaluar_cal(mitad_lfw, mitad_ff, umbrales, margen):
        ide = simular(emb[mitad_lfw], lfw_persona[mitad_lfw], umbrales, valido=valido[mitad_lfw], margen=margen)
        pg = {g: fpir_extranos(emb_f[adulto_f & mitad_ff & (ff["race"] == g).to_numpy()], umbrales, margen=margen)
              for g in grupos}
        return {u: {**ide[u], "fpir_por_grupo": {g: pg[g][u] for g in grupos},
                    "fpir_peor_grupo": max(pg[g][u] for g in grupos)} for u in ide}

    candidatos = []
    for margen in MARGENES:
        for u, r in evaluar_cal(mitad_cal, ff_cal, UMBRALES, margen).items():
            if r["fpir"] <= 0.01 and r["fpir_peor_grupo"] <= 0.01:
                candidatos.append((r["tpir"], -r["fpir_peor_grupo"], u, margen))
    _, _, u_rec, m_rec = max(candidatos)
    prueba = evaluar_cal(~mitad_cal, ~ff_cal, [u_rec], m_rec)[round(u_rec, 4)]
    salida["calibracion"][nombre] = {"umbral": u_rec, "margen": m_rec, **prueba}
    print(f"{nombre:24s} umbral={u_rec} margen={m_rec} TPIR={prueba['tpir']:.4f} FPIR={prueba['fpir']:.4f} "
          f"peor grupo={prueba['fpir_peor_grupo']:.4f}", {g: round(100 * v, 2) for g, v in prueba["fpir_por_grupo"].items()},
          flush=True)

(RESULTADOS / "09_comparacion.json").write_text(json.dumps(salida, indent=2, ensure_ascii=False), encoding="utf-8")
print("Guardado resultados/09_comparacion.json")
