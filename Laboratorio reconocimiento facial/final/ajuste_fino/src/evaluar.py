"""Métricas de validación durante el ajuste. Reciben embeddings normalizados L2 (numpy).

Son métricas de seguimiento para elegir la época. La evaluación definitiva (FairFace por grupo,
calibración del umbral) se corre después en el laboratorio con el ONNX exportado.
"""
import numpy as np

from rec import GRUPOS


def tar_a_far(sim_mismo, sim_otro, far=1e-3):
    """TAR con el umbral de similitud que deja una fracción `far` de impostores aceptados."""
    umbral = np.quantile(sim_otro, 1 - far)
    return float((sim_mismo > umbral).mean()), float(umbral)


def pares(emb, a, b, mismo):
    """LFW o CFP-FP: TAR a FAR = 0,1 % y exactitud con el mejor umbral."""
    s = (emb[a] * emb[b]).sum(1)
    tar, _ = tar_a_far(s[mismo], s[~mismo])
    umbrales = np.linspace(-0.2, 0.9, 221)
    exa = max(((s > u) == mismo).mean() for u in umbrales)
    return {"tar@far=0.001": round(tar, 4), "exactitud": round(float(exa), 4)}


def grupos(emb, ids, grupos_, far=1e-3):
    """Personas apartadas de Balancedface. Umbral común que da FAR = 0,1 % sumando los impostores
    de los cuatro grupos (pares de personas distintas DENTRO de cada grupo, como el exp. 5b).
    Reporta FAR y TAR de cada grupo con ese umbral y la razón entre el peor y el mejor FAR."""
    por_grupo = {}
    for g, nombre in GRUPOS.items():
        m = grupos_ == g
        e, i = emb[m], ids[m]
        s = e @ e.T
        tri = np.triu(np.ones_like(s, bool), 1)
        igual = i[:, None] == i[None, :]
        por_grupo[nombre] = (s[tri & igual], s[tri & ~igual])
    umbral = np.quantile(np.concatenate([o for _, o in por_grupo.values()]), 1 - far)
    res = {"umbral": round(float(umbral), 4)}
    for nombre, (mi, ot) in por_grupo.items():
        res[nombre] = {"far": round(float((ot > umbral).mean()), 5), "tar": round(float((mi > umbral).mean()), 4)}
    fars = [res[n]["far"] for n in GRUPOS.values()]
    res["razon_far_peor_mejor"] = round(max(fars) / max(min(fars), 1e-6), 2)
    res["far_peor"] = max(fars)
    # Regla de la calibración del laboratorio: umbral que deja a TODOS los grupos con FAR <= far.
    # Con ese umbral, la TAR del peor grupo es el criterio para elegir la época.
    seguro = max(np.quantile(ot, 1 - far) for _, ot in por_grupo.values())
    tars = {n: float((mi > seguro).mean()) for n, (mi, _) in por_grupo.items()}
    res["umbral_todos_bajo_far"] = round(float(seguro), 4)
    res["tar_con_umbral_seguro"] = {n: round(t, 4) for n, t in tars.items()}
    res["tar_peor_seguro"] = round(min(tars.values()), 4)
    return res
