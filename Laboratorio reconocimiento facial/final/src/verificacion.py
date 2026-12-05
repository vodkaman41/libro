"""Evaluación de verificación 1:1 con protocolo oficial (LFW o CFP-FP)."""
import numpy as np
from sklearn.metrics import auc

import metricas as m
from datos import PROTOCOLOS
from recortes import recortar
from rutas import CACHE


def embeddings(recortes, extractor, etiqueta):
    archivo = CACHE / f"emb_{etiqueta}.npy"
    if archivo.exists():
        return np.load(archivo)
    e = extractor(recortes)
    np.save(archivo, e)
    return e


def evaluar(protocolo, detector, etq_detector, extractor, etq_extractor, metodo="estandar"):
    imagenes, pares = PROTOCOLOS[protocolo]()
    recortes, ok, _ = recortar(imagenes, detector, f"{protocolo}_{etq_detector}", metodo)
    emb = embeddings(recortes, extractor, f"{protocolo}_{etq_detector}_{metodo}_{etq_extractor}")
    a, b = pares["a"].to_numpy(), pares["b"].to_numpy()
    dist = m.distancias(emb[a], emb[b])
    mismo, fold = pares["mismo"].to_numpy(), pares["fold"].to_numpy()
    far, tar, umb = m.roc(dist, mismo)
    exa, exa_std, umbral_10f = m.exactitud_10_folds(dist, mismo, fold)
    eer, umbral_eer = m.eer(dist, mismo)
    res = {
        "protocolo": protocolo, "detector": etq_detector, "extractor": etq_extractor,
        "pares": int(len(pares)), "imagenes": len(imagenes),
        "imagenes_sin_rostro": int((~ok).sum()), "pares_con_fallo_deteccion": int((~(ok[a] & ok[b])).sum()),
        "exactitud_10f": exa, "exactitud_10f_std": exa_std, "umbral_10f": umbral_10f,
        "eer": eer, "umbral_eer": umbral_eer, "auc": float(auc(far, tar)),
    }
    for objetivo in (1e-3, 1e-2):
        t, u = m.tar_a_far(dist, mismo, objetivo)
        lo, hi = m.ic_bootstrap(lambda d, s: m.tar_a_far(d, s, objetivo)[0], dist, mismo, n=300)
        res[f"tar@far={objetivo:g}"], res[f"umbral@far={objetivo:g}"] = t, u
        res[f"tar@far={objetivo:g}_ic95"] = [lo, hi]
    return res, {"far": far, "tar": tar, "umbral": umb, "dist": dist, "mismo": mismo}
