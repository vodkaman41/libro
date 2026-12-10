"""Histograma del tiempo hasta el aviso (Cap. 4, 4.3), con resultados/por_foto.csv.
2026-12-06 (revisor V5, #25): la curva acumulada pasó a histograma, como pidió el revisor.

Uso, desde la raíz del trabajo de grado:  py pruebas/cuantitativas-v2/scripts/figura_tiempos.py
Mismo estilo que las figuras del Cap. 3 y que banco-distancias: matplotlib por defecto, 5,2 x 3,2
pulgadas, leyenda estándar y las líneas de referencia en la leyenda, sin rótulos dentro del gráfico.
Registrados en C0 y desconocidos en C1, como en banco-distancias.
Cada barra cuenta las fotografías cuyo aviso empezó a sonar en ese intervalo de 25 ms.
2026-12-09 (autor): mismo aspecto que banco-distancias, sin cuadrícula, sin borde en las barras
(alpha 0.7), leyenda de tamaño 8 y sin repetir en la leyenda el nombre del panel.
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
    # Un panel por tipo, con el mismo eje de tiempo, porque las dos series tienen tamaños muy
    # distintos (99 y 348) y superpuestas se tapan.
    fig, axs = plt.subplots(2, 1, figsize=(5.2, 3.8), sharex=True)
    bordes = np.arange(0, LIMITE_MS + 25, 25)
    for ax, (nombre, t), c, letra in zip(axs, series, ("C0", "C1"), "ab"):
        ax.hist(t, bins=bordes, color=c, alpha=0.7)
        ax.axvline(np.median(t), color="k", ls=":", lw=1.5, label=f"Mediana ({np.median(t):.0f} ms)")
        ax.axvline(LIMITE_MS, color="k", ls="--", lw=1, label="Límite de 1 s")
        ax.set_title(f"{letra}) {nombre}", fontsize=10, loc="left")
        ax.legend(fontsize=8)
    fig.supylabel("Número de fotografías", fontsize=10)
    axs[1].set_xlim(0, 1050)
    axs[1].set_xlabel("Tiempo desde que aparece la fotografía (ms)")
    fig.tight_layout()
    for ext in ("pdf", "png"):
        fig.savefig(FIGURAS / f"banco-tiempos.{ext}")
    plt.close(fig)


if __name__ == "__main__":
    main()
