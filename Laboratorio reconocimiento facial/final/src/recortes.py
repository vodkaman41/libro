"""Detecta y alinea una lista de imágenes, con caché en disco.

Si una foto tiene varios rostros se toma el más grande cerca del centro (en LFW y CFP la persona
de interés está centrada). Si no encuentra rostro se reintenta con un borde alrededor. Si aun así
no lo encuentra, `ok` queda en False y el recorte
es el centro de la imagen redimensionado, para que el protocolo conserve todos sus pares.
"""
import hashlib
import json

import cv2
import numpy as np
from tqdm import tqdm

from alineacion import LADO, alinear
from rutas import CACHE


def _elegir(detecciones, h, w):
    centro = np.array([w / 2, h / 2])

    def costo(d):
        c = (d.caja[:2] + d.caja[2:]) / 2
        area = np.prod(d.caja[2:] - d.caja[:2])
        return np.linalg.norm(c - centro) / max(h, w) - area / (h * w)

    con_puntos = [d for d in detecciones if d.puntos5 is not None]
    return min(con_puntos, key=costo) if con_puntos else None


def detectar_con_borde(img, detector):
    """Detecta; si no encuentra rostro con puntos, reintenta con un borde negro del 50 % alrededor.
    Hace falta en fotos muy recortadas al rostro (CFP-FP): sin contexto la cara queda más grande que
    lo que el detector espera. Las coordenadas se devuelven en la imagen original."""
    h, w = img.shape[:2]
    d = _elegir(detector(img), h, w)
    if d is not None:
        return d
    b = max(h, w) // 2
    grande = cv2.copyMakeBorder(img, b, b, b, b, cv2.BORDER_CONSTANT, value=0)
    d = _elegir(detector(grande), *grande.shape[:2])
    if d is not None:
        d.caja = d.caja - b
        d.puntos5 = d.puntos5 - b
    return d


def _centro(img):
    h, w = img.shape[:2]
    lado = min(h, w)
    y, x = (h - lado) // 2, (w - lado) // 2
    return cv2.resize(img[y:y + lado, x:x + lado], (LADO, LADO))


def recortar(imagenes, detector, etiqueta, metodo="estandar"):
    """metodo: "estandar" (mínimos cuadrados, flujo básico) o "app" (réplica de FaceAligner.kt)."""
    clave = hashlib.md5(json.dumps([str(p) for p in imagenes]).encode()).hexdigest()[:8]
    archivo = CACHE / f"recortes_{etiqueta}_{metodo}_{clave}.npz"
    if archivo.exists():
        z = np.load(archivo, allow_pickle=True)
        return z["recortes"], z["ok"], list(z["extra"])
    recortes = np.zeros((len(imagenes), LADO, LADO, 3), np.uint8)
    ok = np.zeros(len(imagenes), bool)
    extra = [None] * len(imagenes)
    for i, ruta in enumerate(tqdm(imagenes, desc=etiqueta)):
        img = cv2.imread(str(ruta))
        if hasattr(detector, "por_ruta"):  # ML Kit: detecciones hechas en el teléfono, sin reintento
            d = _elegir(detector.por_ruta(ruta), *img.shape[:2])
        else:
            d = detectar_con_borde(img, detector)
        r = alinear(img, d.puntos5, metodo) if d is not None else None
        if r is None:
            recortes[i] = _centro(img)
        else:
            recortes[i], ok[i], extra[i] = r, True, d.extra
    np.savez_compressed(archivo, recortes=recortes, ok=ok, extra=np.array(extra, dtype=object))
    return recortes, ok, extra
