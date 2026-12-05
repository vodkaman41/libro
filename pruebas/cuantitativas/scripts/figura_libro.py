"""Figura de 4.3 para el libro: distancias de las lecturas del banco con pantalla.

Uso: py pruebas/cuantitativas/scripts/figura_libro.py   (desde la raíz de "trabajo de grado")
Lee las corridas válidas de pruebas/cuantitativas/corridas/ (diagnóstico, etapa MATCH) y escribe
libro/figuras/banco-distancias.pdf y .png. Mismo estilo que las figuras lab-* del Cap. 3
(Laboratorio reconocimiento facial/final/experimentos/figuras_libro.py).
"""
import csv
import json
import re
from datetime import datetime
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FuncFormatter

RAIZ = Path(__file__).resolve().parents[3]
BASE = RAIZ / "pruebas/cuantitativas"
SALIDA = RAIZ / "libro/figuras"
UMBRAL, TRAS_FOTO_MS, EXCLUIDOS = 0.67, 500, {"P10"}

plt.style.use("default")
mpl.rcParams.update({"savefig.bbox": "tight", "savefig.dpi": 300, "font.size": 10,
                     "axes.formatter.use_locale": False})
ANCHO, ALTO = 5.2, 3.2
num = FuncFormatter(lambda v, _: f"{v:g}".replace(".", ","))


def desfase():
    """Desfase teléfono - PC como recta en el tiempo (igual que analizar.py)."""
    pts = []
    for linea in (BASE / "reloj.txt").read_text(encoding="utf-8").splitlines():
        m = re.match(r"(\S+) desfase_tel_menos_pc_ms=(-?\d+)", linea)
        if m:
            t = datetime.fromisoformat(m.group(1)).timestamp() * 1000
            if t >= datetime.fromisoformat("2026-11-24T22:00:00-05:00").timestamp() * 1000:
                pts.append((t, int(m.group(2))))
    t, d = np.array(pts, float).T
    b, a = np.polyfit(t, d, 1)
    return lambda x: a + b * x


def distancias(carpeta, des):
    d = BASE / "corridas" / carpeta
    fotos = [f for f in csv.DictReader(open(next(d.glob("presentacion_*.csv")), encoding="utf-8"))
             if f["codigo"] not in EXCLUIDOS]
    gen, imp = [], []
    for m in d.glob("diagnostico_*/files/diagnostico/reconocimiento/*/manifiesto.jsonl"):
        for linea in open(m, encoding="utf-8"):
            e = json.loads(linea)
            if e.get("etapa") != "MATCH" or "distancia" not in e:
                continue
            t = e["timestamp"] - des(e["timestamp"])
            f = next((f for f in fotos if int(f["inicio_ms"]) <= t <= int(f["fin_ms"]) + TRAS_FOTO_MS), None)
            if f:
                (gen if f["tipo"] == "registrado" else imp).append(e["distancia"])
    return np.array(gen), np.array(imp)


def main():
    des = desfase()
    fig, ejes = plt.subplots(1, 2, figsize=(ANCHO * 1.25, ALTO), sharey=True, gridspec_kw={"wspace": 0.1})
    bins = np.linspace(0.2, 1.2, 51)
    for ax, carpeta, letra in zip(ejes, ("galeria10_gris", "galeria30_gris"), "ab"):
        gen, imp = distancias(carpeta, des)
        ax.hist(gen, bins, alpha=0.7, label="Registrados")
        ax.hist(imp, bins, alpha=0.7, label="Desconocidos")
        ax.axvline(UMBRAL, color="k", ls="--", lw=1, label="Umbral (0,67)")
        ax.set_title(f"{letra})", loc="left")  # subfiguras citadas así (revisor V4)
        ax.set_xlabel("Distancia coseno")
        ax.set_xticks([0.25, 0.5, 0.75, 1.0])
        ax.xaxis.set_major_formatter(num)
        print(carpeta, "registrados", len(gen), "desconocidos", len(imp), "desconocido más cercano", imp.min())
    ejes[0].set_ylabel("Número de lecturas")
    ejes[1].legend(fontsize=8)
    for ext in ("pdf", "png"):
        fig.savefig(SALIDA / f"banco-distancias.{ext}")
    plt.close(fig)


if __name__ == "__main__":
    main()
