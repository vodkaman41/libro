"""Estilo único de las figuras del libro. Cada figura se guarda en PDF (vectorial, para LaTeX) y PNG.

Paleta categórica validada para daltonismo (orden fijo, nunca se recicla). Tres colores quedan
bajo 3:1 de contraste con el fondo blanco, por eso las figuras siempre llevan leyenda o etiqueta
directa. Cada entidad tiene su color fijo en todas las figuras.

Tipografía: Latin Modern Roman, la misma del libro (\\usepackage{lmodern}). Los .otf están en
src/fuentes (licencia GUST, redistribuible), copiados de TinyTeX.
"""
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib import font_manager

from rutas import FIGURAS

for _f in (Path(__file__).parent / "fuentes").glob("*.otf"):
    font_manager.fontManager.addfont(str(_f))

PALETA = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#6250d6"]
TINTA, TINTA_2, REJILLA = "#0b0b0b", "#52514e", "#e4e3df"

COLOR = {
    # extractores
    "MobileFaceNet": PALETA[0], "EdgeFace-XS": PALETA[1], "GhostFaceNet V1": PALETA[2],
    # detectores
    "SCRFD-500M": PALETA[0], "BlazeFace short-range": PALETA[1], "BlazeFace full-range": PALETA[2],
    "Haar Cascade": PALETA[3], "Face Landmarker": PALETA[6],
}

# Nombre con que cada cosa aparece en las figuras (en español, como en el Capítulo 2 del libro).
NOMBRE = {
    "BlazeFace short-range": "BlazeFace (corto alcance)", "BlazeFace full-range": "BlazeFace (largo alcance)",
    "SCRFD-500M": "SCRFD", "Haar Cascade": "Haar Cascade",
    # Categorías de FairFace. "Indian" se traduce como "Sur de Asia" (así lo define FairFace) para no
    # confundirlo con pueblos indígenas de América.
    "White": "Blanco", "Black": "Negro", "East Asian": "Asiático oriental", "Southeast Asian": "Sudeste asiático",
    "Indian": "Sur de Asia", "Middle Eastern": "Medio Oriente", "Latino_Hispanic": "Latino o hispano",
}
nombre = lambda k: NOMBRE.get(k, k)

# Ancho de texto del libro: carta (21,59 cm) menos márgenes de 3 cm a cada lado = 15,59 cm.
# Las figuras se dibujan a ese ancho para insertarlas con width=\linewidth sin reescalar, y así el
# texto de la figura queda al tamaño real (9-10 pt frente a los 12 pt del cuerpo).
ANCHO = 15.59 / 2.54

mpl.rcParams.update({
    "font.family": "serif", "font.serif": ["Latin Modern Roman", "DejaVu Serif"],
    "mathtext.fontset": "cm", "axes.unicode_minus": False,
    "font.size": 10, "axes.titlesize": 10, "axes.labelsize": 10,
    "legend.fontsize": 9, "xtick.labelsize": 9, "ytick.labelsize": 9,
    "axes.edgecolor": TINTA_2, "axes.labelcolor": TINTA, "xtick.color": TINTA_2, "ytick.color": TINTA_2,
    "axes.grid": True, "grid.color": REJILLA, "grid.linewidth": 0.6,
    "axes.spines.top": False, "axes.spines.right": False,
    "lines.linewidth": 1.6, "legend.frameon": False,
    "axes.formatter.use_locale": False, "savefig.bbox": "tight", "savefig.dpi": 300,
})


def coma(x, decimales=1):
    """Número con coma decimal, como en el libro."""
    return f"{x:.{decimales}f}".replace(".", ",")


def guardar(fig, nombre):
    for ext in ("pdf", "png"):
        fig.savefig(FIGURAS / f"{nombre}.{ext}")
    plt.close(fig)
