"""Curva acumulada del tiempo hasta el aviso (Cap. 4, 4.3), con resultados/por_foto.csv.

Uso, desde la raíz del trabajo de grado:  py pruebas/cuantitativas-v2/scripts/figura_tiempos.py
Mismo estilo que las figuras del Cap. 3 y que banco-distancias: matplotlib por defecto, 5,2 x 3,2
pulgadas, leyenda estándar y las líneas de referencia en la leyenda, sin rótulos dentro del gráfico.
Registrados en C0 y desconocidos en C1, como en banco-distancias.
Cada curva dice, para cada tiempo, qué porcentaje de los avisos ya había empezado a sonar.
"""
import csv
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

RAIZ = Path(__file__).resolve().parents[3]
DATOS = RAIZ / "pruebas" / "cuantitativas-v2" / "resultados" / "por_foto.csv"
FIGURAS = RAIZ / "libro" / "figuras"
LIMITE_MS = 1000  # Nielsen (1993)


def tiempos(tipo, anuncio):
    with DATOS.open(encoding="utf-8") as f:
        return np.sort([float(r["t_aviso_ms"]) for r in csv.DictReader(f)
                        if r["tipo"] == tipo and r["anuncio"] == anuncio and r["t_aviso_ms"]])


def main():
    series = [("Registrados", tiempos("registrado", "correcto")),
              ("Desconocidos", tiempos("desconocido", "desconocido"))]
    for nombre, t in series:
        print(f"{nombre}: n={len(t)}, mediana={np.median(t):.0f}, p90={np.percentile(t, 90):.0f}, "
              f"máx={t.max():.0f} ms, bajo 1 s: {np.mean(t < LIMITE_MS):.1%}")

    plt.style.use("default")
    mpl.rcParams.update({"savefig.bbox": "tight", "savefig.dpi": 300, "font.size": 10,
                         "axes.formatter.use_locale": False})
    fig, ax = plt.subplots(figsize=(5.2, 3.2))
    for nombre, t in series:
        y = np.arange(1, len(t) + 1) / len(t) * 100
        ax.step(np.r_[0, t], np.r_[0, y], where="post", label=f"{nombre} ({len(t)} fotografías)")
    ax.axvline(LIMITE_MS, color="k", ls="--", lw=1, label="Límite de 1 s")
    ax.set_xlim(0, 1100)
    ax.set_ylim(0, 102)
    # Ejes con palabras simples (autor, 2026-11-30): "avisos que ya empezaron" costaba entenderlo.
    ax.set_xlabel("Tiempo desde que aparece la fotografía (ms)")
    ax.set_ylabel("Fotografías ya anunciadas (%)")
    ax.grid(True, alpha=0.3)
    ax.legend(loc="lower right", bbox_to_anchor=(0.88, 0.04), fontsize=8)
    for ext in ("pdf", "png"):
        fig.savefig(FIGURAS / f"banco-tiempos.{ext}")
    plt.close(fig)


if __name__ == "__main__":
    main()
