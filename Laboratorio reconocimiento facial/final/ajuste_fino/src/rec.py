"""Lectura de BUPT-Balancedface en formato MXNet RecordIO (train.rec + train.idx), sin mxnet.

El registro k del .rec corresponde a la línea k-1 de train_balancedface.lst (el registro 0 es la
cabecera de InsightFace). Cada línea del .lst trae: archivo, identidad, grupo.
Grupos: 0 caucásico, 1 indio, 2 asiático, 3 africano.
"""
import struct
from pathlib import Path

import cv2
import numpy as np

MAGIA = 0xCED7230A
GRUPOS = {0: "Caucásico", 1: "Indio", 2: "Asiático", 3: "Africano"}


class LectorRec:
    def __init__(self, carpeta: Path):
        self.ruta = Path(carpeta) / "train.rec"
        self.pos = {}
        for linea in open(Path(carpeta) / "train.idx"):
            k, v = linea.split("\t")
            self.pos[int(k)] = int(v)
        self.f = None  # se abre en cada proceso del DataLoader

    def leer(self, clave: int):
        if self.f is None:
            self.f = open(self.ruta, "rb")
        self.f.seek(self.pos[clave])
        magia, lrec = struct.unpack("<II", self.f.read(8))
        assert magia == MAGIA, f"registro {clave}: magia {magia:#x}"
        datos = self.f.read(lrec & ((1 << 29) - 1))
        bandera, etiqueta, _, _ = struct.unpack("<IfQQ", datos[:24])
        datos = datos[24:]
        if bandera > 0:
            etiqueta = np.frombuffer(datos[:4 * bandera], np.float32)
            datos = datos[4 * bandera:]
        return etiqueta, datos

    def imagen(self, fila_lst: int) -> np.ndarray:
        """Imagen 112×112 en BGR (como cv2.imread) de la línea fila_lst del .lst."""
        _, jpg = self.leer(fila_lst + 1)
        return cv2.imdecode(np.frombuffer(jpg, np.uint8), cv2.IMREAD_COLOR)


def leer_lst(carpeta: Path):
    """Devuelve (identidad, grupo) por línea del .lst, como arreglos de enteros."""
    ids, grupos = [], []
    for linea in open(Path(carpeta) / "train_balancedface.lst", encoding="utf-8"):
        _, i, g = linea.rstrip("\n").split("\t")
        ids.append(int(i))
        grupos.append(int(g))
    return np.array(ids), np.array(grupos)


def separar(ids, grupos, por_grupo=250, fotos=5, semilla=0):
    """Aparta `por_grupo` personas de cada grupo para validar (no se usan al entrenar) y elige
    `fotos` fotos de cada una. Devuelve (filas_entrenamiento, filas_validacion)."""
    rng = np.random.default_rng(semilla)
    fuera = set()
    filas_val = []
    for g in GRUPOS:
        candidatos = np.unique(ids[(grupos == g)])
        for pid in rng.choice(candidatos, por_grupo, replace=False):
            fuera.add(int(pid))
    for pid in sorted(fuera):
        filas = np.flatnonzero(ids == pid)
        filas_val += list(rng.choice(filas, min(fotos, len(filas)), replace=False))
    entrenar = np.flatnonzero(~np.isin(ids, list(fuera)))
    return entrenar, np.array(sorted(filas_val))


def preparar(lote_bgr: np.ndarray) -> np.ndarray:
    """BGR uint8 (N,112,112,3) -> RGB float32 NCHW normalizado como InsightFace."""
    x = lote_bgr[..., ::-1].astype(np.float32)
    x = (x - 127.5) / 128.0
    return np.ascontiguousarray(x.transpose(0, 3, 1, 2))
