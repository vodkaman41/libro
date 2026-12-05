"""Lectura de los protocolos oficiales de verificación.

Cada función devuelve (imagenes, pares) donde imagenes es la lista ordenada de rutas únicas y
pares es un DataFrame con columnas a, b (índices en imagenes), mismo (bool) y fold (0-9).
"""
import numpy as np
import pandas as pd

from rutas import CFP, LFW, LFW_PAIRS


def _indexar(filas):
    imagenes = sorted({r for fila in filas for r in fila[:2]})
    pos = {r: i for i, r in enumerate(imagenes)}
    pares = pd.DataFrame({"a": [pos[f[0]] for f in filas], "b": [pos[f[1]] for f in filas],
                          "mismo": [f[2] for f in filas], "fold": [f[3] for f in filas]})
    return imagenes, pares


def lfw():
    lineas = LFW_PAIRS.read_text().split("\n")
    n_folds, n = map(int, lineas[0].split())
    ruta = lambda nombre, k: LFW / nombre / f"{nombre}_{int(k):04d}.jpg"
    filas = []
    for i, linea in enumerate(l for l in lineas[1:] if l.strip()):
        c = linea.split()
        fold = i // (2 * n)
        if len(c) == 3:
            filas.append((ruta(c[0], c[1]), ruta(c[0], c[2]), True, fold))
        else:
            filas.append((ruta(c[0], c[1]), ruta(c[2], c[3]), False, fold))
    return _indexar(filas)


def cfp_fp():
    def lista(nombre):
        return {int(i): (CFP / "Protocol" / r).resolve()
                for i, r in (l.split() for l in (CFP / "Protocol" / nombre).read_text().split("\n") if l.strip())}
    frontales, perfiles = lista("Pair_list_F.txt"), lista("Pair_list_P.txt")
    filas = []
    for fold in range(10):
        for archivo, mismo in (("same.txt", True), ("diff.txt", False)):
            for l in (CFP / "Protocol" / "Split" / "FP" / f"{fold + 1:02d}" / archivo).read_text().split("\n"):
                if l.strip():
                    i, j = map(int, l.split(","))
                    filas.append((frontales[i], perfiles[j], mismo, fold))
    return _indexar(filas)


PROTOCOLOS = {"LFW": lfw, "CFP-FP": cfp_fp}


def grupo_lfw():
    """Grupo por imagen de LFW según el puntaje más alto entre Asian, White, Black e Indian
    (lfw_attributes.txt de Kumar et al. 2009). Devuelve un dict ruta -> grupo."""
    from rutas import LFW_ATRIBUTOS
    texto = LFW_ATRIBUTOS.read_text().split("\n")
    columnas = texto[1].lstrip("#").strip().split("\t")
    df = pd.read_csv(LFW_ATRIBUTOS, sep="\t", skiprows=2, names=columnas)
    grupos = ["Asian", "White", "Black", "Indian"]
    df["grupo"] = np.array(grupos)[df[grupos].to_numpy().argmax(1)]
    return {LFW / p.replace(" ", "_") / f"{p.replace(' ', '_')}_{int(k):04d}.jpg": g
            for p, k, g in zip(df["person"], df["imagenum"], df["grupo"])}
