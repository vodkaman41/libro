"""Métricas de verificación. Se trabaja con distancia coseno (1 - coseno), igual que la app
(VectorMath.cosineDistance): dos rostros son la misma persona si la distancia es <= umbral.
"""
import numpy as np
from sklearn.metrics import roc_curve


def distancias(emb_a: np.ndarray, emb_b: np.ndarray) -> np.ndarray:
    return 1.0 - np.sum(emb_a * emb_b, axis=1)


def roc(dist: np.ndarray, mismo: np.ndarray):
    """FAR, TAR y umbral de distancia. Se pasa -dist porque roc_curve espera puntajes crecientes."""
    far, tar, umbral = roc_curve(mismo.astype(int), -dist)
    return far, tar, -umbral


def tar_a_far(dist, mismo, far_objetivo):
    """TAR y umbral al mayor FAR que no supera el objetivo."""
    far, tar, umbral = roc(dist, mismo)
    i = np.searchsorted(far, far_objetivo, side="right") - 1
    return float(tar[i]), float(umbral[i])


def eer(dist, mismo):
    far, tar, umbral = roc(dist, mismo)
    frr = 1 - tar
    i = np.nanargmin(np.abs(far - frr))
    return float((far[i] + frr[i]) / 2), float(umbral[i])


def tasas_en_umbral(dist, mismo, umbral):
    """FAR y TAR que da un umbral fijo (por ejemplo, el de la app)."""
    acepta = dist <= umbral
    return float(acepta[~mismo].mean()), float(acepta[mismo].mean())


def exactitud_10_folds(dist, mismo, fold):
    """Protocolo oficial de LFW/CFP: el umbral se elige en 9 folds y se prueba en el restante."""
    exactitudes, umbrales = [], []
    candidatos = np.unique(np.round(dist, 4))
    for f in np.unique(fold):
        ent, pru = fold != f, fold == f
        aciertos = [((dist[ent] <= u) == mismo[ent]).mean() for u in candidatos]
        u = candidatos[int(np.argmax(aciertos))]
        exactitudes.append(((dist[pru] <= u) == mismo[pru]).mean())
        umbrales.append(u)
    return float(np.mean(exactitudes)), float(np.std(exactitudes)), float(np.mean(umbrales))


def ic_bootstrap(fn, *arrays, n=1000, semilla=0, alfa=0.05):
    """Intervalo de confianza por remuestreo de pares."""
    rng = np.random.default_rng(semilla)
    m = len(arrays[0])
    valores = [fn(*(a[idx] for a in arrays)) for idx in (rng.integers(0, m, m) for _ in range(n))]
    return float(np.quantile(valores, alfa / 2)), float(np.quantile(valores, 1 - alfa / 2))
