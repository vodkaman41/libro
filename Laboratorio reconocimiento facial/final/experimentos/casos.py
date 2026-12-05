"""Casos ilustrativos para el libro: ejemplos concretos que explican lo que muestran las curvas.

Solo usa LFW (figuras públicas, uso en investigación) y WIDER FACE. No usa CFP-FP (licencia por
revisar) ni FairFace, y ningún ejemplo se elige ni se rotula por grupo demográfico.
Salida: figuras/caso_*.pdf y .png
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import cv2
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

import extractores as ex
import wider
from alineacion import alinear
from datos import grupo_lfw, lfw
from detectores import NARIZ_BASE, NARIZ_PUNTA, SCRFD, BlazeFace, FaceLandmarker
from estilo import ANCHO, PALETA, TINTA_2, coma, guardar, nombre
from rutas import LFW, RESULTADOS

rgb = lambda im: im[..., ::-1]


def _sin_ejes(ax):
    ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
    for s in ax.spines.values():
        s.set_visible(False)


def deteccion_escena():
    """Arriba, una escena de WIDER con varias personas lejos; abajo, un rostro cercano de LFW.
    Mismos dos detectores (SCRFD y BlazeFace corto alcance). Es la tabla de detección vista:
    lejos solo SCRFD sirve, cerca los dos detectan."""
    datos = wider.cargar()
    # La foto con más rostros de dificultad media entre las primeras 400, para que sea reproducible.
    ruta, gt, claves = max(datos[:400], key=lambda d: len(d[2]["medium"]) if len(d[1]) <= 25 else 0)
    lejos = cv2.imread(str(ruta))
    cerca = cv2.imread(str(LFW / "Colin_Powell" / "Colin_Powell_0001.jpg"))
    detectores = ((SCRFD(0.5), PALETA[0]), (BlazeFace("short_range", 0.5), PALETA[1]))
    fig, axs = plt.subplots(2, 2, figsize=(ANCHO, 4.4), gridspec_kw={"height_ratios": [1, 1.05]})
    for fila, (img, total) in enumerate(((lejos, len(claves["hard"])), (cerca, 1))):
        for k, (det, col) in enumerate(detectores):
            ax = axs[fila, k]
            ax.imshow(rgb(img)); _sin_ejes(ax)
            ds = det(img)
            for d in ds:
                x1, y1, x2, y2 = d.caja
                ax.add_patch(Rectangle((x1, y1), x2 - x1, y2 - y1, fill=False, ec=col, lw=1.4))
            caso = "Escena lejana" if fila == 0 else "Rostro cercano"
            letra = "abcd"[2 * fila + k]  # subfiguras a) a d), citadas así en el libro (revisor V4)
            # Singular cuando el total es uno ("1 de 1 rostro", revisión del 2026-12-01).
            ax.set_title(f"{letra}) {caso}, {nombre(det.nombre)}\n{len(ds)} de {total} "
                         f"{'rostro' if total == 1 else 'rostros'}", fontsize=9)
    guardar(fig, "caso_deteccion_escena")


def distancias_pares():
    """Cuatro pares de LFW con su distancia, para explicar qué mide el extractor antes del histograma:
    misma persona fácil, misma persona difícil, personas distintas típicas y personas distintas que
    se parecen. Elegidos por percentil de distancia (reproducible), con el flujo básico."""
    c = np.load(RESULTADOS / "04_pipeline_app_curvas.npz")
    d, s = c["LFW|dist"], c["LFW|mismo"].astype(bool)
    imgs, pares = lfw()
    # El par de distintas con distancia baja se toma entre personas del mismo grupo (atributos de
    # LFW): así son las confusiones reales (Handbook, cap. 12, Fig. 12.8) y se evita un rótulo que
    # compare rasgos entre grupos.
    g = grupo_lfw()
    mismo_grupo = np.array([g.get(imgs[a]) is not None and g.get(imgs[a]) == g.get(imgs[b])
                            for a, b in zip(pares["a"], pares["b"])])
    def en_percentil(mascara, q):
        idx = np.where(mascara)[0]
        return idx[np.argsort(d[idx])][int(q * (len(idx) - 1))]
    # Rótulos en dos líneas para que no se toquen entre columnas.
    casos = [(en_percentil(s, 0.10), "Misma\npersona", PALETA[0]),
             (en_percentil(s, 0.97), "Misma persona,\ndifícil", PALETA[0]),
             (en_percentil(~s, 0.50), "Personas\ndistintas", PALETA[1]),
             (en_percentil(~s & mismo_grupo, 0.003), "Distintas que\nse parecen", PALETA[1])]
    fig, axs = plt.subplots(2, 4, figsize=(ANCHO, 3.2), gridspec_kw={"hspace": 0.04, "wspace": 0.08})
    for k, (i, titulo, col) in enumerate(casos):
        for fila, lado in enumerate(("a", "b")):
            ax = axs[fila, k]
            ax.imshow(rgb(cv2.imread(str(imgs[pares[lado].iloc[i]])))[40:210, 40:210]); _sin_ejes(ax)
        axs[0, k].set_title(f"{'abcd'[k]}) {titulo}\ndistancia {coma(d[i], 2)}", fontsize=8, color=col)
    guardar(fig, "caso_distancias_pares")


def alineacion(nombre="Colin_Powell/Colin_Powell_0001.jpg"):
    """Foto → 5 puntos → recorte alineado, con la nariz en la punta y en la base."""
    img = cv2.imread(str(LFW / nombre))
    fig, axs = plt.subplots(1, 3, figsize=(ANCHO, 2.3), gridspec_kw={"width_ratios": [2.2, 1, 1]})
    d_p = FaceLandmarker(nariz=NARIZ_PUNTA)(img)[0]
    d_b = FaceLandmarker(nariz=NARIZ_BASE)(img)[0]
    axs[0].imshow(rgb(img)); _sin_ejes(axs[0])
    axs[0].scatter(*d_p.puntos5.T, s=14, c=PALETA[0], zorder=3, label="Punta de la nariz")
    axs[0].scatter(*d_b.puntos5[2], s=14, c=PALETA[1], zorder=3, label="Base de la nariz")
    axs[0].legend(loc="lower center", fontsize=7, frameon=True, bbox_to_anchor=(0.5, -0.02))
    axs[0].set_title("Foto y cinco puntos")
    for ax, d, t in ((axs[1], d_p, "Alineada (punta)"), (axs[2], d_b, "Alineada (base)")):
        ax.imshow(rgb(alinear(img, d.puntos5))); _sin_ejes(ax); ax.set_title(t)
    guardar(fig, "caso_alineacion")


def errores(umbral=0.84):
    """Pares de LFW en el límite: misma persona rechazada y personas distintas aceptadas."""
    c = np.load(RESULTADOS / "04_pipeline_app_curvas.npz")
    d, s = c["LFW|dist"], c["LFW|mismo"].astype(bool)
    imgs, pares = lfw()
    rech = np.where(s & (d > umbral))[0]; rech = rech[np.argsort(d[rech])][:2]          # justo encima
    acep = np.where(~s & (d <= umbral))[0]; acep = acep[np.argsort(-d[acep])][:2]       # justo debajo
    fig, axs = plt.subplots(2, 4, figsize=(ANCHO, 3.4))
    for fila, (idx, titulo, col) in enumerate(((rech, "Misma persona, rechazada", PALETA[0]),
                                                (acep, "Personas distintas, aceptadas", PALETA[1]))):
        for k, i in enumerate(idx):
            for j, lado in enumerate(("a", "b")):
                ax = axs[fila, 2 * k + j]
                im = cv2.imread(str(imgs[pares[lado].iloc[i]]))
                ax.imshow(rgb(im)[40:210, 40:210]); _sin_ejes(ax)
            axs[fila, 2 * k].set_title(f"{titulo}\ndistancia {coma(d[i], 3)}", loc="left", fontsize=9, color=col)
    # Sin título general: en el libro el umbral va en el pie de figura, como en el resto de figuras.
    guardar(fig, "caso_errores_umbral")


def filtro_pose(n=4):
    """Fotos de LFW que el filtro de pose y ojos de la app acepta y descarta, con sus ángulos."""
    fl = FaceLandmarker(nariz=NARIZ_BASE)
    rng = np.random.default_rng(1)
    rutas = rng.permutation(sorted(LFW.glob("*/*.jpg")))
    pasa, no = [], []
    for r in rutas:
        im = cv2.imread(str(r)); ds = fl(im)
        if not ds:
            continue
        y, p, ro = ds[0].extra["pose"]; ojos = 1 - max(ds[0].extra["parpadeo"])
        motivo = ("giro" if abs(y) >= 30 else "inclinación" if abs(p) >= 20 else
                  "rotación" if abs(ro) >= 25 else "ojos cerrados" if ojos < 0.4 else "")
        lista = no if motivo else pasa
        if len(lista) < n:
            lista.append((im, y, p, ro, motivo))
        if len(pasa) >= n and len(no) >= n:
            break
    fig, axs = plt.subplots(2, n, figsize=(ANCHO, 3.4))
    for fila, lista, t in ((0, pasa, "Aceptada"), (1, no, "Descartada")):
        for k, (im, y, p, ro, motivo) in enumerate(lista):
            ax = axs[fila, k]; ax.imshow(rgb(im)[30:220, 30:220]); _sin_ejes(ax)
            ax.set_title(f"{t}\n{'(' + motivo + ')' if motivo else ''}\ngiro {coma(y, 0)}°, incl. {coma(p, 0)}°, rot. {coma(ro, 0)}°", fontsize=6.5)
    guardar(fig, "caso_filtro_pose")


if __name__ == "__main__":
    for f in (deteccion_escena, distancias_pares, alineacion, errores, filtro_pose):
        f(); print("OK", f.__name__)
